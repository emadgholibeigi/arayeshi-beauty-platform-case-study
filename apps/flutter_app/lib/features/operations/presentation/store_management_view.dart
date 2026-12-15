import 'package:arayeshi/features/auth/domain/auth_session.dart';
import 'package:flutter/material.dart';

class StoreManagementView extends StatefulWidget {
  const StoreManagementView({required this.session, super.key});

  final AuthSession session;

  @override
  State<StoreManagementView> createState() => _StoreManagementViewState();
}

class _StoreManagementViewState extends State<StoreManagementView> {
  int selected = 0;
  late Future<List<dynamic>> data = _load();

  Future<List<dynamic>> _load() => Future.wait([
    widget.session.api.get(
      '/operations/console/dashboard/',
      accessToken: widget.session.accessToken!,
    ),
    widget.session.api.get(
      '/console-api/users/',
      accessToken: widget.session.accessToken!,
    ),
    widget.session.api.get(
      '/commerce/console/payment-providers/',
      accessToken: widget.session.accessToken!,
    ),
  ]);

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(
      title: const Text('مدیریت یکپارچه فروشگاه'),
      actions: [
        IconButton(
          tooltip: 'تازه‌سازی',
          onPressed: () => setState(() => data = _load()),
          icon: const Icon(Icons.refresh),
        ),
      ],
    ),
    body: FutureBuilder<List<dynamic>>(
      future: data,
      builder: (context, snapshot) {
        if (snapshot.hasError) {
          return Center(
            child: ConstrainedBox(
              constraints: const BoxConstraints(maxWidth: 520),
              child: Card(
                child: Padding(
                  padding: const EdgeInsets.all(24),
                  child: Column(
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      const Icon(Icons.admin_panel_settings_outlined, size: 48),
                      const SizedBox(height: 16),
                      const Text(
                        'این میزکار به نقش مدیر و نشست MFA نیاز دارد. عملیات مالی در حالت آفلاین مجاز نیست.',
                        textAlign: TextAlign.center,
                      ),
                      const SizedBox(height: 16),
                      FilledButton(
                        onPressed: () => setState(() => data = _load()),
                        child: const Text('تلاش دوباره'),
                      ),
                    ],
                  ),
                ),
              ),
            ),
          );
        }
        if (!snapshot.hasData) {
          return const Center(child: CircularProgressIndicator());
        }
        return LayoutBuilder(
          builder: (context, constraints) {
            final pages = _pages(snapshot.data!);
            if (constraints.maxWidth >= 900) {
              return Row(
                children: [
                  NavigationRail(
                    selectedIndex: selected,
                    onDestinationSelected: (value) =>
                        setState(() => selected = value),
                    labelType: NavigationRailLabelType.all,
                    destinations: const [
                      NavigationRailDestination(
                        icon: Icon(Icons.dashboard_outlined),
                        label: Text('داشبورد'),
                      ),
                      NavigationRailDestination(
                        icon: Icon(Icons.people_outline),
                        label: Text('کاربران'),
                      ),
                      NavigationRailDestination(
                        icon: Icon(Icons.payments_outlined),
                        label: Text('مالی'),
                      ),
                    ],
                  ),
                  const VerticalDivider(width: 1),
                  Expanded(child: pages[selected]),
                ],
              );
            }
            return Column(
              children: [
                NavigationBar(
                  selectedIndex: selected,
                  onDestinationSelected: (value) =>
                      setState(() => selected = value),
                  destinations: const [
                    NavigationDestination(
                      icon: Icon(Icons.dashboard_outlined),
                      label: 'داشبورد',
                    ),
                    NavigationDestination(
                      icon: Icon(Icons.people_outline),
                      label: 'کاربران',
                    ),
                    NavigationDestination(
                      icon: Icon(Icons.payments_outlined),
                      label: 'مالی',
                    ),
                  ],
                ),
                Expanded(child: pages[selected]),
              ],
            );
          },
        );
      },
    ),
  );

  List<Widget> _pages(List<dynamic> raw) {
    final dashboard = raw[0] as Map<String, dynamic>;
    final users =
        (raw[1] as Map<String, dynamic>)['results'] as List<dynamic>? ??
        const [];
    final providers =
        (raw[2] as Map<String, dynamic>)['results'] as List<dynamic>? ??
        const [];
    return [
      _DashboardPage(data: dashboard),
      _UsersPage(items: users),
      _ProvidersPage(items: providers),
    ];
  }
}

class _DashboardPage extends StatelessWidget {
  const _DashboardPage({required this.data});
  final Map<String, dynamic> data;

  @override
  Widget build(BuildContext context) {
    final fulfillment =
        data['fulfillment'] as Map<String, dynamic>? ?? const {};
    final finance = data['finance'] as Map<String, dynamic>? ?? const {};
    final support = data['support'] as Map<String, dynamic>? ?? const {};
    final metrics = <(String, dynamic)>[
      ('در انتظار ارسال', fulfillment['awaiting'] ?? 0),
      ('در مسیر', fulfillment['in_transit'] ?? 0),
      ('استثنای حمل', fulfillment['exceptions'] ?? 0),
      ('دفترکل نامتوازن', finance['unbalanced_journals'] ?? 0),
      ('تسویه معلق', finance['settlements_pending'] ?? 0),
      ('تیکت باز', support['open'] ?? 0),
      ('SLA نقض‌شده', support['sla_breached'] ?? 0),
    ];
    return GridView.extent(
      padding: const EdgeInsets.all(20),
      maxCrossAxisExtent: 280,
      mainAxisExtent: 130,
      crossAxisSpacing: 12,
      mainAxisSpacing: 12,
      children: [
        for (final metric in metrics)
          Card(
            child: Padding(
              padding: const EdgeInsets.all(20),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(metric.$1),
                  const Spacer(),
                  Text(
                    metric.$2.toString(),
                    style: Theme.of(context).textTheme.headlineMedium,
                  ),
                ],
              ),
            ),
          ),
      ],
    );
  }
}

class _UsersPage extends StatelessWidget {
  const _UsersPage({required this.items});
  final List<dynamic> items;

  @override
  Widget build(BuildContext context) => ListView.builder(
    padding: const EdgeInsets.all(20),
    itemCount: items.length,
    itemBuilder: (context, index) {
      final item = items[index] as Map<String, dynamic>;
      final identities = item['identities'] as List<dynamic>? ?? const [];
      final identity = identities.isEmpty
          ? item['id'].toString()
          : (identities.first as Map<String, dynamic>)['masked_value']
                .toString();
      final displayName = item['display_name']?.toString() ?? '';
      return Card(
        child: ListTile(
          leading: const CircleAvatar(child: Icon(Icons.person_outline)),
          title: Text(displayName.isNotEmpty ? displayName : identity),
          subtitle: Text(
            '${item['status']} · ${item['orders']} سفارش · ${item['tickets']} تیکت',
          ),
          trailing: const Icon(Icons.chevron_left),
        ),
      );
    },
  );
}

class _ProvidersPage extends StatelessWidget {
  const _ProvidersPage({required this.items});
  final List<dynamic> items;

  @override
  Widget build(BuildContext context) => ListView(
    padding: const EdgeInsets.all(20),
    children: [
      const Card(
        child: Padding(
          padding: EdgeInsets.all(16),
          child: Text(
            'تغییر provider و عملیات مالی فقط آنلاین، با MFA و ثبت دلیل انجام می‌شود.',
          ),
        ),
      ),
      for (final raw in items)
        Builder(
          builder: (context) {
            final item = raw as Map<String, dynamic>;
            return Card(
              child: SwitchListTile(
                value: item['enabled'] == true,
                onChanged: null,
                title: Text(item['display_name'].toString()),
                subtitle: Text(
                  '${item['code']} · ${item['health']} · '
                  '${item['sandbox'] == true ? 'آزمایشی' : 'واقعی'}',
                ),
              ),
            );
          },
        ),
    ],
  );
}
