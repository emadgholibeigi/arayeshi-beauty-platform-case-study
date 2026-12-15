import 'package:arayeshi/features/auth/data/auth_api.dart';
import 'package:arayeshi/features/operations/data/operations_repository.dart';
import 'package:arayeshi/features/operations/domain/operations_models.dart';
import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

class OperationsHubView extends StatelessWidget {
  const OperationsHubView({super.key});

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(title: const Text('خدمات و راهنمای آرایشی')),
    body: ListView(
      padding: const EdgeInsets.all(20),
      children: const [
        _OperationTile(
          '/assistant',
          Icons.auto_awesome,
          'راهنمای مستند',
          'پاسخ با منبع و کنترل ایمنی',
        ),
        _OperationTile(
          '/requests',
          Icons.add_box_outlined,
          'درخواست کالا',
          'برند، محصول، واریانت یا موجودشدن',
        ),
        _OperationTile(
          '/support',
          Icons.support_agent,
          'پشتیبانی',
          'تیکت یکپارچه و SLA شفاف',
        ),
        _OperationTile(
          '/returns',
          Icons.assignment_return_outlined,
          'مرجوعی',
          'اهلیت، بازرسی و بازپرداخت',
        ),
        _OperationTile(
          '/loyalty',
          Icons.workspace_premium_outlined,
          'وفاداری',
          'امتیاز و تاریخچه تغییرناپذیر',
        ),
        _OperationTile(
          '/feedback',
          Icons.forum_outlined,
          'صدای شما',
          'پیشنهاد، مشکل تجربه و دسترس‌پذیری',
        ),
      ],
    ),
  );
}

class _OperationTile extends StatelessWidget {
  const _OperationTile(this.path, this.icon, this.title, this.subtitle);
  final String path;
  final IconData icon;
  final String title;
  final String subtitle;

  @override
  Widget build(BuildContext context) => Card(
    child: ListTile(
      leading: Icon(icon),
      title: Text(title),
      subtitle: Text(subtitle),
      trailing: const Icon(Icons.chevron_left),
      onTap: () => context.push(path),
    ),
  );
}

class AssistantView extends StatefulWidget {
  const AssistantView({required this.repository, super.key});
  final OperationsRepository repository;

  @override
  State<AssistantView> createState() => _AssistantViewState();
}

class _AssistantViewState extends State<AssistantView> {
  final controller = TextEditingController();
  AssistantResult? result;
  String? error;
  bool busy = false;

  Future<void> submit() async {
    if (controller.text.trim().length < 3) return;
    setState(() {
      busy = true;
      error = null;
    });
    try {
      final next = await widget.repository.ask(controller.text.trim());
      if (mounted) setState(() => result = next);
    } on ApiProblem catch (problem) {
      if (mounted) setState(() => error = problem.message);
    } finally {
      if (mounted) setState(() => busy = false);
    }
  }

  @override
  void dispose() {
    controller.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(title: const Text('راهنمای مستند زیبایی')),
    body: ListView(
      padding: const EdgeInsets.all(20),
      children: [
        TextField(
          controller: controller,
          minLines: 3,
          maxLines: 7,
          decoration: const InputDecoration(
            labelText: 'سؤال شما',
            hintText: 'برای پوست حساس چطور تست پچ انجام دهم؟',
            border: OutlineInputBorder(),
          ),
        ),
        const SizedBox(height: 12),
        FilledButton.icon(
          onPressed: busy ? null : submit,
          icon: const Icon(Icons.search),
          label: Text(busy ? 'در حال بررسی منابع…' : 'دریافت پاسخ مستند'),
        ),
        const SizedBox(height: 16),
        if (error != null)
          Text(
            error!,
            style: TextStyle(color: Theme.of(context).colorScheme.error),
          ),
        if (result != null)
          Card(
            child: Padding(
              padding: const EdgeInsets.all(20),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(result!.answer, style: const TextStyle(height: 1.8)),
                  const SizedBox(height: 12),
                  Chip(label: Text(result!.safetyLabel)),
                  ...result!.citations.map(
                    (item) => ListTile(
                      contentPadding: EdgeInsets.zero,
                      leading: const Icon(Icons.verified_outlined),
                      title: Text(item.title),
                      subtitle: Text('نسخه ${item.revision}'),
                    ),
                  ),
                ],
              ),
            ),
          ),
        const Card(
          child: Padding(
            padding: EdgeInsets.all(16),
            child: Text(
              'این راهنما جایگزین پزشک نیست. در مشکل تنفس، تورم شدید یا آسیب چشم فوراً کمک پزشکی بگیرید.',
            ),
          ),
        ),
      ],
    ),
  );
}

class OperationFormView extends StatefulWidget {
  const OperationFormView({
    required this.repository,
    required this.kind,
    super.key,
  });
  final OperationsRepository repository;
  final String kind;

  @override
  State<OperationFormView> createState() => _OperationFormViewState();
}

class _OperationFormViewState extends State<OperationFormView> {
  final first = TextEditingController();
  final second = TextEditingController();
  final message = TextEditingController();
  OperationReceipt? receipt;
  String? error;
  bool busy = false;

  Future<void> submit() async {
    setState(() {
      busy = true;
      error = null;
    });
    try {
      final next = widget.kind == 'request'
          ? await widget.repository.requestProduct(
              type: 'product',
              name: first.text,
              brand: second.text,
              note: message.text,
            )
          : await widget.repository.createTicket(
              category: 'product',
              severity: 'normal',
              subject: first.text,
              message: message.text,
            );
      if (mounted) setState(() => receipt = next);
    } on ApiProblem catch (problem) {
      if (mounted) setState(() => error = problem.message);
    } finally {
      if (mounted) setState(() => busy = false);
    }
  }

  @override
  void dispose() {
    first.dispose();
    second.dispose();
    message.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final request = widget.kind == 'request';
    return Scaffold(
      appBar: AppBar(
        title: Text(request ? 'درخواست کالا یا برند' : 'ایجاد تیکت پشتیبانی'),
      ),
      body: ListView(
        padding: const EdgeInsets.all(20),
        children: [
          TextField(
            controller: first,
            decoration: InputDecoration(
              labelText: request ? 'نام دقیق محصول' : 'عنوان',
            ),
          ),
          if (request) ...[
            const SizedBox(height: 12),
            TextField(
              controller: second,
              decoration: const InputDecoration(labelText: 'برند'),
            ),
          ],
          const SizedBox(height: 12),
          TextField(
            controller: message,
            minLines: 4,
            maxLines: 8,
            decoration: const InputDecoration(
              labelText: 'توضیحات',
              border: OutlineInputBorder(),
            ),
          ),
          const SizedBox(height: 16),
          FilledButton(
            onPressed: busy ? null : submit,
            child: Text(busy ? 'در حال ثبت…' : 'ثبت امن'),
          ),
          if (error != null)
            Padding(
              padding: const EdgeInsets.only(top: 12),
              child: Text(
                error!,
                style: TextStyle(color: Theme.of(context).colorScheme.error),
              ),
            ),
          if (receipt != null)
            Card(
              child: ListTile(
                leading: const Icon(Icons.check_circle_outline),
                title: Text(receipt!.publicNumber),
                subtitle: Text(receipt!.status),
              ),
            ),
        ],
      ),
    );
  }
}

class AccountOperationView extends StatelessWidget {
  const AccountOperationView({required this.kind, super.key});
  final String kind;

  @override
  Widget build(BuildContext context) {
    final returns = kind == 'returns';
    return Scaffold(
      appBar: AppBar(title: Text(returns ? 'مرجوعی‌های من' : 'وفاداری من')),
      body: Center(
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 520),
          child: Card(
            child: Padding(
              padding: const EdgeInsets.all(24),
              child: Column(
                mainAxisSize: MainAxisSize.min,
                children: [
                  Icon(
                    returns
                        ? Icons.assignment_return_outlined
                        : Icons.workspace_premium_outlined,
                    size: 48,
                  ),
                  const SizedBox(height: 16),
                  Text(
                    returns
                        ? 'درخواست، اهلیت، بازرسی و بازپرداخت در یک timeline شفاف نمایش داده می‌شود.'
                        : 'هر کسب، مصرف، انقضا و برگشت امتیاز با موجودی پس از رویداد ثبت می‌شود.',
                    textAlign: TextAlign.center,
                    style: const TextStyle(height: 1.8),
                  ),
                  const SizedBox(height: 16),
                  FilledButton(
                    onPressed: () => context.go('/account'),
                    child: const Text('ورود به حساب من'),
                  ),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }
}
