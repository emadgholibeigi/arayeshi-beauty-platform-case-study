import 'package:arayeshi/features/engagement/data/engagement_repository.dart';
import 'package:arayeshi/features/engagement/domain/engagement_models.dart';
import 'package:arayeshi/features/engagement/presentation/engagement_views.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

final class FakeEngagementRepository implements EngagementRepository {
  @override
  Future<ProductEngagement> product(String slug) async =>
      const ProductEngagement(
        reviews: [
          ProductReview(
            id: 'review-1',
            rating: 5,
            body: 'تجربه روشن و قابل فهم',
            verifiedPurchase: true,
            helpfulCount: 3,
          ),
        ],
        questions: [
          ProductQuestion(
            id: 'question-1',
            body: 'برای پوست حساس مناسب است؟',
            answers: [
              ProductAnswer(
                identity: 'expert',
                body: 'ابتدا تست پچ انجام دهید.',
                citations: [],
              ),
            ],
          ),
        ],
        visualOptions: [
          ProductVisualOption(
            skuId: 'sku-1',
            skuName: 'رنگ نمونه',
            mode: 'try_on',
          ),
        ],
        visualDisclaimer: 'نتیجه تخمینی است.',
        cameraAlternative: 'انتخاب دستی همیشه در دسترس است.',
      );

  @override
  Future<FeedbackReceipt> submitFeedback({
    required String category,
    required String body,
    required String severity,
  }) async =>
      const FeedbackReceipt(publicNumber: 'VOC-TEST', status: 'submitted');
}

void main() {
  testWidgets(
    'product engagement distinguishes verified reviews and expert answers',
    (tester) async {
      await tester.pumpWidget(
        MaterialApp(
          home: Scaffold(
            body: SingleChildScrollView(
              child: ProductEngagementSection(
                repository: FakeEngagementRepository(),
                slug: 'fixture-product',
              ),
            ),
          ),
        ),
      );
      await tester.pumpAndSettle();
      expect(find.text('خرید تأییدشده · 3 رأی مفید'), findsOneWidget);
      expect(find.textContaining('گزینه تطبیق بصری معتبر'), findsOneWidget);
      expect(find.textContaining('انتخاب دستی'), findsOneWidget);
      await tester.tap(find.textContaining('پرسش منتشرشده'));
      await tester.pumpAndSettle();
      expect(find.textContaining('کارشناس:'), findsOneWidget);
    },
  );
}
