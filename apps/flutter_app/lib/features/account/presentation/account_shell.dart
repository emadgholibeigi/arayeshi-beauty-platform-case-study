import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

class AccountShell extends StatelessWidget {
  const AccountShell({required this.child, super.key});
  final Widget child;
  @override
  Widget build(BuildContext context) => LayoutBuilder(
    builder: (context, constraints) {
      const destinations = [
        NavigationDestination(
          icon: Icon(Icons.dashboard_outlined),
          label: 'حساب',
        ),
        NavigationDestination(
          icon: Icon(Icons.bookmarks_outlined),
          label: 'کشف‌ها',
        ),
        NavigationDestination(
          icon: Icon(Icons.person_outline),
          label: 'پروفایل',
        ),
        NavigationDestination(
          icon: Icon(Icons.location_on_outlined),
          label: 'نشانی',
        ),
        NavigationDestination(
          icon: Icon(Icons.security_outlined),
          label: 'امنیت',
        ),
        NavigationDestination(
          icon: Icon(Icons.privacy_tip_outlined),
          label: 'حریم خصوصی',
        ),
        NavigationDestination(
          icon: Icon(Icons.storefront_outlined),
          label: 'فروشندگی',
        ),
      ];
      final path = GoRouterState.of(context).uri.path;
      final index = path.contains('/profile')
          ? 2
          : path.contains('/addresses')
          ? 3
          : path.contains('/security')
          ? 4
          : path.contains('/privacy')
          ? 5
          : path.contains('/seller')
          ? 6
          : path.contains('/discovery')
          ? 1
          : 0;
      void navigate(int value) => context.go(
        [
          '/account',
          '/account/discovery',
          '/account/profile',
          '/account/addresses',
          '/account/security',
          '/account/privacy',
          '/account/seller',
        ][value],
      );
      if (constraints.maxWidth < 800) {
        return Scaffold(
          appBar: AppBar(title: const Text('حساب آرایشی')),
          body: child,
          bottomNavigationBar: NavigationBar(
            selectedIndex: index,
            onDestinationSelected: navigate,
            destinations: destinations,
          ),
        );
      }
      return Scaffold(
        body: Row(
          children: [
            NavigationRail(
              extended: true,
              selectedIndex: index,
              onDestinationSelected: navigate,
              destinations: destinations
                  .map(
                    (item) => NavigationRailDestination(
                      icon: item.icon,
                      label: Text(item.label),
                    ),
                  )
                  .toList(),
            ),
            const VerticalDivider(width: 1),
            Expanded(child: child),
          ],
        ),
      );
    },
  );
}
