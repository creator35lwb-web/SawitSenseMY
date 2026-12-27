// English strings for SawitSense.
const Map<String, String> enStrings = {
  // App
  'app_title': 'SawitSense MY',
  'app_tagline': 'Sawit Kita, Harga Kita',
  'app_subtitle': 'CPO Price Tracker & OER Signal',

  // Navigation
  'nav_dashboard': 'Dashboard',
  'nav_calculator': 'Fair Price',
  'nav_history': 'Price History',
  'nav_journal': 'My Sales',

  // Dashboard
  'dashboard_title': 'Daily Price Dashboard',
  'cpo_spot_price': 'CPO Spot Price',
  'ffb_reference': 'FFB Reference Price (1% OER)',
  'per_tonne': '/tonne',
  'per_1pct': '/1% OER',
  'source': 'Source',

  // Data freshness (ethical framework: GREEN <6h, AMBER 6-12h, RED >12h)
  'freshness_green': 'Up to date',
  'freshness_amber': 'Getting old',
  'freshness_red': 'Out of date',
  'freshness_hint': "Check the date before comparing with a dealer's quote.",
  'no_data': 'No price data available',
  'prices_unavailable':
      "Prices can't be loaded right now. Check your connection and try again.",
  'retry': 'Try again',

  // Indicative-mode banner (Path C — see ADR-001)
  'indicative_banner_headline':
      'Indicative prices — not official MPOB FFB Reference Price',
  'indicative_banner_body':
      'MPOB has moved the Daily FFB Reference Price behind a licensee login. '
      'Until restored, regional prices shown are derived from MPOC daily CPO '
      'settlement and MPOB monthly OER. Use as guidance, not as a legal benchmark.',
  'indicative_banner_learn_more': 'Learn more (ADR-001)',
  'indicative_chip': 'Indicative',

  // MPOB's daily FFB reference price, at the mill gate (D22)
  'ffb_official_source': 'MPOB daily reference price, {date}',
  // Why the price is from an earlier day (D41)
  'ffb_day_weekend':
      "MPOB publishes no price at weekends. This is the last trading day's price.",
  'ffb_day_before_noon':
      "MPOB publishes today's price at about noon. Until then, this is the last "
      "trading day's price.",
  'ffb_day_not_yet':
      "MPOB hasn't published today's price yet, or today is a public holiday.",
  'ffb_day_unreadable':
      "MPOB's website can't be read at the moment. These are its last prices, "
      'with their date.',
  'source_mpob': 'MPOB, at the mill gate',
  'note_miri_bintulu': 'Miri and Bintulu',
  'dealer_note':
      "MPOB's price is at the mill gate. Dealers usually pay less, to cover "
      'transport and their margin.',
  'method_link_official': 'Where do these prices come from?',
  'method_title_official': 'Where these prices come from',
  'method_official_step1_title': "MPOB's daily reference price",
  'method_official_step1_body':
      'MPOB publishes a price per 1% OER for each region on every trading day, '
      'at the mill gate. SawitSense shows it as MPOB publishes it.',
  'method_official_timing':
      'MPOB publishes at about noon on trading days. There is no new price on '
      "Saturdays, Sundays or public holidays, so SawitSense shows the last "
      "trading day's price, with its date.",
  'method_sarawak_note': "MPOB's Sarawak price is for Miri and Bintulu.",

  // How the prices are calculated (method sheet), with links to check them
  'method_link': 'How is this calculated?',
  'method_title': 'How these prices are calculated',
  'method_step1_title': 'Price per 1% OER (indicative)',
  'method_step1_same':
      'The same for every region, because it comes from one national CPO price.',
  'method_cpo_source': 'CPO price: MPOC Daily Palm Oil Prices',
  'method_factor_source': "0.93: SawitSense's documented estimate (ADR-001)",
  'method_step2_title': 'Average OER by region (MPOB)',
  'method_step2_note':
      'Your own OER is the grade your dealer or mill gives you. These are '
      "MPOB's averages for each region.",
  'method_oer_source': 'OER: MPOB Prestasi Sawit',
  'method_oer_source_month': 'OER: MPOB Prestasi Sawit (choose {month})',
  'method_step3_title': 'Your fair price',
  'method_step3_body':
      'Price per 1% OER × your graded OER = fair price per tonne. '
      'Work it out in the Fair Price calculator.',
  'method_official_note':
      "MPOB's official FFB Reference Price needs an MPOB licensee login, so it "
      "can't be linked publicly. That is why these prices are indicative.",
  'open_data': 'Open data: every price SawitSense has published',
  'region_north': 'North',
  'region_south': 'South',
  'region_central': 'Central',
  'region_east_coast': 'East Coast',
  'region_sabah': 'Sabah',
  'region_sarawak': 'Sarawak',

  // Calculator
  'calc_title': 'Fair Price Calculator',
  'calc_subtitle': 'Formula: Price/mt = Price_1% x Graded_OER%',
  'calc_region': 'Select Region',
  'calc_price_1pct': 'Price per 1% OER (RM)',
  'calc_oer': 'Graded OER (%)',
  'oer': 'OER',
  'calc_paid': 'Price Paid (RM/tonne) — optional',
  'calc_calculate': 'Calculate',
  'calc_fair_price': 'Fair Price',
  'calc_verdict': 'Verdict',
  'calc_gap': 'Gap',
  'calc_mill_gate_value': 'Mill-gate value of your fruit (MPOB)',
  'calc_oer_step': 'Each 0.25% of OER is worth RM {rm} a tonne at this price.',
  'calc_target_title': 'Target to negotiate towards',
  'calc_target': 'RM {rm} a tonne or more',
  'calc_target_note':
      'Within {pct}% of the price above, which leaves the dealer room for '
      "transport and margin. This is SawitSense's guide, not an MPOB figure.",
  'calc_short_of_target': 'RM {rm} more a tonne would reach the target.',
  'calc_transport': 'Transport taken off (RM/tonne)',
  'calc_transport_tip':
      'Optional. Only if the dealer takes it off the price above. Leave '
      'empty if the price already includes it.',
  'calc_net_price':
      'RM {paid} less RM {transport} transport = RM {net} a tonne',
  'calc_pays_for': 'This price pays for {oer}% OER',
  'calc_pays_for_avg': '{region} mills averaged {avg}% OER (MPOB, {month})',
  'calc_pays_for_note':
      'Compare offers by this number: higher is better. It does not depend '
      'on the OER a dealer names.',
  'calc_usual':
      'From My Sales: your last {n} sales paid for {oer}% OER on average.',
  'calc_usual_above':
      'This offer is RM {rm} a tonne above your usual, at this price per 1% '
      'OER.',
  'calc_usual_below':
      'This offer is RM {rm} a tonne below your usual, at this price per 1% '
      'OER.',
  'calc_usual_same': 'This offer is in line with your usual.',
  'guide_link': 'Before you accept a price: 4 checks',
  'guide_title': 'Before you accept a price',
  'guide_intro':
      "Four checks, drawn from one grower's receipts over a month: 23 sales "
      'to five dealers.',
  'guide_1_title': 'Is transport inside the price?',
  'guide_1_body':
      'Some dealers quote a price and then take transport off. Others quote '
      'it with transport inside. Example: RM 790 a tonne less RM 25 for '
      'transport is RM 765, which is less than RM 770 with transport inside. '
      'Ask first, then enter the transport in the calculator so that it '
      'compares what you keep.',
  'guide_2_title': 'The OER a dealer names is an offer',
  'guide_2_body':
      'In those receipts each dealer wrote the same OER on every load, such '
      "as 18%. That is the dealer's offer, not a measure of the fruit. A "
      "lower OER makes the same price look closer to MPOB's. So compare the "
      'price per tonne, or the OER the price pays for, which the calculator '
      'shows.',
  'guide_3_title': 'Ask a second dealer the same day',
  'guide_3_body':
      "On the same day, two dealers' prices were up to RM 40 a tonne apart. "
      'On a 5-tonne load that is RM 200.',
  'guide_4_title': "Watch whether MPOB's price has moved",
  'guide_4_body':
      "The dealers' prices moved in RM 10 steps, and more slowly than "
      "MPOB's: over the month MPOB's price rose while theirs stayed about "
      "the same. The Price History tab shows MPOB's price for the last 30 "
      "days. If it has risen and your dealer's price has not, ask for more.",
  'guide_limits':
      "This is what one grower's month showed. Dealers and districts differ, "
      'and SawitSense has found no official figure for what a dealer should '
      'pay.',
  'journal_title': 'My Sales Journal',
  'journal_privacy':
      'Your sales are kept on this phone only, in this browser. SawitSense '
      'cannot see them, and nothing is sent anywhere. Export a copy now and '
      "then: clearing the browser's data removes them.",
  'journal_not_kept':
      'This browser is not keeping the journal (a private window, or storage '
      'is blocked). Export a copy before you close the page.',
  'journal_empty':
      "No sales yet. Add one to see how its price compares with MPOB's price "
      'for that day.',
  'journal_add': 'Add a sale',
  'journal_date': 'Date of sale',
  'journal_tonnes': 'Weight (tonnes)',
  'journal_price': 'Price (RM/tonne)',
  'journal_oer': 'OER on the receipt (%)',
  'journal_oer_tip': 'Optional. The OER the dealer wrote, if any.',
  'journal_label': 'Dealer',
  'journal_label_tip':
      'Optional. A letter you choose for each dealer. No name is kept.',
  'journal_dealer': 'Dealer {label}',
  'journal_save': 'Save',
  'journal_cancel': 'Cancel',
  'journal_summary_title': 'All sales',
  'journal_summary_received': 'Received: RM {rm}',
  'journal_summary_count': 'Sales: {n} · {t} tonnes',
  'journal_summary_average': 'Average kept: RM {rm} a tonne',
  'journal_summary_pays_for': 'Your prices paid for {oer}% OER on average',
  'journal_month_total': 'Sales: {n} · {t} t · RM {rm}',
  'journal_sale_sum': '{t} t × RM {kept} = RM {total}',
  'journal_sale_pays_for': 'Pays for {oer}% OER (MPOB {price} on {date})',
  'journal_sale_below':
      'RM {rm} ({pct}%) below the mill-gate value at {oer}% OER',
  'journal_sale_above':
      'RM {rm} ({pct}%) above the mill-gate value at {oer}% OER',
  'journal_sale_no_mpob':
      "MPOB's price for that day is not in the app, so this sale cannot be "
      'compared.',
  'journal_delete': 'Delete',
  'journal_delete_confirm': 'Delete this sale?',
  'journal_delete_all': 'Delete all',
  'journal_delete_all_confirm':
      'Delete every sale ({n}) from this phone? This cannot be undone. '
      'Export a copy first if you want to keep them.',
  'journal_export': 'Export',
  'journal_import': 'Import',
  'journal_exported': 'Saved as {file} (sales: {n}).',
  'journal_export_failed': 'The file could not be saved on this device.',
  'journal_imported':
      'Sales added: {n}. Left out: {s} (already here, or not readable).',
  'journal_import_failed':
      'That file could not be read as a SawitSense journal.',
  'journal_file_note':
      'Export saves a CSV file that opens in Excel or Google Sheets. It '
      'stays wherever you save it; SawitSense never receives it. Import '
      'reads such a file back, on this phone.',
  'calc_oer_tip': 'Each 1% OER = ~RM 42+/tonne difference',
  'calc_prices_unavailable':
      "Today's prices can't be loaded. Enter the price per 1% OER from your "
      'receipt or an MPOB notice.',
  'verdict_green': 'FAIR — within 5% of benchmark',
  'verdict_amber': 'CAUTION — 5-15% below benchmark',
  'verdict_red': 'BELOW FAIR — more than 15% below benchmark',
  'verdict_badge_green': 'GREEN',
  'verdict_badge_amber': 'AMBER',
  'verdict_badge_red': 'RED',
  'validation_required': 'Required',
  'validation_number': 'Invalid number',

  // History
  'history_title': 'Price History',
  'history_series_mpob': 'MPOB price',
  'history_series_cpo': 'CPO price',
  'history_ffb_subtitle':
      "MPOB's daily price per 1% OER at the mill gate, last 30 days",
  'history_col_ffb': 'RM per 1% OER',
  'history_col_change': 'Change',
  'history_ffb_note':
      'MPOB publishes no price on Saturdays, Sundays or public holidays, so '
      'those days are not listed.',
  'history_subtitle': '30-day CPO spot price trend',
  'history_no_data': 'No historical data available yet',
  'history_col_date': 'Date',
  'history_col_cpo': 'CPO (RM/tonne)',

  // Feedback
  'feedback_title': 'Feedback',
  'feedback_helpful': 'This is helpful!',
  'feedback_confusing': 'Something is confusing',
  'feedback_wrong': 'Price looks wrong',
  'share_button': 'Share',
  'share_title': 'Share SawitSense MY',
  'share_pitch':
      'SawitSense MY: free daily palm oil prices for smallholders, in BM, '
      'English and 中文. Every figure links to its source.',
  'share_copy_link': 'Copy link',
  'share_link_copied': 'Link copied',
  'share_email': 'Email',
  'share_email_subject': 'SawitSense MY · daily palm oil prices',
  'feedback_form_note':
      "Opens a short Google Form. No sign-in needed; please don't include "
      'personal details.',
  'close': 'Close',

  // Latest from MPOB (D18)
  'mpob_updates_title': 'Latest from MPOB',
  'mpob_ffb_pdf': 'Daily FFB reference prices (PDF)',
  'mpob_news': 'Palm oil news',
  'mpob_press': 'MPOB press releases',
  'mpob_links_note': "On MPOB's website, in English and BM.",

  // Footer
  'footer_open_source': 'Open Source',
  'footer_open_data': 'Open data',
  'footer_github': 'View on GitHub',
  'footer_disclaimer':
      'Prices are for reference only; check the source shown with each price. '
      'Not financial advice.',
};
