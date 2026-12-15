import 'package:arayeshi/features/commerce/data/commerce_repository.dart';
import 'package:arayeshi/features/commerce/domain/commerce_models.dart';
import 'package:arayeshi/features/commerce/presentation/commerce_views.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

final class FixtureCommerce implements CommerceRepository {
  static const fixtureCart = CommerceCart(
    id: 'cart-1',
    currency: 'IRR',
    totalMinor: 9200000,
    lines: [
      CommerceCartLine(
        id: 'line-1',
        offerId: 'offer-1',
        productName: 'رژ لب منبع‌دار',
        skuName: 'رز ۳۵',
        sellerName: 'فروشنده اول',
        quantity: 1,
        available: 10,
        totalMinor: 4500000,
        changes: [],
      ),
      CommerceCartLine(
        id: 'line-2',
        offerId: 'offer-2',
        productName: 'رژ لب منبع‌دار',
        skuName: 'رز ۳۵',
        sellerName: 'فروشنده دوم',
        quantity: 1,
        available: 8,
        totalMinor: 4700000,
        changes: [],
      ),
    ],
  );

  @override
  Future<CommerceCart> addOffer(String offerId) async => fixtureCart;
  @override
  Future<CommerceCart> cart() async => fixtureCart;
  @override
  Future<void> confirm(
    String checkoutId,
    List<Map<String, dynamic>> documents,
  ) async {}
  @override
  Future<CheckoutQuote> createCheckout({
    required Map<String, dynamic> address,
    required Map<String, dynamic> selections,
  }) => throw UnimplementedError();
  @override
  Future<CommercePayment> createPayment(String checkoutId) =>
      throw UnimplementedError();
  @override
  Future<CommercePayment> completePayment(String token, String outcome) =>
      throw UnimplementedError();
  @override
  Future<List<Map<String, dynamic>>> documents() async => [];
  @override
  Future<CommerceOrder> order(String number) => throw UnimplementedError();
  @override
  Future<void> removeLine(String lineId) async {}
  @override
  Future<ShippingChoices> shipping(Map<String, dynamic> address) =>
      throw UnimplementedError();
  @override
  Future<CommerceCart> updateLine(String lineId, int quantity) async =>
      fixtureCart;
}

void main() {
  test('parses the deterministic checkout total and reservation expiry', () {
    final quote = CheckoutQuote.fromJson({
      'id': 'checkout-1',
      'status': 'quoted',
      'currency': 'IRR',
      'expires_at': '2026-08-02T10:15:00Z',
      'totals': {
        'subtotal_minor': 9200000,
        'item_discount_minor': 100000,
        'order_discount_minor': 700000,
        'shipping_minor': 550000,
        'shipping_discount_minor': 300000,
        'tax_minor': 0,
        'total_minor': 8650000,
      },
    });

    expect(quote.discountMinor, 1100000);
    expect(quote.totalMinor, 8650000);
    expect(quote.expiresAt.isUtc, isTrue);
  });

  test('parses payment redirect without retaining card data', () {
    final payment = CommercePayment.fromJson({
      'id': 'payment-1',
      'status': 'pending',
      'attempt': {'redirect_url': '/payments/sandbox?token=opaque-attempt'},
      'order_public_number': null,
    });

    expect(payment.attemptToken, 'opaque-attempt');
    expect(payment.orderNumber, isNull);
  });

  testWidgets('cart groups exact offers by seller and exposes checkout', (
    tester,
  ) async {
    await tester.pumpWidget(
      MaterialApp(home: CommerceCartView(repository: FixtureCommerce())),
    );
    await tester.pumpAndSettle();

    expect(find.text('سبد شفاف فروشندگان'), findsOneWidget);
    expect(find.text('فروشنده اول'), findsOneWidget);
    expect(find.text('فروشنده دوم'), findsOneWidget);
    expect(find.text('ادامه و انتخاب ارسال'), findsOneWidget);
  });
}
