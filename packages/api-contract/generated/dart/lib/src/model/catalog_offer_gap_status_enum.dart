//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'catalog_offer_gap_status_enum.g.dart';

class CatalogOfferGapStatusEnum extends EnumClass {

  /// * `open` - Open * `triaged` - Triaged * `resolved` - Resolved * `rejected` - Rejected
  @BuiltValueEnumConst(wireName: r'open')
  static const CatalogOfferGapStatusEnum open = _$open;
  /// * `open` - Open * `triaged` - Triaged * `resolved` - Resolved * `rejected` - Rejected
  @BuiltValueEnumConst(wireName: r'triaged')
  static const CatalogOfferGapStatusEnum triaged = _$triaged;
  /// * `open` - Open * `triaged` - Triaged * `resolved` - Resolved * `rejected` - Rejected
  @BuiltValueEnumConst(wireName: r'resolved')
  static const CatalogOfferGapStatusEnum resolved = _$resolved;
  /// * `open` - Open * `triaged` - Triaged * `resolved` - Resolved * `rejected` - Rejected
  @BuiltValueEnumConst(wireName: r'rejected')
  static const CatalogOfferGapStatusEnum rejected = _$rejected;

  static Serializer<CatalogOfferGapStatusEnum> get serializer => _$catalogOfferGapStatusEnumSerializer;

  const CatalogOfferGapStatusEnum._(String name): super(name);

  static BuiltSet<CatalogOfferGapStatusEnum> get values => _$values;
  static CatalogOfferGapStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class CatalogOfferGapStatusEnumMixin = Object with _$CatalogOfferGapStatusEnumMixin;
