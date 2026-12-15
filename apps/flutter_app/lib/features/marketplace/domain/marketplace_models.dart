final class MarketplacePrice {
  const MarketplacePrice({required this.finalMinor, required this.currency});

  factory MarketplacePrice.fromJson(Map<String, dynamic> json) =>
      MarketplacePrice(
        finalMinor: (json['final_minor'] as num?)?.toInt() ?? 0,
        currency: json['currency']?.toString() ?? 'IRR',
      );

  final int finalMinor;
  final String currency;
}

final class MarketplaceOffer {
  const MarketplaceOffer({
    required this.id,
    required this.sellerName,
    required this.sellerSlug,
    required this.skuName,
    required this.available,
    required this.leadTimeHours,
    required this.purchaseable,
    required this.authenticityPolicy,
    required this.returnPolicy,
    required this.selectionExplanation,
    required this.unavailableReasons,
    this.price,
  });

  factory MarketplaceOffer.fromJson(Map<String, dynamic> json) {
    final seller = json['seller'] as Map<String, dynamic>? ?? const {};
    final sku = json['sku'] as Map<String, dynamic>? ?? const {};
    final price = json['price'] as Map<String, dynamic>?;
    return MarketplaceOffer(
      id: json['id']?.toString() ?? '',
      sellerName: seller['display_name']?.toString() ?? '',
      sellerSlug: seller['slug']?.toString() ?? '',
      skuName: sku['name']?.toString() ?? '',
      available: (json['available'] as num?)?.toInt() ?? 0,
      leadTimeHours: (json['lead_time_hours'] as num?)?.toInt() ?? 0,
      purchaseable: json['purchaseable'] == true,
      authenticityPolicy: json['authenticity_policy']?.toString() ?? '',
      returnPolicy: json['return_policy']?.toString() ?? '',
      selectionExplanation: json['selection_explanation']?.toString() ?? '',
      unavailableReasons:
          (json['unavailable_reasons'] as List<dynamic>? ?? const [])
              .map((item) => item.toString())
              .toList(),
      price: price == null ? null : MarketplacePrice.fromJson(price),
    );
  }

  final String id;
  final String sellerName;
  final String sellerSlug;
  final String skuName;
  final int available;
  final int leadTimeHours;
  final bool purchaseable;
  final String authenticityPolicy;
  final String returnPolicy;
  final String selectionExplanation;
  final List<String> unavailableReasons;
  final MarketplacePrice? price;
}

final class ProductOffers {
  const ProductOffers({required this.selectedOfferId, required this.offers});

  factory ProductOffers.fromJson(Map<String, dynamic> json) => ProductOffers(
    selectedOfferId: json['selected_offer_id']?.toString(),
    offers: (json['offers'] as List<dynamic>? ?? const [])
        .whereType<Map<String, dynamic>>()
        .map(MarketplaceOffer.fromJson)
        .toList(),
  );

  static const empty = ProductOffers(selectedOfferId: null, offers: []);
  final String? selectedOfferId;
  final List<MarketplaceOffer> offers;
}

final class SellerApplicationSummary {
  const SellerApplicationSummary({
    required this.id,
    required this.displayName,
    required this.legalType,
    required this.status,
    required this.documents,
    required this.decisionReason,
    required this.correctiveAction,
  });

  factory SellerApplicationSummary.fromJson(Map<String, dynamic> json) =>
      SellerApplicationSummary(
        id: json['id']?.toString() ?? '',
        displayName: json['display_name']?.toString() ?? '',
        legalType: json['legal_type']?.toString() ?? '',
        status: json['status']?.toString() ?? '',
        documents: (json['documents'] as List<dynamic>? ?? const [])
            .whereType<Map<String, dynamic>>()
            .toList(),
        decisionReason: json['decision_reason']?.toString() ?? '',
        correctiveAction: json['corrective_action']?.toString() ?? '',
      );

  final String id;
  final String displayName;
  final String legalType;
  final String status;
  final List<Map<String, dynamic>> documents;
  final String decisionReason;
  final String correctiveAction;
}
