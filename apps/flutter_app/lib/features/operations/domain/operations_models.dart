final class AssistantResult {
  const AssistantResult({
    required this.conversationId,
    required this.answer,
    required this.safetyLabel,
    required this.citations,
    required this.requiresHuman,
  });

  factory AssistantResult.fromJson(Map<String, dynamic> json) =>
      AssistantResult(
        conversationId: json['conversation_id']?.toString() ?? '',
        answer: json['answer']?.toString() ?? '',
        safetyLabel: json['safety_label']?.toString() ?? '',
        citations: (json['citations'] as List<dynamic>? ?? const [])
            .whereType<Map<String, dynamic>>()
            .map(Citation.fromJson)
            .toList(growable: false),
        requiresHuman: json['requires_human'] == true,
      );

  final String conversationId;
  final String answer;
  final String safetyLabel;
  final List<Citation> citations;
  final bool requiresHuman;
}

final class Citation {
  const Citation({
    required this.title,
    required this.url,
    required this.revision,
  });

  factory Citation.fromJson(Map<String, dynamic> json) => Citation(
    title: json['title']?.toString() ?? '',
    url: json['url']?.toString() ?? '',
    revision: json['revision']?.toString() ?? '',
  );

  final String title;
  final String url;
  final String revision;
}

final class OperationReceipt {
  const OperationReceipt({required this.publicNumber, required this.status});

  factory OperationReceipt.fromJson(Map<String, dynamic> json) =>
      OperationReceipt(
        publicNumber: json['public_number']?.toString() ?? '',
        status: json['status']?.toString() ?? '',
      );

  final String publicNumber;
  final String status;
}
