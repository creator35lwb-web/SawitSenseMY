// Why the dashboard's MPOB price is from an earlier day (D41).
//
// MPOB publishes at about noon on trading days, and nothing on weekends or
// public holidays (method_official_timing). On those days the dashboard showed
// only an older date. This says why, in one line, whenever the price's date
// isn't today in Malaysia.
//
// The app can't tell a public holiday from a late MPOB: MPOB marks holidays
// only in its PDF. So the weekday-afternoon note names both.
//
// Author: SS (Claude Code), Dec 2026

enum PriceDayNote {
  /// The price is today's: nothing to say.
  none,

  /// Saturday or Sunday in Malaysia: MPOB publishes no price.
  weekend,

  /// MPOB couldn't be read on the last run, so these are its last prices (K7).
  unreadable,

  /// A weekday before 12:30 MYT: MPOB publishes at about noon.
  beforeNoon,

  /// A weekday from 12:30 MYT: not published yet, or a public holiday.
  notYet,
}

/// MPOB's noon update, with half an hour for SawitSense to publish it (D33).
const _noonUpdate = Duration(hours: 12, minutes: 30);

/// [now] in Malaysian time (UTC+8, no daylight saving), as a UTC DateTime
/// whose fields read as the Malaysian date and time.
DateTime malaysiaTime(DateTime now) =>
    now.toUtc().add(const Duration(hours: 8));

String _iso(DateTime d) => '${d.year.toString().padLeft(4, '0')}-'
    '${d.month.toString().padLeft(2, '0')}-${d.day.toString().padLeft(2, '0')}';

/// Which note the price dated [isoDate] needs at [now].
PriceDayNote priceDayNote(String isoDate,
    {required bool carriedForward, required DateTime now}) {
  final myt = malaysiaTime(now);
  if (isoDate == _iso(myt)) return PriceDayNote.none;
  if (myt.weekday == DateTime.saturday || myt.weekday == DateTime.sunday) {
    return PriceDayNote.weekend;
  }
  if (carriedForward) return PriceDayNote.unreadable;
  final sinceMidnight = Duration(hours: myt.hour, minutes: myt.minute);
  return sinceMidnight < _noonUpdate
      ? PriceDayNote.beforeNoon
      : PriceDayNote.notYet;
}

/// The l10n key for [note], or null for none.
String? priceDayNoteKey(PriceDayNote note) => switch (note) {
      PriceDayNote.none => null,
      PriceDayNote.weekend => 'ffb_day_weekend',
      PriceDayNote.unreadable => 'ffb_day_unreadable',
      PriceDayNote.beforeNoon => 'ffb_day_before_noon',
      PriceDayNote.notYet => 'ffb_day_not_yet',
    };
