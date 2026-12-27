// Under "FFB Reference Price" on the dashboard: whose price it is and for
// which day, linked to MPOB's own PDF so readers can check it, and what a
// dealer's price is compared with (D22). When the price isn't today's, one
// line says why: a weekend, before MPOB's noon update, MPOB unreadable, or
// not published yet or a holiday (D41).
//
// Author: SS (Claude Code), Oct 2026

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../config/links.dart';
import '../l10n/l10n_provider.dart';
import '../models/price_data.dart';
import '../models/price_day.dart';
import 'price_method_sheet.dart';
import 'source_link.dart';

class FfbSourceLine extends ConsumerWidget {
  final PriceSnapshot snapshot;

  /// The snapshot's MPOB prices.
  final FfbPriceData ffb;

  /// The time to judge the price's day by; the clock when null (tests set it).
  final DateTime? now;

  const FfbSourceLine(
      {super.key, required this.snapshot, required this.ffb, this.now});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final tr = ref.watch(trProvider);
    final locale = ref.watch(localeProvider);
    final dayNote = priceDayNoteKey(priceDayNote(ffb.date,
        carriedForward: ffb.carriedForward, now: now ?? DateTime.now()));
    return Padding(
      padding: const EdgeInsets.only(top: 4),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          SourceLink(
            label: tr('ffb_official_source')
                .replaceAll('{date}', localizedDate(ffb.date, locale)),
            url: ffb.sourceUrl ?? mpobFfbPdfUrl(DateTime.now()),
            fontSize: 13,
          ),
          if (dayNote != null)
            Padding(
              padding: const EdgeInsets.only(top: 2),
              child: Text(
                tr(dayNote),
                key: const Key('ffb_day_note'),
                style: TextStyle(fontSize: 12, color: Colors.grey.shade800),
              ),
            ),
          const SizedBox(height: 2),
          Text(
            tr('dealer_note'),
            style: TextStyle(fontSize: 12, color: Colors.grey.shade600),
          ),
          PriceMethodLink(snapshot: snapshot),
        ],
      ),
    );
  }
}
