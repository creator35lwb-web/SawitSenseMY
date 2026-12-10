"""MPOB's daily FFB reference price by region (D22).

MPOB publishes its "MPOB Daily FFB Reference Price Summary by Region (Mill
Gate) (RM/1% OER)" as a PDF that needs no login, holding the month to date:

    https://price.mpob.gov.my/pdf/daily/ffb/<YYYY-MM-DD>

Each row is a day, with the price per 1% OER for North, South, Central,
East Coast, Sabah and Sarawak (Miri & Bintulu), or NT (no trade) or PH
(public holiday). This is the official benchmark SawitSense was built around:
Price/mt = MPOB Price_1% x graded OER. Until 23 Oct 2026 SawitSense showed
an estimate instead, believing these figures were behind a licensee login;
the estimate was 6-11% off in the Peninsula (K25, ADR-002).

The PDF is read with the standard library. Its text sits in a
Flate-compressed content stream as positioned strings, so the table is
rebuilt from their positions. Anything unexpected (a different title, month,
header or cell) rejects the whole document, rather than publishing a
misread price.

Author: SS (Claude Code), Oct 2026
"""

import logging
import re
import zlib
from dataclasses import dataclass, field, replace
from datetime import date, datetime, timedelta, timezone
from typing import Optional

import requests

logger = logging.getLogger(__name__)

MYT = timezone(timedelta(hours=8))
FFB_PDF_URL = "https://price.mpob.gov.my/pdf/daily/ffb/{day}"
SOURCE = "MPOB Daily FFB Reference Price (mill gate)"
TITLE = "MPOB DAILY FFB REFERENCE PRICE SUMMARY BY REGION (MILL GATE) (RM/1% OER)"
DATE_HEADER = "Date / Tarikh"
# MPOB's columns, in its order, and the SawitSense region each one is.
COLUMNS = (
    ("North / Utara", "North"),
    ("South / Selatan", "South"),
    ("Central / Tengah", "Central"),
    ("East Coast / Timur", "East Coast"),
    ("Sabah", "Sabah"),
    ("Sarawak*", "Sarawak"),
)
NO_PRICE = ("NT", "PH")  # no trade, public holiday
# RM per 1% OER. Anything outside this can only be a misread.
PLAUSIBLE = (10.0, 200.0)
MONTHS = ("JANUARY", "FEBRUARY", "MARCH", "APRIL", "MAY", "JUNE", "JULY",
          "AUGUST", "SEPTEMBER", "OCTOBER", "NOVEMBER", "DECEMBER")

DEFAULT_HEADERS = {
    "User-Agent": "SawitSense/1.0 (+https://github.com/creator35lwb-web/SawitSenseMY)",
    "Accept": "application/pdf",
}

_STREAM = re.compile(rb">>\s*stream\r?\n")
_TEXT = re.compile(
    r"BT\s+(-?[\d.]+)\s+(-?[\d.]+)\s+Td\s+/F\w+\s+[\d.]+\s+Tf\s+\[(.*?)\]\s*TJ\s+ET", re.S
)
_PRICE = re.compile(r"\d{1,3}\.\d{2}")
_LAST_UPDATE = re.compile(r"Last update\s*:\s*(\d{2})/(\d{2})/(\d{4})\s+(\d{1,2}):(\d{2})\s*([ap]m)", re.I)
_BACKSLASH = chr(92)
_ESCAPES = {"n": "\n", "r": "\r", "t": "\t", "b": "\b", "f": "\f"}


class FFBParseError(ValueError):
    """The document isn't MPOB's daily FFB summary as SawitSense knows it."""


@dataclass
class FFBDailyPrices:
    """The latest MPOB price per 1% OER for each region."""
    date_iso: str            # the latest trading day with prices
    prices: dict             # SawitSense region -> RM per 1% OER
    dates: dict              # SawitSense region -> the day of its price
    year: int
    month: int
    source_url: str
    last_update: Optional[str] = None   # when MPOB last updated the PDF (ISO, MYT)
    sarawak_note: Optional[str] = None  # MPOB's footnote, e.g. "Miri & Bintulu"
    source: str = SOURCE
    scraped_at: str = field(default_factory=lambda: datetime.now(MYT).isoformat())
    # Every day of the month that has a price, oldest first, for the price
    # history (D26): [{"date": "2026-10-22", "prices": {"North": 47.82, ...}}].
    # A region on holiday that day is left out of the day's prices.
    days: list = field(default_factory=list)


def _content_streams(pdf: bytes):
    """The PDF's Flate-compressed streams, decoded; others are skipped."""
    for m in _STREAM.finditer(pdf):
        end = pdf.find(b"endstream", m.end())
        if end < 0:
            continue
        try:
            yield zlib.decompress(pdf[m.end():end]).decode("latin-1")
        except zlib.error:
            continue  # an image or another filter


def _literal_text(array: str) -> str:
    """The text of the literal strings in a TJ array, with PDF escapes undone."""
    out, depth, i = [], 0, 0
    while i < len(array):
        c = array[i]
        if depth == 0:
            depth = 1 if c == "(" else 0
            i += 1
            continue
        if c == _BACKSLASH and i + 1 < len(array):
            octal = re.match(r"[0-7]{1,3}", array[i + 1:])
            if octal:
                out.append(chr(int(octal.group(0), 8)))
                i += 1 + len(octal.group(0))
            else:
                out.append(_ESCAPES.get(array[i + 1], array[i + 1]))
                i += 2
            continue
        depth += {"(": 1, ")": -1}.get(c, 0)
        if depth > 0:
            out.append(c)
        i += 1
    return "".join(out)


def pdf_rows(pdf: bytes) -> list:
    """The document's text as rows of cells, top to bottom, left to right."""
    by_line = {}
    for content in _content_streams(pdf):
        for m in _TEXT.finditer(content):
            x, y = float(m.group(1)), float(m.group(2))
            by_line.setdefault(round(y, 1), []).append((x, _literal_text(m.group(3)).strip()))
    return [[text for _, text in sorted(cells)] for _, cells in sorted(by_line.items(), reverse=True)]


def _table(rows: list, year: int, month: int) -> list:
    """The table's day rows, after checking the title, month and header."""
    lines = [" ".join(row) for row in rows]
    if TITLE not in lines:
        raise FFBParseError("the title of MPOB's daily FFB summary is missing")
    if f"{MONTHS[month - 1]} {year}" not in lines:
        raise FFBParseError(f"the document isn't for {MONTHS[month - 1]} {year}")
    header = [DATE_HEADER, *(column for column, _ in COLUMNS)]
    if header not in rows:
        raise FFBParseError("the table's columns aren't the ones expected")
    table = []
    for row in rows[rows.index(header) + 1:]:
        if not row or not row[0].isdigit():
            break  # the notes under the table
        table.append(row)
    return table


def _check_cell(cell: str, day: int) -> Optional[float]:
    """A cell's price, or None for NT/PH; anything else is a misread."""
    if cell in NO_PRICE:
        return None
    if not _PRICE.fullmatch(cell):
        raise FFBParseError(f"an unexpected cell on day {day}")
    value = float(cell)
    if not PLAUSIBLE[0] <= value <= PLAUSIBLE[1]:
        raise FFBParseError(f"an implausible price on day {day}")
    return value


def _row_date(row: list, year: int, month: int, last_day: int) -> str:
    """The ISO date of a day row. Raises FFBParseError when the row has the
    wrong number of cells, isn't a day of the month, or comes out of order."""
    day = int(row[0])
    try:
        day_iso = date(year, month, day).isoformat()
    except ValueError:
        day_iso = None
    if len(row) != 1 + len(COLUMNS) or day <= last_day or day_iso is None:
        raise FFBParseError(f"an unexpected row for day {row[0]}")
    return day_iso


def _last_update(rows: list) -> Optional[str]:
    for row in rows:
        m = _LAST_UPDATE.search(" ".join(row))
        if m:
            d, mo, y, hh, mm, ampm = m.groups()
            hour = int(hh) % 12 + (12 if ampm.lower() == "pm" else 0)
            return datetime(int(y), int(mo), int(d), hour, int(mm), tzinfo=MYT).isoformat()
    return None


def _sarawak_note(rows: list) -> Optional[str]:
    """MPOB's footnote to its Sarawak column, on one short line."""
    for row in rows:
        text = " ".join(row)
        if text.startswith("* "):
            return " ".join(text[2:].split()).rstrip(".")[:60]
    return None


def parse_ffb_pdf(pdf: bytes, year: int, month: int, source_url: str) -> Optional[FFBDailyPrices]:
    """Each region's latest price in MPOB's summary for a month.

    None when no day of the month has prices yet. On a day that is a holiday
    in some regions only, those regions keep their earlier price and date.
    Raises FFBParseError when the document isn't the summary it should be.
    """
    if not pdf.startswith(b"%PDF"):
        raise FFBParseError("the answer isn't a PDF")
    rows = pdf_rows(pdf)
    prices, dates, days, last_day = {}, {}, [], 0
    for row in _table(rows, year, month):
        day_iso = _row_date(row, year, month, last_day)
        day = last_day = int(row[0])
        priced = {}
        for (_, region), cell in zip(COLUMNS, row[1:]):
            value = _check_cell(cell, day)
            if value is not None:
                priced[region] = value
                dates[region] = day_iso
        prices.update(priced)
        if priced:
            days.append({"date": day_iso, "prices": priced})
    if not prices:
        return None
    if len(prices) < len(COLUMNS):
        raise FFBParseError("some regions have no price this month")
    return FFBDailyPrices(
        date_iso=max(dates.values()),
        prices=prices,
        dates=dates,
        year=year,
        month=month,
        source_url=source_url,
        last_update=_last_update(rows),
        sarawak_note=_sarawak_note(rows),
        days=days,
    )


def day_without_prices(pdf: bytes, day: date) -> bool:
    """True when MPOB's summary marks `day` NT or PH in every region, so no
    price will come that day. False when the day has a price in any region,
    or has no row yet. Raises FFBParseError as parse_ffb_pdf does."""
    if not pdf.startswith(b"%PDF"):
        raise FFBParseError("the answer isn't a PDF")
    for row in _table(pdf_rows(pdf), day.year, day.month):
        if int(row[0]) == day.day:
            return len(row) == 1 + len(COLUMNS) and all(cell in NO_PRICE for cell in row[1:])
    return False


# MPOB's first trading day of a month comes within a few days of the 1st.
# Until then MPOB has no prices for the month, and last month's last prices
# are the latest. Later in a month, a month without prices is an error.
EARLY_IN_MONTH = 7


class MPOBFFBScraper:
    """Reads MPOB's daily FFB summary for this month, or last month's early in a month."""

    def __init__(self, timeout: int = 30, max_retries: int = 2, connect_timeout: int = 10):
        self.timeout = timeout
        self.max_retries = max_retries
        self.connect_timeout = connect_timeout
        self.session = requests.Session()
        self.session.headers.update(DEFAULT_HEADERS)

    def fetch(self, day: date):
        """(url, PDF bytes) for the month holding `day`.

        The bytes are b"" when MPOB has no document for that month, and None
        when the request failed. MPOB's server answers 500 for a month it has
        no prices for yet (seen for November and December 2026 on 23 Oct), so
        a 500 that persists through every attempt counts as no document.
        """
        url = FFB_PDF_URL.format(day=day.isoformat())
        status = None
        for attempt in range(self.max_retries + 1):
            try:
                resp = self.session.get(url, timeout=(self.connect_timeout, self.timeout))
            except requests.RequestException as e:
                status = None
                logger.warning(f"MPOB FFB fetch attempt {attempt + 1} failed: {e}")
                continue
            status = resp.status_code
            if status == 200:
                return url, resp.content
            if status == 404:
                return url, b""
            logger.warning(f"MPOB FFB fetch attempt {attempt + 1}: HTTP {status}")
        if status == 500:
            return url, b""
        logger.error("MPOB FFB: the daily price summary isn't answering")
        return url, None

    def _read(self, day: date):
        """("ok", prices) for the month holding `day`; ("empty", None) when
        MPOB has no prices for it; ("failed", None) when the request or the
        document failed."""
        url, pdf = self.fetch(day)
        if pdf is None:
            return "failed", None
        if not pdf:
            return "empty", None
        try:
            prices = parse_ffb_pdf(pdf, day.year, day.month, url)
        except FFBParseError as e:
            # Never the document's text, which could forge log lines.
            logger.exception(f"MPOB FFB: {e} ({len(pdf)} bytes from {url})")
            return "failed", None
        return ("ok", prices) if prices else ("empty", None)

    def scrape(self, today: Optional[date] = None) -> Optional[FFBDailyPrices]:
        today = today or datetime.now(MYT).date()
        status, prices = self._read(today)
        if status == "empty" and today.day <= EARLY_IN_MONTH:
            logger.info(f"MPOB FFB: no prices yet for {today:%B %Y}; using last month's last prices")
            # A server that doesn't answer has failed, so last month's isn't
            # tried then (K23); only a month without prices falls back.
            status, prices = self._read(today.replace(day=1) - timedelta(days=1))
        if status == "ok":
            # The link carries the prices' own date. MPOB serves the whole
            # month at any day's address, so a link dated by the run would
            # stay the same while MPOB adds a day at noon, and a phone could
            # show an earlier copy of it.
            prices = replace(prices, source_url=FFB_PDF_URL.format(day=prices.date_iso))
            logger.info(f"MPOB FFB {prices.date_iso}: " + ", ".join(
                f"{region} {price:.2f}" for region, price in prices.prices.items()))
            return prices
        if status == "empty":
            logger.error(f"MPOB FFB: no prices for {today:%B %Y} on day {today.day}")
        return None

    def month_days(self, day: date) -> list:
        """Every priced day of the month holding `day`, oldest first, for the
        price history (D26). Empty when that month can't be read."""
        status, prices = self._read(day)
        return prices.days if status == "ok" else []
