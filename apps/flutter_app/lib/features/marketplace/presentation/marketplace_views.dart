import 'dart:math';

import 'package:arayeshi/features/auth/data/auth_api.dart';
import 'package:arayeshi/features/auth/domain/auth_session.dart';
import 'package:arayeshi/features/marketplace/data/marketplace_repository.dart';
import 'package:arayeshi/features/marketplace/domain/marketplace_models.dart';
import 'package:flutter/material.dart';
import 'package:image_picker/image_picker.dart';

class SellerApplicationView extends StatefulWidget {
  const SellerApplicationView({
    required this.session,
    required this.repository,
    super.key,
  });

  final AuthSession session;
  final MarketplaceRepository repository;

  @override
  State<SellerApplicationView> createState() => _SellerApplicationViewState();
}

class _SellerApplicationViewState extends State<SellerApplicationView> {
  final displayName = TextEditingController();
  final legalName = TextEditingController();
  final registrationNumber = TextEditingController();
  final taxId = TextEditingController();
  final country = TextEditingController(text: 'IR');
  String legalType = 'company';
  String message = '';
  final pendingUploads = <String, String>{};
  late Future<
    (
      List<SellerApplicationSummary>,
      List<Map<String, dynamic>>,
      List<Map<String, dynamic>>,
    )
  >
  future = _load();

  Future<
    (
      List<SellerApplicationSummary>,
      List<Map<String, dynamic>>,
      List<Map<String, dynamic>>,
    )
  >
  _load() async {
    final token = widget.session.accessToken!;
    final applications = await widget.repository.applications(token);
    final workspaces = await widget.repository.sellerWorkspaces(token);
    List<Map<String, dynamic>> appeals = const [];
    try {
      appeals = await widget.repository.sellerAppeals(token);
    } on ApiProblem {
      // An MFA challenge can be required before appeal data is displayed.
    }
    return (applications, workspaces, appeals);
  }

  @override
  void dispose() {
    displayName.dispose();
    legalName.dispose();
    registrationNumber.dispose();
    taxId.dispose();
    country.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(title: const Text('درخواست فروشندگی')),
    body: FutureBuilder(
      future: future,
      builder: (context, snapshot) {
        if (snapshot.hasError) {
          return Center(
            child: FilledButton(
              onPressed: () => setState(() => future = _load()),
              child: const Text('تلاش دوباره'),
            ),
          );
        }
        if (!snapshot.hasData) {
          return const Center(child: CircularProgressIndicator());
        }
        final (applications, workspaces, appeals) = snapshot.requireData;
        return applications.isEmpty
            ? _applicationForm(context)
            : _applicationStatus(
                context,
                applications.first,
                workspaces,
                appeals,
              );
      },
    ),
  );

  Widget _applicationForm(BuildContext context) => ListView(
    padding: const EdgeInsets.all(20),
    children: [
      Text(
        'فروشنده شوید؛ با کنترل اصالت.',
        style: Theme.of(
          context,
        ).textTheme.displaySmall?.copyWith(fontWeight: FontWeight.w900),
      ),
      const SizedBox(height: 8),
      const Text(
        'داده ثبتی رمزگذاری می‌شود. ایجاد برند و SKU فقط از صف کاتالوگ انجام می‌شود.',
      ),
      const SizedBox(height: 20),
      DropdownButtonFormField(
        initialValue: legalType,
        decoration: const InputDecoration(labelText: 'نوع شخصیت'),
        items: const [
          DropdownMenuItem(value: 'company', child: Text('شرکت')),
          DropdownMenuItem(value: 'individual', child: Text('شخص حقیقی')),
        ],
        onChanged: (value) => setState(() => legalType = value ?? 'company'),
      ),
      _field(displayName, 'نام نمایشی'),
      _field(legalName, 'نام حقوقی'),
      _field(country, 'کشور ثبت ISO', ltr: true),
      _field(registrationNumber, 'شماره ثبت', ltr: true),
      _field(taxId, 'شناسه مالیاتی', ltr: true),
      const SizedBox(height: 16),
      FilledButton.icon(
        onPressed: _create,
        icon: const Icon(Icons.lock_outline),
        label: const Text('ساخت پیش‌نویس امن'),
      ),
      Semantics(liveRegion: true, child: Text(message)),
    ],
  );

  Widget _field(
    TextEditingController controller,
    String label, {
    bool ltr = false,
  }) => Padding(
    padding: const EdgeInsets.only(top: 12),
    child: TextField(
      controller: controller,
      textDirection: ltr ? TextDirection.ltr : TextDirection.rtl,
      decoration: InputDecoration(
        labelText: label,
        border: const OutlineInputBorder(),
      ),
    ),
  );

  Widget _applicationStatus(
    BuildContext context,
    SellerApplicationSummary application,
    List<Map<String, dynamic>> workspaces,
    List<Map<String, dynamic>> appeals,
  ) {
    final types = application.legalType == 'company'
        ? const [
            'registration',
            'tax',
            'bank',
            'beneficial_owner',
            'source_of_goods',
          ]
        : const ['identity', 'bank', 'source_of_goods'];
    return ListView(
      padding: const EdgeInsets.all(20),
      children: [
        Text(
          application.displayName,
          style: Theme.of(
            context,
          ).textTheme.displaySmall?.copyWith(fontWeight: FontWeight.w900),
        ),
        Chip(label: Text(application.status)),
        if (application.decisionReason.isNotEmpty)
          Text(application.decisionReason),
        if (application.correctiveAction.isNotEmpty)
          Card(
            color: Theme.of(context).colorScheme.errorContainer,
            child: ListTile(
              title: const Text('اقدام اصلاحی'),
              subtitle: Text(application.correctiveAction),
            ),
          ),
        const _OnboardingStepper(),
        for (final type in types)
          _DocumentCard(
            type: type,
            document: application.documents
                .where((item) => item['document_type'] == type)
                .firstOrNull,
            pendingUploadId: pendingUploads[type],
            editable:
                application.status == 'draft' ||
                application.status == 'needs_info',
            onUpload: () => _upload(application, type),
            onAttach: () => _attach(application, type),
          ),
        const SizedBox(height: 16),
        if (application.status == 'draft' || application.status == 'needs_info')
          FilledButton(
            onPressed: application.documents.length >= types.length
                ? () => _submit(application)
                : null,
            child: const Text('پذیرش قرارداد نسخه‌دار و ارسال'),
          ),
        if (application.status == 'rejected' ||
            application.status == 'suspended')
          FilledButton.tonal(
            onPressed: () => _appeal(applicationId: application.id),
            child: const Text('اعتراض به تصمیم درخواست'),
          ),
        for (final workspace in workspaces)
          if (((workspace['seller'] as Map<String, dynamic>?)?['status'] ==
                  'suspended') ||
              ((workspace['seller'] as Map<String, dynamic>?)?['status'] ==
                  'revalidation_due'))
            FilledButton.tonalIcon(
              onPressed: () => _appeal(
                sellerId: (workspace['seller'] as Map<String, dynamic>)['id']
                    .toString(),
              ),
              icon: const Icon(Icons.gavel_outlined),
              label: const Text('اعتراض مستقل فروشنده'),
            ),
        for (final appeal in appeals)
          Card(
            child: ListTile(
              leading: const Icon(Icons.balance_outlined),
              title: Text('اعتراض · ${appeal['status']}'),
              subtitle: Text(
                appeal['decision']?.toString().isNotEmpty == true
                    ? appeal['decision'].toString()
                    : appeal['reason']?.toString() ?? '',
              ),
            ),
          ),
        Semantics(liveRegion: true, child: Text(message)),
      ],
    );
  }

  Future<void> _create() async {
    try {
      await widget.repository.createApplication(widget.session.accessToken!, {
        'legal_type': legalType,
        'display_name': displayName.text,
        'registration_country': country.text,
        'registration_number': registrationNumber.text,
        'tax_id': taxId.text,
        'legal_name': legalName.text,
        'beneficial_owners': <Map<String, dynamic>>[],
        'requested_scopes': <Map<String, dynamic>>[],
      });
      setState(() {
        message = 'پیش‌نویس رمزگذاری‌شده ساخته شد.';
        future = _load();
      });
    } on ApiProblem catch (error) {
      setState(() => message = error.message);
    }
  }

  Future<void> _upload(
    SellerApplicationSummary application,
    String type,
  ) async {
    final image = await ImagePicker().pickImage(
      source: ImageSource.gallery,
      imageQuality: 90,
    );
    if (image == null) return;
    try {
      final upload = await widget.repository.uploadSellerDocument(
        widget.session.accessToken!,
        bytes: await image.readAsBytes(),
        filename: image.name,
        contentType: image.mimeType ?? 'image/jpeg',
      );
      setState(() {
        pendingUploads[type] = upload['id'].toString();
        message = 'سند وارد quarantine شد؛ پس از clean شدن «اتصال» را بزنید.';
      });
    } on ApiProblem catch (error) {
      setState(() => message = error.message);
    }
  }

  Future<void> _attach(
    SellerApplicationSummary application,
    String type,
  ) async {
    final uploadId = pendingUploads[type];
    if (uploadId == null) return;
    try {
      await widget.repository.attachSellerDocument(
        widget.session.accessToken!,
        applicationId: application.id,
        uploadId: uploadId,
        documentType: type,
      );
      setState(() {
        pendingUploads.remove(type);
        message = 'سند پاک متصل شد.';
        future = _load();
      });
    } on ApiProblem catch (error) {
      setState(() => message = error.message);
    }
  }

  Future<void> _submit(SellerApplicationSummary application) async {
    try {
      await widget.repository.submitApplication(
        widget.session.accessToken!,
        application.id,
      );
      setState(() {
        message = 'درخواست برای بررسی مستقل ارسال شد.';
        future = _load();
      });
    } on ApiProblem catch (error) {
      setState(() => message = error.message);
    }
  }

  Future<void> _appeal({String? applicationId, String? sellerId}) async {
    final reason = TextEditingController();
    final accepted = await showDialog<bool>(
      context: context,
      builder: (context) => AlertDialog(
        title: const Text('درخواست بازبینی مستقل'),
        content: TextField(
          controller: reason,
          minLines: 3,
          maxLines: 6,
          decoration: const InputDecoration(
            labelText: 'دلیل، اقدام اصلاحی و شواهد',
          ),
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context, false),
            child: const Text('انصراف'),
          ),
          FilledButton(
            onPressed: () => Navigator.pop(context, true),
            child: const Text('ثبت اعتراض'),
          ),
        ],
      ),
    );
    final text = reason.text;
    reason.dispose();
    if (accepted != true || text.trim().length < 10) return;
    try {
      if (sellerId != null) {
        await widget.repository.appealSeller(
          widget.session.accessToken!,
          sellerId,
          text,
        );
      } else if (applicationId != null) {
        await widget.repository.appealApplication(
          widget.session.accessToken!,
          applicationId,
          text,
        );
      }
      setState(() {
        message = 'اعتراض ثبت و به بازبین مستقل ارجاع شد.';
        future = _load();
      });
    } on ApiProblem catch (error) {
      setState(() => message = error.message);
    }
  }
}

class _OnboardingStepper extends StatelessWidget {
  const _OnboardingStepper();
  @override
  Widget build(BuildContext context) => const Padding(
    padding: EdgeInsets.symmetric(vertical: 18),
    child: Wrap(
      spacing: 6,
      runSpacing: 6,
      children: [
        Chip(label: Text('۱ هویت')),
        Chip(label: Text('۲ اسناد')),
        Chip(label: Text('۳ قرارداد')),
        Chip(label: Text('۴ KYB')),
        Chip(label: Text('۵ Capability')),
      ],
    ),
  );
}

class _DocumentCard extends StatelessWidget {
  const _DocumentCard({
    required this.type,
    required this.document,
    required this.pendingUploadId,
    required this.editable,
    required this.onUpload,
    required this.onAttach,
  });
  final String type;
  final Map<String, dynamic>? document;
  final String? pendingUploadId;
  final bool editable;
  final VoidCallback onUpload;
  final VoidCallback onAttach;

  @override
  Widget build(BuildContext context) => Card(
    child: ListTile(
      leading: Icon(
        document == null ? Icons.upload_file : Icons.fact_check_outlined,
      ),
      title: Text(type),
      subtitle: Text(
        document == null
            ? pendingUploadId == null
                  ? 'الزامی'
                  : 'در quarantine؛ منتظر clean'
            : '${document!['status']} · scan ${document!['upload_status']}',
      ),
      trailing: !editable || document != null
          ? null
          : pendingUploadId == null
          ? IconButton(
              tooltip: 'انتخاب تصویر سند',
              onPressed: onUpload,
              icon: const Icon(Icons.add_a_photo_outlined),
            )
          : FilledButton.tonal(onPressed: onAttach, child: const Text('اتصال')),
    ),
  );
}

class SellerWorkspaceView extends StatefulWidget {
  const SellerWorkspaceView({
    required this.session,
    required this.repository,
    super.key,
  });
  final AuthSession session;
  final MarketplaceRepository repository;

  @override
  State<SellerWorkspaceView> createState() => _SellerWorkspaceViewState();
}

class _SellerWorkspaceViewState extends State<SellerWorkspaceView> {
  late Future<Map<String, dynamic>> future = _load();

  Future<Map<String, dynamic>> _load() async {
    final token = widget.session.accessToken!;
    return {
      'dashboard': await widget.repository.sellerDashboard(token),
      'offers': await widget.repository.sellerOffers(token),
      'inventory': await widget.repository.inventory(token),
      'catalog': await widget.repository.catalogItems(token),
      'requests': await widget.repository.catalogRequests(token),
      'members': await widget.repository.sellerMembers(token),
    };
  }

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(title: const Text('مرکز فروشنده')),
    body: FutureBuilder(
      future: future,
      builder: (context, snapshot) {
        if (snapshot.hasError) {
          return Center(
            child: Text('دسترسی فروشنده یا MFA این نشست آماده نیست.'),
          );
        }
        if (!snapshot.hasData) {
          return const Center(child: CircularProgressIndicator());
        }
        final data = snapshot.requireData;
        final dashboard = data['dashboard'] as Map<String, dynamic>;
        final offers = data['offers'] as List<Map<String, dynamic>>;
        final inventory = data['inventory'] as List<Map<String, dynamic>>;
        final catalog = data['catalog'] as List<Map<String, dynamic>>;
        final requests = data['requests'] as List<Map<String, dynamic>>;
        final members = data['members'] as List<Map<String, dynamic>>;
        final seller = dashboard['seller'] as Map<String, dynamic>;
        return RefreshIndicator(
          onRefresh: () async => setState(() => future = _load()),
          child: ListView(
            padding: const EdgeInsets.all(20),
            children: [
              Text(
                seller['display_name'].toString(),
                style: Theme.of(
                  context,
                ).textTheme.displaySmall?.copyWith(fontWeight: FontWeight.w900),
              ),
              Chip(label: Text(seller['status'].toString())),
              Wrap(
                spacing: 10,
                runSpacing: 10,
                children: [
                  _SellerMetric('آفر فعال', dashboard['active_offers']),
                  _SellerMetric('در انتظار', dashboard['pending_offers']),
                  _SellerMetric('موجودی کم', dashboard['low_stock']),
                  _SellerMetric('Gap باز', dashboard['open_catalog_gaps']),
                ],
              ),
              const SizedBox(height: 20),
              Text('آفرها', style: Theme.of(context).textTheme.titleLarge),
              for (final offer in offers)
                Card(
                  child: ListTile(
                    leading: const Icon(Icons.sell_outlined),
                    title: Text(offer['sku_name']?.toString() ?? ''),
                    subtitle: Text(
                      '${offer['warehouse_name']} · ${offer['source_timestamp']}',
                    ),
                    trailing: Chip(label: Text(offer['status'].toString())),
                  ),
                ),
              const SizedBox(height: 20),
              Text('موجودی', style: Theme.of(context).textTheme.titleLarge),
              for (final stock in inventory)
                Card(
                  child: ListTile(
                    leading: const Icon(Icons.inventory_2_outlined),
                    title: Text(
                      '${stock['sku_code']} · ${stock['warehouse_code']}',
                    ),
                    subtitle: Text(
                      'on-hand ${stock['on_hand']} · reserved ${stock['reserved']} · damaged ${stock['damaged']}',
                    ),
                    trailing: Text('${stock['available']}'),
                    onTap: () => _adjust(stock),
                  ),
                ),
              const SizedBox(height: 20),
              Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Text(
                    'کاتالوگ و درخواست‌ها',
                    style: Theme.of(context).textTheme.titleLarge,
                  ),
                  FilledButton.tonalIcon(
                    onPressed: _requestCatalogItem,
                    icon: const Icon(Icons.add_circle_outline),
                    label: const Text('درخواست برند/SKU'),
                  ),
                ],
              ),
              Text('${catalog.length} قلم منتشرشده قابل جست‌وجو است.'),
              for (final request in requests)
                Card(
                  child: ListTile(
                    leading: const Icon(Icons.rule_folder_outlined),
                    title: Text(request['product_name']?.toString() ?? ''),
                    subtitle: Text(request['external_sku']?.toString() ?? ''),
                    trailing: Chip(label: Text(request['status'].toString())),
                  ),
                ),
              const SizedBox(height: 20),
              Text(
                'تیم و دسترسی',
                style: Theme.of(context).textTheme.titleLarge,
              ),
              for (final member in members)
                Card(
                  child: ListTile(
                    leading: const Icon(Icons.manage_accounts_outlined),
                    title: Text(member['role']?.toString() ?? ''),
                    subtitle: Text(
                      'دامنه انبار: ${(member['warehouse_scopes'] as List<dynamic>? ?? const []).join('، ')}',
                    ),
                    trailing: Icon(
                      member['active'] == true
                          ? Icons.verified_user_outlined
                          : Icons.person_off_outlined,
                    ),
                  ),
                ),
              Card(
                color: Theme.of(context).colorScheme.surfaceContainerHighest,
                child: ListTile(
                  leading: const Icon(Icons.account_balance_outlined),
                  title: const Text('مالی و سفارش'),
                  subtitle: Text(dashboard['financial_notice'].toString()),
                ),
              ),
            ],
          ),
        );
      },
    ),
  );

  Future<void> _adjust(Map<String, dynamic> stock) async {
    final delta = TextEditingController();
    final accepted = await showDialog<bool>(
      context: context,
      builder: (context) => AlertDialog(
        title: Text('تعدیل ${stock['sku_code']}'),
        content: TextField(
          controller: delta,
          keyboardType: TextInputType.number,
          decoration: const InputDecoration(
            labelText: 'تغییر on-hand با علامت',
          ),
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context, false),
            child: const Text('انصراف'),
          ),
          FilledButton(
            onPressed: () => Navigator.pop(context, true),
            child: const Text('ثبت با دلیل'),
          ),
        ],
      ),
    );
    final value = int.tryParse(delta.text);
    delta.dispose();
    if (accepted != true || value == null) return;
    await widget.repository.adjustInventory(widget.session.accessToken!, {
      'stock_item_id': stock['id'],
      'on_hand_delta': value,
      'damaged_delta': 0,
      'reason_code': 'cycle_count',
      'reference_type': 'flutter_seller_console',
      'reference_id': 'manual-${DateTime.now().millisecondsSinceEpoch}',
      'idempotency_key':
          'flutter-${DateTime.now().microsecondsSinceEpoch}-${Random().nextInt(1 << 20)}',
      'source_label': 'Flutter seller workspace manual count',
      'source_timestamp': DateTime.now().toUtc().toIso8601String(),
    });
    setState(() => future = _load());
  }

  Future<void> _requestCatalogItem() async {
    final brand = TextEditingController();
    final product = TextEditingController();
    final reason = TextEditingController();
    var requestType = 'brand';
    final accepted = await showDialog<bool>(
      context: context,
      builder: (context) => StatefulBuilder(
        builder: (context, setDialogState) => AlertDialog(
          title: const Text('درخواست کنترل‌شده کاتالوگ'),
          content: SingleChildScrollView(
            child: Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                DropdownButtonFormField(
                  initialValue: requestType,
                  items: const [
                    DropdownMenuItem(value: 'brand', child: Text('برند')),
                    DropdownMenuItem(value: 'sku', child: Text('SKU')),
                  ],
                  onChanged: (value) =>
                      setDialogState(() => requestType = value ?? 'brand'),
                ),
                TextField(
                  controller: brand,
                  decoration: const InputDecoration(labelText: 'نام برند'),
                ),
                TextField(
                  controller: product,
                  decoration: const InputDecoration(
                    labelText: 'نام محصول (برای SKU)',
                  ),
                ),
                TextField(
                  controller: reason,
                  maxLines: 3,
                  decoration: const InputDecoration(labelText: 'دلیل و شواهد'),
                ),
              ],
            ),
          ),
          actions: [
            TextButton(
              onPressed: () => Navigator.pop(context, false),
              child: const Text('انصراف'),
            ),
            FilledButton(
              onPressed: () => Navigator.pop(context, true),
              child: const Text('ثبت در صف کارشناس'),
            ),
          ],
        ),
      ),
    );
    if (accepted == true) {
      await widget.repository
          .createCatalogRequest(widget.session.accessToken!, {
            'request_type': requestType,
            'brand_name': brand.text,
            'product_name': product.text,
            'reason': reason.text,
          });
      setState(() => future = _load());
    }
    brand.dispose();
    product.dispose();
    reason.dispose();
  }
}

class _SellerMetric extends StatelessWidget {
  const _SellerMetric(this.label, this.value);
  final String label;
  final dynamic value;
  @override
  Widget build(BuildContext context) => SizedBox(
    width: 150,
    child: Card(
      child: Padding(
        padding: const EdgeInsets.all(14),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(label),
            Text('$value', style: Theme.of(context).textTheme.headlineMedium),
          ],
        ),
      ),
    ),
  );
}
