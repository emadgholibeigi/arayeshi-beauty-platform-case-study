//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'entity_type_enum.g.dart';

class EntityTypeEnum extends EnumClass {

  /// * `brand` - Brand * `product` - Product * `sku` - SKU
  @BuiltValueEnumConst(wireName: r'brand')
  static const EntityTypeEnum brand = _$brand;
  /// * `brand` - Brand * `product` - Product * `sku` - SKU
  @BuiltValueEnumConst(wireName: r'product')
  static const EntityTypeEnum product = _$product;
  /// * `brand` - Brand * `product` - Product * `sku` - SKU
  @BuiltValueEnumConst(wireName: r'sku')
  static const EntityTypeEnum sku = _$sku;

  static Serializer<EntityTypeEnum> get serializer => _$entityTypeEnumSerializer;

  const EntityTypeEnum._(String name): super(name);

  static BuiltSet<EntityTypeEnum> get values => _$values;
  static EntityTypeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class EntityTypeEnumMixin = Object with _$EntityTypeEnumMixin;
