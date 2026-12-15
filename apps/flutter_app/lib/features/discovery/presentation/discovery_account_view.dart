import 'package:arayeshi/features/auth/domain/auth_session.dart';
import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

class DiscoveryAccountView extends StatefulWidget {
  const DiscoveryAccountView({required this.session, super.key});
  final AuthSession session;

  @override
  State<DiscoveryAccountView> createState() => _DiscoveryAccountViewState();
}

class _DiscoveryAccountViewState extends State<DiscoveryAccountView> {
  late Future<List<dynamic>> future = _load();

  Future<List<dynamic>> _load() {
    final token = widget.session.accessToken!;
    return Future.wait([
      widget.session.api.get('/me/saved-searches/', accessToken: token),
      widget.session.api.get('/me/wishlists/', accessToken: token),
      widget.session.api.get('/me/comparisons/', accessToken: token),
      widget.session.api.get('/me/follows/', accessToken: token),
      widget.session.api.get('/me/recent-views/', accessToken: token),
    ]);
  }

  void _reload() => setState(() => future = _load());

  List<Map<String, dynamic>> _items(dynamic raw) =>
      (raw as List<dynamic>? ?? const [])
          .whereType<Map<String, dynamic>>()
          .toList();

  @override
  Widget build(BuildContext context) => FutureBuilder<List<dynamic>>(
    future: future,
    builder: (context, snapshot) {
      if (snapshot.connectionState != ConnectionState.done) {
        return const Center(child: CircularProgressIndicator());
      }
      if (snapshot.hasError) {
        return Center(
          child: FilledButton.icon(
            onPressed: _reload,
            icon: const Icon(Icons.refresh),
            label: const Text('تلاش دوباره'),
          ),
        );
      }
      final data = snapshot.requireData;
      final searches = _items(data[0]);
      final wishlists = _items(data[1]);
      final comparisons = _items(data[2]);
      final follows = _items(data[3]);
      final recent = _items(data[4]);
      return ListView(
        padding: const EdgeInsets.all(24),
        children: [
          Text(
            'کشف‌های ذخیره‌شده',
            style: Theme.of(
              context,
            ).textTheme.headlineMedium?.copyWith(fontWeight: FontWeight.w900),
          ),
          const SizedBox(height: 6),
          const Text('اعلان‌ها فقط با انتخاب صریح شما فعال می‌شوند.'),
          _Section(
            title: 'جست‌وجوهای ذخیره‌شده',
            empty: 'هنوز جست‌وجویی ذخیره نکرده‌اید.',
            children: searches
                .map(
                  (item) => Card(
                    child: ListTile(
                      leading: const Icon(Icons.bookmark_outline),
                      title: Text(item['name']?.toString() ?? ''),
                      subtitle: Text(
                        '${item['query']} · اعلان ${item['alert_opt_in'] == true ? 'فعال' : 'خاموش'}',
                      ),
                      onTap: () => context.go(
                        '/search?q=${Uri.encodeQueryComponent(item['query']?.toString() ?? '')}',
                      ),
                      trailing: Switch(
                        value: item['alert_opt_in'] == true,
                        onChanged: (value) async {
                          await widget.session.api.patch(
                            '/me/saved-searches/${item['id']}/',
                            {'alert_opt_in': value},
                            accessToken: widget.session.accessToken!,
                          );
                          _reload();
                        },
                      ),
                    ),
                  ),
                )
                .toList(),
          ),
          _Section(
            title: 'فهرست‌های علاقه‌مندی',
            empty: 'فهرست شما خالی است.',
            children: wishlists
                .map(
                  (list) => Card(
                    child: ExpansionTile(
                      leading: const Icon(Icons.favorite_border),
                      title: Text(list['name']?.toString() ?? ''),
                      subtitle: Text('نمایش: ${list['visibility']}'),
                      children: _items(list['items'])
                          .map(
                            (item) => ListTile(
                              title: Text(item['product']?.toString() ?? ''),
                              subtitle: Text(item['sku']?.toString() ?? ''),
                              onTap: () => context.go(
                                '/catalog/product/${item['product_slug']}',
                              ),
                            ),
                          )
                          .toList(),
                    ),
                  ),
                )
                .toList(),
          ),
          _Section(
            title: 'مقایسه‌های ذخیره‌شده',
            empty: 'مقایسه ذخیره‌شده‌ای ندارید.',
            children: comparisons
                .map(
                  (item) => Card(
                    child: ListTile(
                      leading: const Icon(Icons.compare_arrows),
                      title: Text(item['name']?.toString() ?? ''),
                      subtitle: Text(
                        '${_items(item['products']).length} محصول',
                      ),
                      onTap: () {
                        final slugs = _items(
                          item['products'],
                        ).map((product) => product['slug']).join(',');
                        context.go(
                          '/discovery/compare?products=${Uri.encodeQueryComponent(slugs)}',
                        );
                      },
                    ),
                  ),
                )
                .toList(),
          ),
          _Section(
            title: 'دنبال‌شده‌ها',
            empty: 'برند یا محصولی را دنبال نمی‌کنید.',
            children: follows
                .map(
                  (item) => Card(
                    child: ListTile(
                      leading: const Icon(Icons.notifications_active_outlined),
                      title: Text(
                        '${item['target_type']} · ${item['frequency']}',
                      ),
                      subtitle: Text('کانال ${item['channel']}'),
                      trailing: IconButton(
                        tooltip: 'لغو دنبال‌کردن',
                        onPressed: () async {
                          await widget.session.api.delete(
                            '/me/follows/${item['id']}/',
                            accessToken: widget.session.accessToken!,
                          );
                          _reload();
                        },
                        icon: const Icon(Icons.notifications_off_outlined),
                      ),
                    ),
                  ),
                )
                .toList(),
          ),
          _Section(
            title: 'آخرین مشاهده‌ها',
            empty: 'هنوز محصولی مشاهده نکرده‌اید.',
            children: recent
                .map(
                  (item) => ListTile(
                    leading: const Icon(Icons.history),
                    title: Text(item['name']?.toString() ?? ''),
                    subtitle: Text('${item['view_count']} بار'),
                    onTap: () => context.go('/catalog/product/${item['slug']}'),
                  ),
                )
                .toList(),
          ),
        ],
      );
    },
  );
}

class _Section extends StatelessWidget {
  const _Section({
    required this.title,
    required this.empty,
    required this.children,
  });
  final String title;
  final String empty;
  final List<Widget> children;

  @override
  Widget build(BuildContext context) => Padding(
    padding: const EdgeInsets.only(top: 28),
    child: Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        Text(title, style: Theme.of(context).textTheme.titleLarge),
        const SizedBox(height: 10),
        if (children.isEmpty)
          Card(child: ListTile(title: Text(empty)))
        else
          ...children,
      ],
    ),
  );
}
