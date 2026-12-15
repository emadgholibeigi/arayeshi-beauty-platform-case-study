import 'package:arayeshi/features/operations/domain/operations_models.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('assistant result preserves safety and revisioned citations', () {
    final result = AssistantResult.fromJson({
      'answer': 'پاسخ مستند',
      'safety_label': 'grounded',
      'requires_human': false,
      'citations': [
        {'title': 'منبع', 'url': '/knowledge/source', 'revision': '7'},
      ],
    });

    expect(result.safetyLabel, 'grounded');
    expect(result.citations.single.revision, '7');
    expect(result.requiresHuman, isFalse);
  });

  test('operation receipt exposes public reference and state', () {
    final receipt = OperationReceipt.fromJson({
      'public_number': 'SRC-SYNTHETIC',
      'status': 'submitted',
    });

    expect(receipt.publicNumber, 'SRC-SYNTHETIC');
    expect(receipt.status, 'submitted');
  });
}
