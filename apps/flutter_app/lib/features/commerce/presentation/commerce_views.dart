import 'package:arayeshi/features/auth/data/auth_api.dart';
import 'package:arayeshi/features/commerce/data/commerce_repository.dart';
import 'package:arayeshi/features/commerce/domain/commerce_models.dart';
import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

String commerceMoney(int value, [String currency = 'IRR']) =>
    '${value.toString().replaceAllMapped(RegExp(r'\B(?=(\d{3})+(?!\d))'), (match) => '٬')} $currency';

class CommerceCartView extends StatefulWidget {
  const CommerceCartView({required this.repository, super.key});
  final CommerceRepository repository;

  @override
  State<CommerceCartView> createState() => _CommerceCartViewState();
}

class _CommerceCartViewState extends State<CommerceCartView> {
  late Future<CommerceCart> result = widget.repository.cart();

  void reload() => setState(() => result = widget.repository.cart());

  Future<void> update(CommerceCartLine line, int quantity) async {
    try {
      await widget.repository.updateLine(line.id, quantity);
      reload();
    } on ApiProblem catch (problem) {
      if (mounted) showProblem(context, problem.message);
    }
  }

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(title: const Text('سبد خرید')),
    body: FutureBuilder(
      future: result,
      builder: (context, snapshot) {
        if (snapshot.connectionState != ConnectionState.done) {
          return const Center(child: CircularProgressIndicator());
        }
        if (snapshot.hasError) {
          return _CommerceError(onRetry: reload);
        }
        final cart = snapshot.requireData;
        if (cart.lines.isEmpty) {
          return Center(
            child: Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                const Icon(Icons.shopping_bag_outlined, size: 56),
                const SizedBox(height: 12),
                const Text('سبد شما هنوز خالی است.'),
                TextButton(
                  onPressed: () => context.go('/catalog'),
                  child: const Text('مشاهده کاتالوگ'),
                ),
              ],
            ),
          );
        }
        final groups = <String, List<CommerceCartLine>>{};
        for (final line in cart.lines) {
          groups.putIfAbsent(line.sellerName, () => []).add(line);
        }
        return ListView(
          padding: const EdgeInsets.all(20),
          children: [
            Text(
              'سبد شفاف فروشندگان',
              style: Theme.of(
                context,
              ).textTheme.headlineMedium?.copyWith(fontWeight: FontWeight.w900),
            ),
            const Text(
              'هر آفر و واریانت دقیق حفظ شده و ارسال فروشندگان جداست.',
            ),
            const SizedBox(height: 16),
            for (final entry in groups.entries)
              Card(
                child: Column(
                  children: [
                    ListTile(
                      leading: const Icon(Icons.storefront_outlined),
                      title: Text(entry.key),
                      subtitle: const Text('ارسال جداگانه'),
                    ),
                    for (final line in entry.value)
                      ListTile(
                        title: Text(line.productName),
                        subtitle: Text(
                          '${line.skuName}\n${commerceMoney(line.totalMinor, cart.currency)}'
                          '${line.changes.isEmpty ? '' : '\nبازبینی: ${line.changes.join(' · ')}'}',
                        ),
                        isThreeLine: true,
                        trailing: Row(
                          mainAxisSize: MainAxisSize.min,
                          children: [
                            IconButton(
                              onPressed: line.quantity > 1
                                  ? () => update(line, line.quantity - 1)
                                  : null,
                              icon: const Icon(Icons.remove),
                            ),
                            Text('${line.quantity}'),
                            IconButton(
                              onPressed: line.quantity < line.available
                                  ? () => update(line, line.quantity + 1)
                                  : null,
                              icon: const Icon(Icons.add),
                            ),
                            IconButton(
                              onPressed: () async {
                                await widget.repository.removeLine(line.id);
                                reload();
                              },
                              icon: const Icon(Icons.delete_outline),
                            ),
                          ],
                        ),
                      ),
                  ],
                ),
              ),
            Card(
              child: Padding(
                padding: const EdgeInsets.all(20),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.stretch,
                  children: [
                    const Text('جمع تخمینی'),
                    Text(
                      commerceMoney(cart.totalMinor, cart.currency),
                      style: Theme.of(context).textTheme.headlineSmall,
                    ),
                    const Text('مبلغ قطعی پس از رزرو زمان‌دار محاسبه می‌شود.'),
                    const SizedBox(height: 12),
                    FilledButton(
                      onPressed: () => context.go('/checkout'),
                      child: const Text('ادامه و انتخاب ارسال'),
                    ),
                  ],
                ),
              ),
            ),
          ],
        );
      },
    ),
  );
}

class CommerceCheckoutView extends StatefulWidget {
  const CommerceCheckoutView({required this.repository, super.key});
  final CommerceRepository repository;

  @override
  State<CommerceCheckoutView> createState() => _CommerceCheckoutViewState();
}

class _CommerceCheckoutViewState extends State<CommerceCheckoutView> {
  final recipient = TextEditingController();
  final phone = TextEditingController();
  final city = TextEditingController(text: 'تهران');
  final postalCode = TextEditingController();
  final line1 = TextEditingController();
  ShippingChoices? shipping;
  final selections = <String, String>{};
  CheckoutQuote? quote;
  CommercePayment? payment;
  var accepted = false;
  var busy = false;

  Map<String, dynamic> get address => {
    'country_code': 'IR',
    'region_code': 'TEH',
    'city': city.text,
    'postal_code': postalCode.text,
    'line1': line1.text,
    'line2': '',
    'recipient_name': recipient.text,
    'phone': phone.text,
  };

  Future<void> run(Future<void> Function() action) async {
    setState(() => busy = true);
    try {
      await action();
    } on ApiProblem catch (problem) {
      if (mounted) showProblem(context, problem.message);
    } finally {
      if (mounted) setState(() => busy = false);
    }
  }

  Future<void> loadShipping() => run(() async {
    final result = await widget.repository.shipping(address);
    selections.clear();
    for (final seller in result.sellers) {
      if (seller.rates.isNotEmpty) {
        selections[seller.sellerId] = seller.rates.first.serviceId;
      }
    }
    setState(() => shipping = result);
  });

  Future<void> createQuote() => run(() async {
    final result = await widget.repository.createCheckout(
      address: address,
      selections: {
        for (final item in selections.entries)
          item.key: {'service_id': item.value},
      },
    );
    setState(() => quote = result);
  });

  Future<void> pay() => run(() async {
    final current = quote!;
    final documents = await widget.repository.documents();
    await widget.repository.confirm(current.id, documents);
    final result = await widget.repository.createPayment(current.id);
    setState(() => payment = result);
  });

  Future<void> complete(String outcome) => run(() async {
    final token = payment?.attemptToken;
    if (token == null) return;
    final result = await widget.repository.completePayment(token, outcome);
    setState(() => payment = result);
  });

  @override
  void dispose() {
    recipient.dispose();
    phone.dispose();
    city.dispose();
    postalCode.dispose();
    line1.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(title: const Text('تکمیل خرید امن')),
    body: ListView(
      padding: const EdgeInsets.all(20),
      children: [
        const _StepHeader(number: '01', title: 'نشانی و گیرنده'),
        TextField(
          controller: recipient,
          decoration: const InputDecoration(labelText: 'نام گیرنده'),
        ),
        TextField(
          controller: phone,
          decoration: const InputDecoration(labelText: 'شماره تماس'),
        ),
        TextField(
          controller: city,
          decoration: const InputDecoration(labelText: 'شهر'),
        ),
        TextField(
          controller: postalCode,
          decoration: const InputDecoration(labelText: 'کد پستی'),
        ),
        TextField(
          controller: line1,
          decoration: const InputDecoration(labelText: 'نشانی'),
        ),
        const SizedBox(height: 12),
        FilledButton(
          onPressed: busy ? null : loadShipping,
          child: const Text('بررسی روش‌های ارسال'),
        ),
        if (shipping != null) ...[
          const _StepHeader(number: '02', title: 'ارسال تفکیک‌شده'),
          Text(shipping!.zoneName),
          for (final seller in shipping!.sellers)
            Card(
              child: RadioGroup<String>(
                groupValue: selections[seller.sellerId],
                onChanged: (value) =>
                    setState(() => selections[seller.sellerId] = value ?? ''),
                child: Column(
                  children: [
                    ListTile(title: Text(seller.sellerName)),
                    for (final rate in seller.rates)
                      RadioListTile<String>(
                        value: rate.serviceId,
                        title: Text(rate.name),
                        subtitle: Text(
                          '${rate.minimumHours} تا ${rate.maximumHours} ساعت',
                        ),
                        secondary: Text(commerceMoney(rate.amountMinor)),
                      ),
                  ],
                ),
              ),
            ),
          FilledButton(
            onPressed: busy ? null : createQuote,
            child: const Text('رزرو موجودی و محاسبه نهایی'),
          ),
        ],
        if (quote != null) ...[
          const _StepHeader(number: '03', title: 'بازبینی مبلغ'),
          Card(
            child: Padding(
              padding: const EdgeInsets.all(16),
              child: Column(
                children: [
                  _TotalRow(label: 'جمع کالا', value: quote!.subtotalMinor),
                  _TotalRow(label: 'تخفیف', value: -quote!.discountMinor),
                  _TotalRow(label: 'ارسال', value: quote!.shippingMinor),
                  _TotalRow(label: 'مالیات', value: quote!.taxMinor),
                  const Divider(),
                  _TotalRow(
                    label: 'قابل پرداخت',
                    value: quote!.totalMinor,
                    strong: true,
                  ),
                  Text('اعتبار رزرو: ${quote!.expiresAt.toLocal()}'),
                ],
              ),
            ),
          ),
          CheckboxListTile(
            value: accepted,
            onChanged: (value) => setState(() => accepted = value ?? false),
            title: const Text(
              'شرایط فروش، حریم خصوصی و سیاست بازگشت را می‌پذیرم.',
            ),
          ),
          FilledButton(
            onPressed: !accepted || busy || payment != null ? null : pay,
            child: const Text('ایجاد پرداخت امن'),
          ),
        ],
        if (payment != null) ...[
          const _StepHeader(number: '04', title: 'پرداخت'),
          Card(
            child: ListTile(
              leading: const Icon(Icons.account_balance_wallet_outlined),
              title: Text('وضعیت: ${payment!.status}'),
              subtitle: const Text('درگاه sandbox برای UAT فاز ۵'),
            ),
          ),
          if (payment!.status == 'pending')
            Wrap(
              spacing: 8,
              children: [
                FilledButton(
                  onPressed: busy ? null : () => complete('captured'),
                  child: const Text('شبیه‌سازی موفق'),
                ),
                OutlinedButton(
                  onPressed: busy ? null : () => complete('failed'),
                  child: const Text('شبیه‌سازی ناموفق'),
                ),
              ],
            ),
          if (payment!.orderNumber != null)
            FilledButton.icon(
              onPressed: () => context.go('/orders/${payment!.orderNumber}'),
              icon: const Icon(Icons.receipt_long_outlined),
              label: const Text('مشاهده سفارش'),
            ),
        ],
        if (busy) const LinearProgressIndicator(),
      ],
    ),
  );
}

class CommerceOrderView extends StatefulWidget {
  const CommerceOrderView({
    required this.repository,
    required this.number,
    super.key,
  });
  final CommerceRepository repository;
  final String number;

  @override
  State<CommerceOrderView> createState() => _CommerceOrderViewState();
}

class _CommerceOrderViewState extends State<CommerceOrderView> {
  late Future<CommerceOrder> result = widget.repository.order(widget.number);

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(title: const Text('جزئیات سفارش')),
    body: FutureBuilder(
      future: result,
      builder: (context, snapshot) {
        if (snapshot.connectionState != ConnectionState.done) {
          return const Center(child: CircularProgressIndicator());
        }
        if (snapshot.hasError) {
          return _CommerceError(
            onRetry: () =>
                setState(() => result = widget.repository.order(widget.number)),
          );
        }
        final order = snapshot.requireData;
        return ListView(
          padding: const EdgeInsets.all(20),
          children: [
            Text(
              order.number,
              style: Theme.of(context).textTheme.headlineMedium,
            ),
            Text(
              '${order.status} · ${commerceMoney(order.totalMinor, order.currency)}',
            ),
            const SizedBox(height: 16),
            for (final sellerOrder in order.sellerOrders)
              Card(
                child: ExpansionTile(
                  leading: const Icon(Icons.local_shipping_outlined),
                  title: Text(
                    (sellerOrder['seller'] as Map<String, dynamic>?)?['name']
                            ?.toString() ??
                        '',
                  ),
                  subtitle: Text(sellerOrder['status']?.toString() ?? ''),
                  children: [
                    for (final line
                        in sellerOrder['lines'] as List<dynamic>? ?? const [])
                      if (line is Map<String, dynamic>)
                        ListTile(
                          title: Text(
                            (line['product']
                                        as Map<
                                          String,
                                          dynamic
                                        >?)?['product_name']
                                    ?.toString() ??
                                '',
                          ),
                          trailing: Text('× ${line['quantity']}'),
                        ),
                    for (final event
                        in sellerOrder['timeline'] as List<dynamic>? ??
                            const [])
                      if (event is Map<String, dynamic>)
                        ListTile(
                          leading: const Icon(Icons.check_circle_outline),
                          title: Text(event['to']?.toString() ?? ''),
                          subtitle: Text(event['reason']?.toString() ?? ''),
                        ),
                  ],
                ),
              ),
          ],
        );
      },
    ),
  );
}

class _StepHeader extends StatelessWidget {
  const _StepHeader({required this.number, required this.title});
  final String number;
  final String title;
  @override
  Widget build(BuildContext context) => Padding(
    padding: const EdgeInsets.only(top: 28, bottom: 12),
    child: Row(
      children: [
        CircleAvatar(child: Text(number)),
        const SizedBox(width: 10),
        Text(title, style: Theme.of(context).textTheme.titleLarge),
      ],
    ),
  );
}

class _TotalRow extends StatelessWidget {
  const _TotalRow({
    required this.label,
    required this.value,
    this.strong = false,
  });
  final String label;
  final int value;
  final bool strong;
  @override
  Widget build(BuildContext context) => Padding(
    padding: const EdgeInsets.symmetric(vertical: 6),
    child: Row(
      mainAxisAlignment: MainAxisAlignment.spaceBetween,
      children: [
        Text(label),
        Text(
          commerceMoney(value),
          style: strong ? const TextStyle(fontWeight: FontWeight.w900) : null,
        ),
      ],
    ),
  );
}

class _CommerceError extends StatelessWidget {
  const _CommerceError({required this.onRetry});
  final VoidCallback onRetry;
  @override
  Widget build(BuildContext context) => Center(
    child: Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        const Text('داده تجارت در دسترس نیست.'),
        TextButton(onPressed: onRetry, child: const Text('تلاش دوباره')),
      ],
    ),
  );
}

void showProblem(BuildContext context, String message) => ScaffoldMessenger.of(
  context,
).showSnackBar(SnackBar(content: Text(message)));
