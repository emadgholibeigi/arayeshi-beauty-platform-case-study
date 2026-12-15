import 'package:arayeshi/features/engagement/data/engagement_repository.dart';
import 'package:arayeshi/features/engagement/domain/engagement_models.dart';
import 'package:flutter/material.dart';

class ProductEngagementSection extends StatefulWidget {
  const ProductEngagementSection({
    required this.repository,
    required this.slug,
    super.key,
  });

  final EngagementRepository repository;
  final String slug;

  @override
  State<ProductEngagementSection> createState() =>
      _ProductEngagementSectionState();
}

class _ProductEngagementSectionState extends State<ProductEngagementSection> {
  late Future<ProductEngagement> result;

  @override
  void initState() {
    super.initState();
    result = widget.repository.product(widget.slug);
  }

  @override
  void didUpdateWidget(covariant ProductEngagementSection oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (oldWidget.slug != widget.slug ||
        oldWidget.repository != widget.repository) {
      result = widget.repository.product(widget.slug);
    }
  }

  @override
  Widget build(BuildContext context) => Padding(
    padding: const EdgeInsets.only(top: 28),
    child: Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
          'تجربه و پرسش‌های کاربران',
          style: Theme.of(context).textTheme.titleLarge,
        ),
        const Text('خرید تأییدشده و هویت پاسخ‌دهنده به‌صورت جدا مشخص می‌شوند.'),
        FutureBuilder(
          future: result,
          builder: (context, snapshot) {
            if (snapshot.connectionState != ConnectionState.done) {
              return const LinearProgressIndicator();
            }
            if (snapshot.hasError) {
              return ListTile(
                leading: const Icon(Icons.sync_problem_outlined),
                title: const Text('دریافت نظرها انجام نشد.'),
                trailing: IconButton(
                  onPressed: () => setState(
                    () => result = widget.repository.product(widget.slug),
                  ),
                  icon: const Icon(Icons.refresh),
                ),
              );
            }
            final engagement = snapshot.requireData;
            return Column(
              children: [
                if (engagement.visualOptions.isNotEmpty)
                  Card(
                    child: ListTile(
                      leading: const Icon(
                        Icons.face_retouching_natural_outlined,
                      ),
                      title: Text(
                        '${engagement.visualOptions.length} گزینه تطبیق بصری معتبر',
                      ),
                      subtitle: Text(
                        '${engagement.visualDisclaimer}\n${engagement.cameraAlternative}',
                      ),
                    ),
                  ),
                if (engagement.reviews.isEmpty)
                  const ListTile(
                    title: Text('هنوز نظر منتشرشده‌ای وجود ندارد.'),
                  ),
                for (final review in engagement.reviews)
                  Card(
                    child: ListTile(
                      leading: CircleAvatar(child: Text('${review.rating}')),
                      title: Text(review.body),
                      subtitle: Text(
                        '${review.verifiedPurchase ? 'خرید تأییدشده · ' : ''}${review.helpfulCount} رأی مفید',
                      ),
                    ),
                  ),
                if (engagement.questions.isNotEmpty)
                  ExpansionTile(
                    title: Text('${engagement.questions.length} پرسش منتشرشده'),
                    children: [
                      for (final question in engagement.questions)
                        ListTile(
                          title: Text(question.body),
                          subtitle: Text(
                            question.answers.isEmpty
                                ? 'در انتظار پاسخ'
                                : question.answers
                                      .map(
                                        (answer) =>
                                            '${_identity(answer.identity)}: ${answer.body}',
                                      )
                                      .join('\n'),
                          ),
                        ),
                    ],
                  ),
              ],
            );
          },
        ),
      ],
    ),
  );
}

String _identity(String value) => switch (value) {
  'seller' => 'فروشنده تأییدشده',
  'expert' => 'کارشناس',
  _ => 'مشتری',
};

class FeedbackView extends StatefulWidget {
  const FeedbackView({required this.repository, super.key});

  final EngagementRepository repository;

  @override
  State<FeedbackView> createState() => _FeedbackViewState();
}

class _FeedbackViewState extends State<FeedbackView> {
  final formKey = GlobalKey<FormState>();
  final body = TextEditingController();
  String category = 'feature_request';
  String severity = 'normal';
  bool busy = false;
  FeedbackReceipt? receipt;

  @override
  void dispose() {
    body.dispose();
    super.dispose();
  }

  Future<void> submit() async {
    if (!formKey.currentState!.validate()) return;
    setState(() => busy = true);
    try {
      final value = await widget.repository.submitFeedback(
        category: category,
        body: body.text,
        severity: severity,
      );
      if (mounted) setState(() => receipt = value);
    } catch (error) {
      if (!mounted) return;
      ScaffoldMessenger.of(
        context,
      ).showSnackBar(SnackBar(content: Text('$error')));
    } finally {
      if (mounted) setState(() => busy = false);
    }
  }

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(title: const Text('صدای شما')),
    body: ListView(
      padding: const EdgeInsets.all(20),
      children: [
        Text(
          'بازخورد و پیشنهاد',
          style: Theme.of(context).textTheme.headlineMedium,
        ),
        const Text(
          'اطلاعات تماس پیش از تحلیل حذف و موارد مشابه به یک پرونده متصل می‌شوند.',
        ),
        const SizedBox(height: 20),
        Form(
          key: formKey,
          child: Column(
            children: [
              DropdownButtonFormField(
                initialValue: category,
                decoration: const InputDecoration(labelText: 'موضوع'),
                items: const [
                  DropdownMenuItem(
                    value: 'feature_request',
                    child: Text('پیشنهاد قابلیت'),
                  ),
                  DropdownMenuItem(
                    value: 'pain_point',
                    child: Text('مشکل تجربه'),
                  ),
                  DropdownMenuItem(
                    value: 'accessibility',
                    child: Text('دسترس‌پذیری'),
                  ),
                ],
                onChanged: (value) => category = value ?? category,
              ),
              TextFormField(
                controller: body,
                minLines: 5,
                maxLines: 10,
                decoration: const InputDecoration(labelText: 'شرح بازخورد'),
                validator: (value) => (value?.trim().length ?? 0) < 3
                    ? 'شرح بیشتری بنویسید.'
                    : null,
              ),
              const SizedBox(height: 16),
              FilledButton(
                onPressed: busy ? null : submit,
                child: Text(busy ? 'در حال ثبت…' : 'ثبت بازخورد'),
              ),
            ],
          ),
        ),
        if (receipt != null)
          Card(
            child: ListTile(
              leading: const Icon(Icons.verified_outlined),
              title: Text(receipt!.publicNumber),
              subtitle: Text('وضعیت: ${receipt!.status}'),
            ),
          ),
      ],
    ),
  );
}
