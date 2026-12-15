import 'package:arayeshi/features/catalog/presentation/catalog_views.dart';
import 'package:arayeshi/features/marketplace/domain/marketplace_models.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  const offerPayload = {
    'selected_offer_id': 'offer-1',
    'offers': [
      {
        'id': 'offer-1',
        'seller': {'display_name': 'فروشنده تأییدشده', 'slug': 'seller'},
        'sku': {'name': 'رز ۳۵'},
        'price': {'final_minor': 4500000, 'currency': 'IRR'},
        'available': 40,
        'lead_time_hours': 24,
        'purchaseable': true,
        'authenticity_policy': 'تضمین اصالت',
        'return_policy': 'بازگشت کنترل‌شده',
        'selection_explanation': 'قیمت، موجودی و امتیاز فروشنده',
        'unavailable_reasons': <String>[],
      },
    ],
  };

  test('parses the transparent public offer projection', () {
    final offers = ProductOffers.fromJson(offerPayload);
    expect(offers.selectedOfferId, 'offer-1');
    expect(offers.offers.single.purchaseable, isTrue);
    expect(offers.offers.single.price?.finalMinor, 4500000);
    expect(offers.offers.single.available, 40);
  });

  testWidgets('renders selected offer with the Phase 5 cart action', (
    tester,
  ) async {
    await tester.pumpWidget(
      MaterialApp(
        home: Scaffold(
          body: SingleChildScrollView(
            child: OfferSection(offers: ProductOffers.fromJson(offerPayload)),
          ),
        ),
      ),
    );
    expect(find.text('قیمت و موجودی فروشندگان'), findsOneWidget);
    expect(find.text('فروشنده تأییدشده'), findsOneWidget);
    expect(find.text('منتخب'), findsOneWidget);
    await tester.tap(find.text('فروشنده تأییدشده'));
    await tester.pumpAndSettle();
    expect(find.text('تضمین اصالت'), findsOneWidget);
    expect(find.text('افزودن این آفر به سبد'), findsOneWidget);
    final button = tester.widget<FilledButton>(find.byType(FilledButton));
    expect(button.onPressed, isNull);
  });
}
