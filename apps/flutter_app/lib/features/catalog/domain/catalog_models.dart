final class CatalogCategory {
  const CatalogCategory({
    required this.slug,
    required this.name,
    required this.englishName,
    required this.depth,
  });

  factory CatalogCategory.fromJson(Map<String, dynamic> json) =>
      CatalogCategory(
        slug: json['slug']?.toString() ?? '',
        name: json['name_fa']?.toString() ?? '',
        englishName: json['name_en']?.toString() ?? '',
        depth: (json['depth'] as num?)?.toInt() ?? 0,
      );

  final String slug;
  final String name;
  final String englishName;
  final int depth;
}

final class CatalogBrand {
  const CatalogBrand({
    required this.slug,
    required this.name,
    required this.englishName,
  });

  factory CatalogBrand.fromJson(Map<String, dynamic> json) => CatalogBrand(
    slug: json['slug']?.toString() ?? '',
    name: json['name_fa']?.toString() ?? '',
    englishName: json['name']?.toString() ?? '',
  );

  final String slug;
  final String name;
  final String englishName;
}

final class CatalogProduct {
  const CatalogProduct({
    required this.id,
    required this.slug,
    required this.name,
    required this.brand,
    required this.category,
    required this.categorySlug,
    required this.lifecycle,
    required this.coverage,
    required this.revision,
    required this.description,
    required this.usage,
    required this.warnings,
    required this.formulaNotice,
    required this.formulas,
    required this.sources,
    required this.skus,
    required this.recalls,
  });

  factory CatalogProduct.fromJson(Map<String, dynamic> json) {
    final brand = json['brand'] as Map<String, dynamic>? ?? const {};
    final category = json['category'] as Map<String, dynamic>? ?? const {};
    final description =
        json['description'] as Map<String, dynamic>? ?? const {};
    final usage = json['usage'] as Map<String, dynamic>? ?? const {};
    final warnings = json['warnings'] as Map<String, dynamic>? ?? const {};
    return CatalogProduct(
      id: json['id']?.toString() ?? '',
      slug: json['slug']?.toString() ?? '',
      name: json['name']?.toString() ?? '',
      brand: CatalogBrand.fromJson(brand),
      category: category['name']?.toString() ?? '',
      categorySlug: category['slug']?.toString() ?? '',
      lifecycle: json['lifecycle']?.toString() ?? '',
      coverage: json['coverage_level']?.toString() ?? '',
      revision: (json['revision'] as num?)?.toInt() ?? 0,
      description:
          description['fa']?.toString() ?? description['en']?.toString() ?? '',
      usage: usage['fa']?.toString() ?? usage['en']?.toString() ?? '',
      warnings: warnings['fa']?.toString() ?? warnings['en']?.toString() ?? '',
      formulaNotice: json['formula_notice']?.toString() ?? '',
      formulas: (json['formulas'] as List<dynamic>? ?? const [])
          .whereType<Map<String, dynamic>>()
          .toList(),
      sources: (json['sources'] as List<dynamic>? ?? const [])
          .whereType<Map<String, dynamic>>()
          .toList(),
      skus: (json['skus'] as List<dynamic>? ?? const [])
          .whereType<Map<String, dynamic>>()
          .toList(),
      recalls: (json['recalls'] as List<dynamic>? ?? const [])
          .whereType<Map<String, dynamic>>()
          .toList(),
    );
  }

  final String id;
  final String slug;
  final String name;
  final CatalogBrand brand;
  final String category;
  final String categorySlug;
  final String lifecycle;
  final String coverage;
  final int revision;
  final String description;
  final String usage;
  final String warnings;
  final String formulaNotice;
  final List<Map<String, dynamic>> formulas;
  final List<Map<String, dynamic>> sources;
  final List<Map<String, dynamic>> skus;
  final List<Map<String, dynamic>> recalls;
}
