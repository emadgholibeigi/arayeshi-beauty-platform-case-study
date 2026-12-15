//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'target_type_enum.g.dart';

class TargetTypeEnum extends EnumClass {

  /// * `brand` - Brand * `category` - Category * `product` - Product * `collection` - Collection
  @BuiltValueEnumConst(wireName: r'brand')
  static const TargetTypeEnum brand = _$brand;
  /// * `brand` - Brand * `category` - Category * `product` - Product * `collection` - Collection
  @BuiltValueEnumConst(wireName: r'category')
  static const TargetTypeEnum category = _$category;
  /// * `brand` - Brand * `category` - Category * `product` - Product * `collection` - Collection
  @BuiltValueEnumConst(wireName: r'product')
  static const TargetTypeEnum product = _$product;
  /// * `brand` - Brand * `category` - Category * `product` - Product * `collection` - Collection
  @BuiltValueEnumConst(wireName: r'collection')
  static const TargetTypeEnum collection = _$collection;

  static Serializer<TargetTypeEnum> get serializer => _$targetTypeEnumSerializer;

  const TargetTypeEnum._(String name): super(name);

  static BuiltSet<TargetTypeEnum> get values => _$values;
  static TargetTypeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class TargetTypeEnumMixin = Object with _$TargetTypeEnumMixin;
