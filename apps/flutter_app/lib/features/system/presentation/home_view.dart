import 'package:arayeshi/core/theme/app_theme.dart';
import 'package:arayeshi/features/system/domain/health_service.dart';
import 'package:arayeshi/features/system/domain/health_status.dart';
import 'package:arayeshi/features/system/presentation/home_view_model.dart';
import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

class HomeView extends StatefulWidget {
  const HomeView({required this.healthService, super.key});

  final HealthService healthService;

  @override
  State<HomeView> createState() => _HomeViewState();
}

class _HomeViewState extends State<HomeView> {
  late final HomeViewModel viewModel;

  @override
  void initState() {
    super.initState();
    viewModel = HomeViewModel(widget.healthService)..checkHealth();
  }

  @override
  void dispose() {
    viewModel.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return ListenableBuilder(
      listenable: viewModel,
      builder: (context, _) => LayoutBuilder(
        builder: (context, constraints) {
          final content = _Content(status: viewModel.status);
          if (constraints.maxWidth < 900) {
            return Scaffold(
              appBar: AppBar(title: const Text('آرایشی')),
              body: content,
              bottomNavigationBar: NavigationBar(
                selectedIndex: 0,
                onDestinationSelected: (index) {
                  if (index == 1) context.go('/search');
                  if (index == 2) context.go('/cart');
                },
                destinations: const [
                  NavigationDestination(
                    icon: Icon(Icons.home_outlined),
                    label: 'خانه',
                  ),
                  NavigationDestination(
                    icon: Icon(Icons.search),
                    label: 'جست‌وجو',
                  ),
                  NavigationDestination(
                    icon: Icon(Icons.shopping_bag_outlined),
                    label: 'سبد',
                  ),
                ],
              ),
            );
          }
          return Scaffold(
            body: Row(
              children: [
                NavigationRail(
                  extended: true,
                  selectedIndex: 0,
                  onDestinationSelected: (index) {
                    if (index == 1) context.go('/search');
                    if (index == 2) context.go('/cart');
                  },
                  destinations: const [
                    NavigationRailDestination(
                      icon: Icon(Icons.home_outlined),
                      label: Text('خانه'),
                    ),
                    NavigationRailDestination(
                      icon: Icon(Icons.search),
                      label: Text('جست‌وجو'),
                    ),
                    NavigationRailDestination(
                      icon: Icon(Icons.shopping_bag_outlined),
                      label: Text('سبد'),
                    ),
                  ],
                ),
                const VerticalDivider(width: 1),
                Expanded(child: content),
              ],
            ),
          );
        },
      ),
    );
  }
}

class _Content extends StatelessWidget {
  const _Content({required this.status});

  final HealthStatus status;

  @override
  Widget build(BuildContext context) {
    final statusText = switch (status) {
      HealthStatus.checking => 'در حال بررسی API',
      HealthStatus.connected => 'API متصل است',
      HealthStatus.unavailable => 'API در انتظار اجراست',
    };
    final statusColor = status == HealthStatus.connected
        ? AppColors.success
        : Theme.of(context).colorScheme.secondary;

    return SafeArea(
      child: SingleChildScrollView(
        padding: const EdgeInsets.all(24),
        child: Center(
          child: ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 980),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                Text(
                  'BEAUTY, WITH PROOF',
                  style: TextStyle(color: AppColors.accent),
                ),
                const SizedBox(height: 20),
                Text(
                  'زیبایی را دقیق‌تر انتخاب کن.',
                  style: Theme.of(context).textTheme.displayMedium?.copyWith(
                    fontWeight: FontWeight.w900,
                    height: 1.15,
                  ),
                ),
                const SizedBox(height: 16),
                Text(
                  'کاتالوگ منبع‌دار، فروشندگان تأییدشده و راهنمای هوشمند در وب، اندروید، iOS و ویندوز.',
                  style: Theme.of(
                    context,
                  ).textTheme.titleMedium?.copyWith(height: 1.8),
                ),
                const SizedBox(height: 32),
                const Wrap(
                  spacing: 12,
                  runSpacing: 12,
                  children: [
                    _FeatureCard(
                      title: 'Truth Layer',
                      icon: Icons.fact_check_outlined,
                    ),
                    _FeatureCard(
                      title: 'Shade Lab',
                      icon: Icons.palette_outlined,
                    ),
                    _FeatureCard(
                      title: 'Offer Confidence',
                      icon: Icons.verified_outlined,
                    ),
                  ],
                ),
                const SizedBox(height: 28),
                Align(
                  alignment: Alignment.centerRight,
                  child: Wrap(
                    spacing: 12,
                    runSpacing: 12,
                    children: [
                      FilledButton.icon(
                        onPressed: () => context.go('/search'),
                        icon: const Icon(Icons.travel_explore),
                        label: const Text('جست‌وجو و کشف'),
                      ),
                      OutlinedButton.icon(
                        onPressed: () => context.go('/magazine'),
                        icon: const Icon(Icons.menu_book_outlined),
                        label: const Text('مجله و راهنما'),
                      ),
                      OutlinedButton.icon(
                        onPressed: () => context.go('/account'),
                        icon: const Icon(Icons.person_outline),
                        label: const Text('ورود و حساب من'),
                      ),
                      OutlinedButton.icon(
                        onPressed: () => context.go('/cart'),
                        icon: const Icon(Icons.shopping_bag_outlined),
                        label: const Text('سبد خرید'),
                      ),
                      OutlinedButton.icon(
                        onPressed: () => context.go('/care'),
                        icon: const Icon(Icons.auto_awesome),
                        label: const Text('راهنما و خدمات'),
                      ),
                    ],
                  ),
                ),
                const SizedBox(height: 28),
                Semantics(
                  liveRegion: true,
                  child: Row(
                    children: [
                      Container(
                        width: 10,
                        height: 10,
                        decoration: BoxDecoration(
                          color: statusColor,
                          shape: BoxShape.circle,
                        ),
                      ),
                      const SizedBox(width: 10),
                      Text(statusText),
                    ],
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}

class _FeatureCard extends StatelessWidget {
  const _FeatureCard({required this.title, required this.icon});

  final String title;
  final IconData icon;

  @override
  Widget build(BuildContext context) {
    return SizedBox(
      width: 250,
      child: Card(
        child: Padding(
          padding: const EdgeInsets.all(20),
          child: Row(
            children: [
              Icon(icon, color: AppColors.primary),
              const SizedBox(width: 12),
              Expanded(child: Text(title, textDirection: TextDirection.ltr)),
            ],
          ),
        ),
      ),
    );
  }
}
