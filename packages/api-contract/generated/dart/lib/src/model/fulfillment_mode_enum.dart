//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'fulfillment_mode_enum.g.dart';

class FulfillmentModeEnum extends EnumClass {

  /// * `regular` - regular * `preorder` - preorder
  @BuiltValueEnumConst(wireName: r'regular')
  static const FulfillmentModeEnum regular = _$regular;
  /// * `regular` - regular * `preorder` - preorder
  @BuiltValueEnumConst(wireName: r'preorder')
  static const FulfillmentModeEnum preorder = _$preorder;

  static Serializer<FulfillmentModeEnum> get serializer => _$fulfillmentModeEnumSerializer;

  const FulfillmentModeEnum._(String name): super(name);

  static BuiltSet<FulfillmentModeEnum> get values => _$values;
  static FulfillmentModeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class FulfillmentModeEnumMixin = Object with _$FulfillmentModeEnumMixin;
