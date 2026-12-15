//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'catalog_change_request_request_type_enum.g.dart';

class CatalogChangeRequestRequestTypeEnum extends EnumClass {

  /// * `brand` - brand * `sku` - sku
  @BuiltValueEnumConst(wireName: r'brand')
  static const CatalogChangeRequestRequestTypeEnum brand = _$brand;
  /// * `brand` - brand * `sku` - sku
  @BuiltValueEnumConst(wireName: r'sku')
  static const CatalogChangeRequestRequestTypeEnum sku = _$sku;

  static Serializer<CatalogChangeRequestRequestTypeEnum> get serializer => _$catalogChangeRequestRequestTypeEnumSerializer;

  const CatalogChangeRequestRequestTypeEnum._(String name): super(name);

  static BuiltSet<CatalogChangeRequestRequestTypeEnum> get values => _$values;
  static CatalogChangeRequestRequestTypeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class CatalogChangeRequestRequestTypeEnumMixin = Object with _$CatalogChangeRequestRequestTypeEnumMixin;
