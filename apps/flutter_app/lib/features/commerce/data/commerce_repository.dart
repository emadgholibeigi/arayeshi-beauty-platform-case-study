import 'dart:convert';

import 'package:arayeshi/features/auth/data/auth_api.dart';
import 'package:arayeshi/features/commerce/domain/commerce_models.dart';
import 'package:flutter_secure_storage/flutter_secure_storage.dart';
import 'package:http/http.dart' as http;

abstract interface class CommerceRepository {
  Future<CommerceCart> cart();
  Future<CommerceCart> addOffer(String offerId);
  Future<CommerceCart> updateLine(String lineId, int quantity);
  Future<void> removeLine(String lineId);
  Future<ShippingChoices> shipping(Map<String, dynamic> address);
  Future<CheckoutQuote> createCheckout({
    required Map<String, dynamic> address,
    required Map<String, dynamic> selections,
  });
  Future<List<Map<String, dynamic>>> documents();
  Future<void> confirm(String checkoutId, List<Map<String, dynamic>> documents);
  Future<CommercePayment> createPayment(String checkoutId);
  Future<CommercePayment> completePayment(String token, String outcome);
  Future<CommerceOrder> order(String number);
}

final class HttpCommerceRepository implements CommerceRepository {
  HttpCommerceRepository(
    this.baseUrl, {
    http.Client? client,
    FlutterSecureStorage? storage,
  }) : _client = client ?? http.Client(),
       _storage = storage ?? const FlutterSecureStorage();

  static const _tokenKey = 'arayeshi_guest_cart_token';
  final String baseUrl;
  final http.Client _client;
  final FlutterSecureStorage _storage;

  Future<String> _token() async {
    final existing = await _storage.read(key: _tokenKey);
    if (existing != null && existing.isNotEmpty) return existing;
    final payload = await _request(
      'POST',
      '/commerce/cart/',
      body: {'currency': 'IRR'},
      useToken: false,
    );
    final token = payload['guest_token']?.toString() ?? '';
    if (token.isEmpty) throw const ApiProblem('توکن امن سبد دریافت نشد.');
    await _storage.write(key: _tokenKey, value: token);
    return token;
  }

  Future<Map<String, dynamic>> _request(
    String method,
    String path, {
    Map<String, dynamic>? body,
    Map<String, String> headers = const {},
    bool useToken = true,
  }) async {
    final request = http.Request(method, Uri.parse('$baseUrl$path'));
    request.headers.addAll({'Accept': 'application/json', ...headers});
    if (useToken) request.headers['X-Cart-Token'] = await _token();
    if (body != null) {
      request.headers['Content-Type'] = 'application/json';
      request.body = jsonEncode(body);
    }
    final response = await http.Response.fromStream(
      await _client.send(request),
    );
    final decoded = response.body.isEmpty ? null : jsonDecode(response.body);
    if (response.statusCode < 200 || response.statusCode >= 300) {
      final problem = decoded is Map<String, dynamic>
          ? decoded
          : const <String, dynamic>{};
      throw ApiProblem(
        problem['message']?.toString() ?? 'درخواست تجارت انجام نشد.',
        code: problem['code']?.toString() ?? 'commerce_failed',
        status: response.statusCode,
      );
    }
    return decoded is Map<String, dynamic> ? decoded : const {};
  }

  @override
  Future<CommerceCart> cart() async {
    try {
      return CommerceCart.fromJson(await _request('GET', '/commerce/cart/'));
    } on ApiProblem catch (problem) {
      if (problem.status != 404) rethrow;
      await _storage.delete(key: _tokenKey);
      await _token();
      return CommerceCart.fromJson(await _request('GET', '/commerce/cart/'));
    }
  }

  @override
  Future<CommerceCart> addOffer(String offerId) async => CommerceCart.fromJson(
    await _request(
      'POST',
      '/commerce/cart/lines/',
      body: {'offer_id': offerId, 'quantity': 1},
    ),
  );

  @override
  Future<CommerceCart> updateLine(String lineId, int quantity) async =>
      CommerceCart.fromJson(
        await _request(
          'PATCH',
          '/commerce/cart/lines/$lineId/',
          body: {'quantity': quantity},
        ),
      );

  @override
  Future<void> removeLine(String lineId) async {
    await _request('DELETE', '/commerce/cart/lines/$lineId/');
  }

  @override
  Future<ShippingChoices> shipping(Map<String, dynamic> address) async =>
      ShippingChoices.fromJson(
        await _request(
          'POST',
          '/commerce/cart/shipping-options/',
          body: {'address': address},
        ),
      );

  @override
  Future<CheckoutQuote> createCheckout({
    required Map<String, dynamic> address,
    required Map<String, dynamic> selections,
  }) async => CheckoutQuote.fromJson(
    await _request(
      'POST',
      '/commerce/checkouts/',
      headers: {'Idempotency-Key': _idempotencyKey()},
      body: {
        'address': address,
        'shipping_selections': selections,
        'age_confirmed': true,
        'accept_changes': true,
      },
    ),
  );

  @override
  Future<List<Map<String, dynamic>>> documents() async {
    final payload = await _request(
      'GET',
      '/commerce/checkout-documents/',
      useToken: false,
    );
    return (payload['documents'] as List<dynamic>? ?? const [])
        .whereType<Map<String, dynamic>>()
        .toList();
  }

  @override
  Future<void> confirm(
    String checkoutId,
    List<Map<String, dynamic>> documents,
  ) async {
    await _request(
      'POST',
      '/commerce/checkouts/$checkoutId/confirm/',
      body: {'accepted_documents': documents},
    );
  }

  @override
  Future<CommercePayment> createPayment(String checkoutId) async =>
      CommercePayment.fromJson(
        await _request(
          'POST',
          '/commerce/checkouts/$checkoutId/payments/',
          headers: {'Idempotency-Key': _idempotencyKey()},
          body: {'provider': 'sandbox'},
        ),
      );

  @override
  Future<CommercePayment> completePayment(String token, String outcome) async =>
      CommercePayment.fromJson(
        await _request(
          'POST',
          '/commerce/payments/sandbox/complete/',
          body: {'attempt_token': token, 'outcome': outcome},
          useToken: false,
        ),
      );

  @override
  Future<CommerceOrder> order(String number) async => CommerceOrder.fromJson(
    await _request('GET', '/commerce/orders/${Uri.encodeComponent(number)}/'),
  );

  String _idempotencyKey() =>
      '${DateTime.now().microsecondsSinceEpoch}-${Object().hashCode}';
}
