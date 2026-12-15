final class ProductReview {
  const ProductReview({
    required this.id,
    required this.rating,
    required this.body,
    required this.verifiedPurchase,
    required this.helpfulCount,
  });

  factory ProductReview.fromJson(Map<String, dynamic> json) => ProductReview(
    id: json['id']?.toString() ?? '',
    rating: (json['rating'] as num?)?.toInt() ?? 0,
    body: json['body']?.toString() ?? '',
    verifiedPurchase: json['verified_purchase'] == true,
    helpfulCount: (json['helpful_count'] as num?)?.toInt() ?? 0,
  );

  final String id;
  final int rating;
  final String body;
  final bool verifiedPurchase;
  final int helpfulCount;
}

final class ProductAnswer {
  const ProductAnswer({
    required this.identity,
    required this.body,
    required this.citations,
  });

  factory ProductAnswer.fromJson(Map<String, dynamic> json) => ProductAnswer(
    identity: json['identity_label']?.toString() ?? 'customer',
    body: json['body']?.toString() ?? '',
    citations: (json['citations'] as List<dynamic>? ?? const [])
        .whereType<Map<String, dynamic>>()
        .toList(growable: false),
  );

  final String identity;
  final String body;
  final List<Map<String, dynamic>> citations;
}

final class ProductQuestion {
  const ProductQuestion({
    required this.id,
    required this.body,
    required this.answers,
  });

  factory ProductQuestion.fromJson(Map<String, dynamic> json) =>
      ProductQuestion(
        id: json['id']?.toString() ?? '',
        body: json['body']?.toString() ?? '',
        answers: (json['answers'] as List<dynamic>? ?? const [])
            .whereType<Map<String, dynamic>>()
            .map(ProductAnswer.fromJson)
            .toList(growable: false),
      );

  final String id;
  final String body;
  final List<ProductAnswer> answers;
}

final class ProductVisualOption {
  const ProductVisualOption({
    required this.skuId,
    required this.skuName,
    required this.mode,
  });

  factory ProductVisualOption.fromJson(Map<String, dynamic> json) =>
      ProductVisualOption(
        skuId: json['sku_id']?.toString() ?? '',
        skuName: json['sku_name']?.toString() ?? '',
        mode: json['mode']?.toString() ?? '',
      );

  final String skuId;
  final String skuName;
  final String mode;
}

final class ProductEngagement {
  const ProductEngagement({
    required this.reviews,
    required this.questions,
    this.visualOptions = const [],
    this.visualDisclaimer = '',
    this.cameraAlternative = '',
  });

  final List<ProductReview> reviews;
  final List<ProductQuestion> questions;
  final List<ProductVisualOption> visualOptions;
  final String visualDisclaimer;
  final String cameraAlternative;
}

final class FeedbackReceipt {
  const FeedbackReceipt({required this.publicNumber, required this.status});

  factory FeedbackReceipt.fromJson(Map<String, dynamic> json) =>
      FeedbackReceipt(
        publicNumber: json['public_number']?.toString() ?? '',
        status: json['status']?.toString() ?? '',
      );

  final String publicNumber;
  final String status;
}
