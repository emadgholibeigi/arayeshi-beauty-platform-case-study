//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'sourcing_input_request_type_enum.g.dart';

class SourcingInputRequestTypeEnum extends EnumClass {

  /// * `brand` - brand * `product` - product * `variant` - variant * `restock` - restock
  @BuiltValueEnumConst(wireName: r'brand')
  static const SourcingInputRequestTypeEnum brand = _$brand;
  /// * `brand` - brand * `product` - product * `variant` - variant * `restock` - restock
  @BuiltValueEnumConst(wireName: r'product')
  static const SourcingInputRequestTypeEnum product = _$product;
  /// * `brand` - brand * `product` - product * `variant` - variant * `restock` - restock
  @BuiltValueEnumConst(wireName: r'variant')
  static const SourcingInputRequestTypeEnum variant = _$variant;
  /// * `brand` - brand * `product` - product * `variant` - variant * `restock` - restock
  @BuiltValueEnumConst(wireName: r'restock')
  static const SourcingInputRequestTypeEnum restock = _$restock;

  static Serializer<SourcingInputRequestTypeEnum> get serializer => _$sourcingInputRequestTypeEnumSerializer;

  const SourcingInputRequestTypeEnum._(String name): super(name);

  static BuiltSet<SourcingInputRequestTypeEnum> get values => _$values;
  static SourcingInputRequestTypeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class SourcingInputRequestTypeEnumMixin = Object with _$SourcingInputRequestTypeEnumMixin;
