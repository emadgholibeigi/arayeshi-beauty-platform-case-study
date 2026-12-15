final class CommerceCartLine {
  const CommerceCartLine({
    required this.id,
    required this.offerId,
    required this.productName,
    required this.skuName,
    required this.sellerName,
    required this.quantity,
    required this.available,
    required this.totalMinor,
    required this.changes,
  });

  factory CommerceCartLine.fromJson(Map<String, dynamic> json) {
    final current = json['current'] as Map<String, dynamic>? ?? const {};
    return CommerceCartLine(
      id: json['id']?.toString() ?? '',
      offerId: json['offer_id']?.toString() ?? '',
      productName: current['product_name']?.toString() ?? '',
      skuName: current['sku_name']?.toString() ?? '',
      sellerName: current['seller_name']?.toString() ?? '',
      quantity: (json['quantity'] as num?)?.toInt() ?? 0,
      available: (current['available'] as num?)?.toInt() ?? 0,
      totalMinor: (json['estimated_total_minor'] as num?)?.toInt() ?? 0,
      changes: (json['changes'] as List<dynamic>? ?? const [])
          .map((item) => item.toString())
          .toList(),
    );
  }

  final String id;
  final String offerId;
  final String productName;
  final String skuName;
  final String sellerName;
  final int quantity;
  final int available;
  final int totalMinor;
  final List<String> changes;
}

final class CommerceCart {
  const CommerceCart({
    required this.id,
    required this.currency,
    required this.totalMinor,
    required this.lines,
  });

  factory CommerceCart.fromJson(Map<String, dynamic> json) => CommerceCart(
    id: json['id']?.toString() ?? '',
    currency: json['currency']?.toString() ?? 'IRR',
    totalMinor: (json['estimated_total_minor'] as num?)?.toInt() ?? 0,
    lines: (json['lines'] as List<dynamic>? ?? const [])
        .whereType<Map<String, dynamic>>()
        .map(CommerceCartLine.fromJson)
        .toList(),
  );

  final String id;
  final String currency;
  final int totalMinor;
  final List<CommerceCartLine> lines;
}

final class ShippingRateChoice {
  const ShippingRateChoice({
    required this.serviceId,
    required this.name,
    required this.amountMinor,
    required this.minimumHours,
    required this.maximumHours,
  });

  factory ShippingRateChoice.fromJson(Map<String, dynamic> json) =>
      ShippingRateChoice(
        serviceId: json['service_id']?.toString() ?? '',
        name: json['name']?.toString() ?? '',
        amountMinor: (json['amount_minor'] as num?)?.toInt() ?? 0,
        minimumHours: (json['minimum_hours'] as num?)?.toInt() ?? 0,
        maximumHours: (json['maximum_hours'] as num?)?.toInt() ?? 0,
      );

  final String serviceId;
  final String name;
  final int amountMinor;
  final int minimumHours;
  final int maximumHours;
}

final class SellerShippingChoices {
  const SellerShippingChoices({
    required this.sellerId,
    required this.sellerName,
    required this.rates,
  });

  factory SellerShippingChoices.fromJson(Map<String, dynamic> json) =>
      SellerShippingChoices(
        sellerId: json['seller_id']?.toString() ?? '',
        sellerName: json['seller_name']?.toString() ?? '',
        rates: (json['rates'] as List<dynamic>? ?? const [])
            .whereType<Map<String, dynamic>>()
            .map(ShippingRateChoice.fromJson)
            .toList(),
      );

  final String sellerId;
  final String sellerName;
  final List<ShippingRateChoice> rates;
}

final class ShippingChoices {
  const ShippingChoices({required this.zoneName, required this.sellers});

  factory ShippingChoices.fromJson(Map<String, dynamic> json) {
    final zone = json['zone'] as Map<String, dynamic>? ?? const {};
    return ShippingChoices(
      zoneName: zone['name']?.toString() ?? '',
      sellers: (json['sellers'] as List<dynamic>? ?? const [])
          .whereType<Map<String, dynamic>>()
          .map(SellerShippingChoices.fromJson)
          .toList(),
    );
  }

  final String zoneName;
  final List<SellerShippingChoices> sellers;
}

final class CheckoutQuote {
  const CheckoutQuote({
    required this.id,
    required this.status,
    required this.expiresAt,
    required this.currency,
    required this.subtotalMinor,
    required this.discountMinor,
    required this.shippingMinor,
    required this.taxMinor,
    required this.totalMinor,
  });

  factory CheckoutQuote.fromJson(Map<String, dynamic> json) {
    final totals = json['totals'] as Map<String, dynamic>? ?? const {};
    return CheckoutQuote(
      id: json['id']?.toString() ?? '',
      status: json['status']?.toString() ?? '',
      expiresAt:
          DateTime.tryParse(json['expires_at']?.toString() ?? '') ??
          DateTime.fromMillisecondsSinceEpoch(0),
      currency: json['currency']?.toString() ?? 'IRR',
      subtotalMinor: (totals['subtotal_minor'] as num?)?.toInt() ?? 0,
      discountMinor:
          ((totals['item_discount_minor'] as num?)?.toInt() ?? 0) +
          ((totals['order_discount_minor'] as num?)?.toInt() ?? 0) +
          ((totals['shipping_discount_minor'] as num?)?.toInt() ?? 0),
      shippingMinor: (totals['shipping_minor'] as num?)?.toInt() ?? 0,
      taxMinor: (totals['tax_minor'] as num?)?.toInt() ?? 0,
      totalMinor: (totals['total_minor'] as num?)?.toInt() ?? 0,
    );
  }

  final String id;
  final String status;
  final DateTime expiresAt;
  final String currency;
  final int subtotalMinor;
  final int discountMinor;
  final int shippingMinor;
  final int taxMinor;
  final int totalMinor;
}

final class CommercePayment {
  const CommercePayment({
    required this.id,
    required this.status,
    required this.attemptToken,
    this.orderNumber,
  });

  factory CommercePayment.fromJson(Map<String, dynamic> json) {
    final attempt = json['attempt'] as Map<String, dynamic>?;
    final redirect = attempt?['redirect_url']?.toString() ?? '';
    return CommercePayment(
      id: json['id']?.toString() ?? '',
      status: json['status']?.toString() ?? '',
      attemptToken: redirect.contains('token=')
          ? redirect.split('token=').last
          : null,
      orderNumber: json['order_public_number']?.toString(),
    );
  }

  final String id;
  final String status;
  final String? attemptToken;
  final String? orderNumber;
}

final class CommerceOrder {
  const CommerceOrder({
    required this.number,
    required this.status,
    required this.currency,
    required this.totalMinor,
    required this.sellerOrders,
  });

  factory CommerceOrder.fromJson(Map<String, dynamic> json) {
    final totals = json['totals'] as Map<String, dynamic>? ?? const {};
    return CommerceOrder(
      number: json['public_number']?.toString() ?? '',
      status: json['status']?.toString() ?? '',
      currency: json['currency']?.toString() ?? 'IRR',
      totalMinor: (totals['total_minor'] as num?)?.toInt() ?? 0,
      sellerOrders: (json['seller_orders'] as List<dynamic>? ?? const [])
          .whereType<Map<String, dynamic>>()
          .toList(),
    );
  }

  final String number;
  final String status;
  final String currency;
  final int totalMinor;
  final List<Map<String, dynamic>> sellerOrders;
}
