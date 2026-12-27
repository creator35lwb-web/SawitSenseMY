// Why the dashboard's MPOB price is from an earlier day (D41): the rule, and
// the line under the price's date in every language.
//
// Author: SS (Claude Code), Dec 2026

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:sawitsense_my/l10n/l10n_provider.dart';
import 'package:sawitsense_my/models/price_data.dart';
import 'package:sawitsense_my/models/price_day.dart';
import 'package:sawitsense_my/widgets/ffb_source_line.dart';

/// [hour]:[minute] Malaysian time on [day] of December 2026, as UTC.
DateTime myt(int day, int hour, [int minute = 0]) =>
    DateTime.utc(2026, 12, day, hour, minute).subtract(const Duration(hours: 8));

PriceDayNote note(String date, DateTime now, {bool carried = false}) =>
    priceDayNote(date, carriedForward: carried, now: now);

void main() {
  group('which note', () {
    test("today's price needs none, even on a weekend", () {
      expect(note('2026-12-28', myt(28, 12, 5)), PriceDayNote.none);
      expect(note('2026-12-26', myt(26, 9)), PriceDayNote.none);
    });

    test('a weekend says MPOB publishes none, even while MPOB is unreadable',
        () {
      expect(note('2026-12-24', myt(26, 10)), PriceDayNote.weekend); // Sat
      expect(note('2026-12-24', myt(27, 20), carried: true),
          PriceDayNote.weekend); // Sun, during #78
    });

    test('a weekday before 12:30 MYT waits for the noon update', () {
      expect(note('2026-12-24', myt(28, 7)), PriceDayNote.beforeNoon);
      expect(note('2026-12-24', myt(28, 12, 29)), PriceDayNote.beforeNoon);
    });

    test('a weekday from 12:30 MYT: not published yet, or a holiday', () {
      expect(note('2026-12-24', myt(28, 12, 30)), PriceDayNote.notYet);
      expect(note('2026-12-24', myt(25, 15)), PriceDayNote.notYet); // Christmas
    });

    test('a weekday with MPOB unreadable says so, whatever the hour', () {
      expect(note('2026-12-24', myt(28, 8), carried: true),
          PriceDayNote.unreadable);
      expect(note('2026-12-24', myt(28, 15), carried: true),
          PriceDayNote.unreadable);
    });

    test("the day is Malaysia's, not the phone's", () {
      // 23:30 UTC on Sun 27 Dec is 07:30 on Mon 28 Dec in Malaysia.
      expect(note('2026-12-24', DateTime.utc(2026, 12, 27, 23, 30)),
          PriceDayNote.beforeNoon);
      // 16:30 UTC on Sun 27 Dec is 00:30 on Monday, so Friday's price
      // gets Monday's morning note, not the weekend one.
      expect(malaysiaTime(DateTime.utc(2026, 12, 27, 16, 30)).weekday,
          DateTime.monday);
    });

    test('every note has a key, and none has none', () {
      expect(priceDayNoteKey(PriceDayNote.none), isNull);
      for (final n in PriceDayNote.values.where((n) => n != PriceDayNote.none)) {
        expect(priceDayNoteKey(n), startsWith('ffb_day_'));
      }
    });
  });

  Widget line(AppLocale locale, FfbPriceData ffb, DateTime now) =>
      ProviderScope(
        overrides: [
          localeProvider.overrideWith((ref) => LocaleNotifier(initial: locale)),
        ],
        child: MaterialApp(
          home: Scaffold(
            body: FfbSourceLine(
                snapshot: PriceSnapshot(
                    scrapedAt: now.toIso8601String(),
                    updatedAt: '',
                    success: true,
                    ffb: ffb),
                ffb: ffb,
                now: now),
          ),
        ),
      );

  FfbPriceData ffb(String date, {bool carried = false}) => FfbPriceData(
      date: date, regions: const [], carriedForward: carried);

  for (final locale in AppLocale.values) {
    testWidgets('the line shows under the date at 360 px (${locale.name})',
        (tester) async {
      tester.view.physicalSize = const Size(360, 800);
      tester.view.devicePixelRatio = 1;
      addTearDown(tester.view.reset);
      final strings = stringsFor(locale);
      String tr(String key) => strings[key]!;

      await tester.pumpWidget(line(locale, ffb('2026-12-24'), myt(27, 20)));
      await tester.pumpAndSettle();
      expect(tester.takeException(), isNull);
      expect(find.text(tr('ffb_day_weekend')), findsOneWidget);

      await tester.pumpWidget(
          line(locale, ffb('2026-12-24', carried: true), myt(28, 9)));
      await tester.pumpAndSettle();
      expect(find.text(tr('ffb_day_unreadable')), findsOneWidget);
    });
  }

  testWidgets("today's price shows no line", (tester) async {
    await tester.pumpWidget(line(AppLocale.en, ffb('2026-12-28'), myt(28, 12, 5)));
    await tester.pumpAndSettle();
    expect(find.byKey(const Key('ffb_day_note')), findsNothing);
  });
}
