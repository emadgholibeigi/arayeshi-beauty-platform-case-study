import 'dart:convert';

import 'package:arayeshi/features/auth/domain/auth_session.dart';
import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

class AccountOverview extends StatelessWidget {
  const AccountOverview({required this.session, super.key});
  final AuthSession session;
  @override
  Widget build(BuildContext context) => _Page(
    title: 'فضای شخصی من',
    eyebrow: 'MY BEAUTY SPACE',
    child: FutureBuilder<dynamic>(
      future: session.api.get('/me/', accessToken: session.accessToken!),
      builder: (context, snapshot) {
        if (!snapshot.hasData) {
          return const Center(child: CircularProgressIndicator());
        }
        final me = snapshot.data as Map<String, dynamic>;
        final roles = me['roles'] as List<dynamic>? ?? const [];
        final roleCodes = roles
            .whereType<Map<String, dynamic>>()
            .where((item) => item['active'] == true)
            .map((item) => item['code']?.toString() ?? '')
            .toSet();
        final hasSellerRole = roleCodes.any(
          (item) => item.startsWith('seller_'),
        );
        final hasManagerRole = roleCodes.any(
          (item) => const {
            'system_admin',
            'general_manager',
            'platform_store_manager',
          }.contains(item),
        );
        return Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Wrap(
              spacing: 12,
              runSpacing: 12,
              children: [
                _Metric(
                  label: 'هویت تأییدشده',
                  value:
                      '${(me['identities'] as List<dynamic>? ?? const []).length}',
                ),
                _Metric(
                  label: 'MFA',
                  value: me['mfa_enabled'] == true ? 'فعال' : 'اختیاری',
                ),
                _Metric(
                  label: 'نقش',
                  value: roles.isEmpty
                      ? 'customer'
                      : (roles.first as Map<String, dynamic>)['code']
                            .toString(),
                ),
              ],
            ),
            const SizedBox(height: 24),
            FilledButton.tonalIcon(
              onPressed: () => context.go(
                hasSellerRole ? '/seller-workspace' : '/account/seller',
              ),
              icon: const Icon(Icons.storefront_outlined),
              label: Text(
                hasSellerRole ? 'ورود به پنل فروشنده' : 'درخواست فروشندگی',
              ),
            ),
            if (hasManagerRole) ...[
              const SizedBox(height: 12),
              FilledButton.icon(
                onPressed: () => context.go('/store-management'),
                icon: const Icon(Icons.admin_panel_settings_outlined),
                label: const Text('پنل مدیر فروشگاه'),
              ),
            ],
            const SizedBox(height: 12),
            FilledButton.tonalIcon(
              onPressed: () async {
                await session.logout();
                if (context.mounted) context.go('/login');
              },
              icon: const Icon(Icons.logout),
              label: const Text('خروج امن'),
            ),
          ],
        );
      },
    ),
  );
}

class ProfileView extends StatefulWidget {
  const ProfileView({required this.session, super.key});
  final AuthSession session;
  @override
  State<ProfileView> createState() => _ProfileViewState();
}

class AddressesView extends StatefulWidget {
  const AddressesView({required this.session, super.key});

  final AuthSession session;

  @override
  State<AddressesView> createState() => _AddressesViewState();
}

class _AddressesViewState extends State<AddressesView> {
  late Future<dynamic> future;

  @override
  void initState() {
    super.initState();
    future = _load();
  }

  Future<dynamic> _load() => widget.session.api.get(
    '/me/addresses/',
    accessToken: widget.session.accessToken!,
  );

  @override
  Widget build(BuildContext context) => _Page(
    title: 'نشانی‌های من',
    eyebrow: 'DELIVERY',
    child: FutureBuilder<dynamic>(
      future: future,
      builder: (context, snapshot) {
        if (snapshot.hasError) {
          return _OfflineState(onRetry: () => setState(() => future = _load()));
        }
        if (!snapshot.hasData) {
          return const Center(child: CircularProgressIndicator());
        }
        final items = snapshot.data as List<dynamic>;
        return Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            ...items.map((raw) {
              final item = raw as Map<String, dynamic>;
              final private = item['private'] as Map<String, dynamic>;
              return Card(
                child: ListTile(
                  leading: Icon(
                    item['is_default'] == true
                        ? Icons.home
                        : Icons.location_on_outlined,
                  ),
                  title: Text(item['label'].toString()),
                  subtitle: Text(
                    '${private['recipient']} · ${item['city']}\n${private['line']}',
                  ),
                  isThreeLine: true,
                  trailing: IconButton(
                    tooltip: 'حذف نشانی',
                    icon: const Icon(Icons.delete_outline),
                    onPressed: () async {
                      await widget.session.api.delete(
                        '/me/addresses/${item['id']}/',
                        accessToken: widget.session.accessToken!,
                      );
                      setState(() => future = _load());
                    },
                  ),
                ),
              );
            }),
            const SizedBox(height: 16),
            FilledButton.icon(
              onPressed: _add,
              icon: const Icon(Icons.add_location_alt_outlined),
              label: const Text('افزودن نشانی'),
            ),
          ],
        );
      },
    ),
  );

  Future<void> _add() async {
    final label = TextEditingController();
    final recipient = TextEditingController();
    final phone = TextEditingController();
    final city = TextEditingController();
    final district = TextEditingController();
    final postalCode = TextEditingController();
    final plate = TextEditingController();
    final unit = TextEditingController();
    final line = TextEditingController();
    final accepted = await showDialog<bool>(
      context: context,
      builder: (context) => AlertDialog(
        title: const Text('نشانی جدید'),
        content: SizedBox(
          width: 460,
          child: SingleChildScrollView(
            child: Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                TextField(
                  controller: label,
                  decoration: const InputDecoration(labelText: 'عنوان'),
                ),
                TextField(
                  controller: recipient,
                  decoration: const InputDecoration(labelText: 'تحویل‌گیرنده'),
                ),
                TextField(
                  controller: phone,
                  textDirection: TextDirection.ltr,
                  decoration: const InputDecoration(labelText: 'شماره تماس'),
                ),
                TextField(
                  controller: city,
                  decoration: const InputDecoration(labelText: 'شهر'),
                ),
                TextField(
                  controller: district,
                  decoration: const InputDecoration(labelText: 'منطقه'),
                ),
                TextField(
                  controller: postalCode,
                  keyboardType: TextInputType.number,
                  maxLength: 10,
                  textDirection: TextDirection.ltr,
                  decoration: const InputDecoration(
                    labelText: 'کدپستی ده‌رقمی',
                  ),
                ),
                Row(
                  children: [
                    Expanded(
                      child: TextField(
                        controller: plate,
                        decoration: const InputDecoration(labelText: 'پلاک'),
                      ),
                    ),
                    const SizedBox(width: 12),
                    Expanded(
                      child: TextField(
                        controller: unit,
                        decoration: const InputDecoration(labelText: 'واحد'),
                      ),
                    ),
                  ],
                ),
                TextField(
                  controller: line,
                  maxLines: 3,
                  decoration: const InputDecoration(labelText: 'نشانی کامل'),
                ),
              ],
            ),
          ),
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context, false),
            child: const Text('انصراف'),
          ),
          FilledButton(
            onPressed: () => Navigator.pop(context, true),
            child: const Text('ثبت'),
          ),
        ],
      ),
    );
    if (accepted == true && mounted) {
      await widget.session.api.post('/me/addresses/', {
        'label': label.text,
        'recipient': recipient.text,
        'phone': phone.text,
        'line': line.text,
        'postal_code': postalCode.text,
        'district': district.text,
        'plate': plate.text,
        'unit': unit.text,
        'country_code': 'IR',
        'region_code': '',
        'city': city.text,
        'is_default': false,
      }, accessToken: widget.session.accessToken);
      setState(() => future = _load());
    }
    label.dispose();
    recipient.dispose();
    phone.dispose();
    city.dispose();
    district.dispose();
    postalCode.dispose();
    plate.dispose();
    unit.dispose();
    line.dispose();
  }
}

class _ProfileViewState extends State<ProfileView> {
  final name = TextEditingController();
  String message = '';
  @override
  void initState() {
    super.initState();
    widget.session.api
        .get('/me/', accessToken: widget.session.accessToken!)
        .then((value) {
          final profile =
              (value as Map<String, dynamic>)['profile']
                  as Map<String, dynamic>?;
          name.text = profile?['display_name']?.toString() ?? '';
        });
  }

  @override
  void dispose() {
    name.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => _Page(
    title: 'پروفایل و ترجیحات',
    eyebrow: 'PROFILE',
    child: Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        TextField(
          controller: name,
          decoration: const InputDecoration(
            labelText: 'نام نمایشی',
            border: OutlineInputBorder(),
          ),
        ),
        const SizedBox(height: 16),
        FilledButton(
          onPressed: () async {
            await widget.session.api.patch('/me/', {
              'display_name': name.text,
            }, accessToken: widget.session.accessToken!);
            setState(() => message = 'ذخیره شد.');
          },
          child: const Text('ذخیره تغییرات'),
        ),
        Semantics(liveRegion: true, child: Text(message)),
      ],
    ),
  );
}

class SecurityView extends StatefulWidget {
  const SecurityView({required this.session, super.key});
  final AuthSession session;
  @override
  State<SecurityView> createState() => _SecurityViewState();
}

class _SecurityViewState extends State<SecurityView> {
  late Future<dynamic> future;
  @override
  void initState() {
    super.initState();
    future = _load();
  }

  Future<dynamic> _load() => widget.session.api.get(
    '/me/sessions/',
    accessToken: widget.session.accessToken!,
  );
  @override
  Widget build(BuildContext context) => _Page(
    title: 'امنیت و نشست‌ها',
    eyebrow: 'SECURITY',
    child: FutureBuilder<dynamic>(
      future: future,
      builder: (context, snapshot) {
        if (!snapshot.hasData) {
          return const Center(child: CircularProgressIndicator());
        }
        final items = snapshot.data as List<dynamic>;
        return Column(
          children: items.map((raw) {
            final item = raw as Map<String, dynamic>;
            final device = item['device'] as Map<String, dynamic>;
            return Card(
              child: ListTile(
                leading: const Icon(Icons.devices),
                title: Text(device['name'].toString()),
                subtitle: Text(
                  '${device['platform']} · ${item['current'] == true ? 'نشست فعلی' : 'فعال'}',
                ),
                trailing: IconButton(
                  tooltip: 'ابطال نشست',
                  onPressed: item['revoked_at'] != null
                      ? null
                      : () async {
                          await widget.session.api.delete(
                            '/me/sessions/${item['id']}/',
                            accessToken: widget.session.accessToken!,
                          );
                          setState(() => future = _load());
                        },
                  icon: const Icon(Icons.logout),
                ),
              ),
            );
          }).toList(),
        );
      },
    ),
  );
}

class PrivacyView extends StatefulWidget {
  const PrivacyView({required this.session, super.key});
  final AuthSession session;
  @override
  State<PrivacyView> createState() => _PrivacyViewState();
}

class _PrivacyViewState extends State<PrivacyView> {
  late Future<dynamic> future;
  String result = '';
  @override
  void initState() {
    super.initState();
    future = _load();
  }

  Future<dynamic> _load() => widget.session.api.get(
    '/me/consent-documents/',
    accessToken: widget.session.accessToken!,
  );
  @override
  Widget build(BuildContext context) => _Page(
    title: 'رضایت و حریم خصوصی',
    eyebrow: 'PRIVACY CENTER',
    child: FutureBuilder<dynamic>(
      future: future,
      builder: (context, snapshot) {
        if (!snapshot.hasData) {
          return const Center(child: CircularProgressIndicator());
        }
        final items = snapshot.data as List<dynamic>;
        return Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            ...items.map((raw) {
              final item = raw as Map<String, dynamic>;
              return SwitchListTile(
                title: Text(item['title'].toString()),
                subtitle: Text('نسخه ${item['version']}'),
                value: item['granted'] == true,
                onChanged: item['required'] == true && item['granted'] == true
                    ? null
                    : (enabled) async {
                        await widget.session.api.post(
                          enabled
                              ? '/me/consents/grant/'
                              : '/me/consents/withdraw/',
                          {'document_id': item['id']},
                          accessToken: widget.session.accessToken,
                          headers: enabled
                              ? {
                                  'Idempotency-Key': DateTime.now()
                                      .microsecondsSinceEpoch
                                      .toString(),
                                }
                              : const {},
                        );
                        setState(() => future = _load());
                      },
              );
            }),
            const Divider(),
            OutlinedButton.icon(
              onPressed: () async {
                final value = await widget.session.api.post(
                  '/privacy/export/',
                  {},
                  accessToken: widget.session.accessToken,
                );
                setState(
                  () => result = const JsonEncoder.withIndent(
                    '  ',
                  ).convert(value),
                );
              },
              icon: const Icon(Icons.download_outlined),
              label: const Text('آماده‌سازی خروجی داده'),
            ),
            if (result.isNotEmpty)
              SelectableText(
                result,
                textDirection: TextDirection.ltr,
                maxLines: 8,
              ),
          ],
        );
      },
    ),
  );
}

class _Page extends StatelessWidget {
  const _Page({
    required this.title,
    required this.eyebrow,
    required this.child,
  });
  final String title;
  final String eyebrow;
  final Widget child;
  @override
  Widget build(BuildContext context) => SafeArea(
    child: SingleChildScrollView(
      padding: const EdgeInsets.all(24),
      child: Center(
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 900),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Text(
                eyebrow,
                textDirection: TextDirection.ltr,
                style: TextStyle(
                  color: Theme.of(context).colorScheme.secondary,
                  fontWeight: FontWeight.w800,
                ),
              ),
              const SizedBox(height: 8),
              Text(
                title,
                style: Theme.of(
                  context,
                ).textTheme.displaySmall?.copyWith(fontWeight: FontWeight.w900),
              ),
              const SizedBox(height: 24),
              child,
            ],
          ),
        ),
      ),
    ),
  );
}

class _Metric extends StatelessWidget {
  const _Metric({required this.label, required this.value});
  final String label;
  final String value;
  @override
  Widget build(BuildContext context) => SizedBox(
    width: 250,
    child: Card(
      child: Padding(
        padding: const EdgeInsets.all(20),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(label),
            const SizedBox(height: 8),
            Text(
              value,
              style: Theme.of(
                context,
              ).textTheme.headlineSmall?.copyWith(fontWeight: FontWeight.w900),
            ),
          ],
        ),
      ),
    ),
  );
}

class _OfflineState extends StatelessWidget {
  const _OfflineState({required this.onRetry});
  final VoidCallback onRetry;
  @override
  Widget build(BuildContext context) => Center(
    child: Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        const Icon(Icons.cloud_off_outlined, size: 48),
        const SizedBox(height: 12),
        const Text('اطلاعات آنلاین در دسترس نیست.'),
        TextButton(onPressed: onRetry, child: const Text('تلاش دوباره')),
      ],
    ),
  );
}
