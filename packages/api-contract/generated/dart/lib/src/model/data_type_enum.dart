//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'data_type_enum.g.dart';

class DataTypeEnum extends EnumClass {

  /// * `text` - Text * `number` - Number * `boolean` - Boolean * `enum` - Enum * `multi_enum` - Multi enum * `color` - Color * `quantity` - Quantity
  @BuiltValueEnumConst(wireName: r'text')
  static const DataTypeEnum text = _$text;
  /// * `text` - Text * `number` - Number * `boolean` - Boolean * `enum` - Enum * `multi_enum` - Multi enum * `color` - Color * `quantity` - Quantity
  @BuiltValueEnumConst(wireName: r'number')
  static const DataTypeEnum number = _$number;
  /// * `text` - Text * `number` - Number * `boolean` - Boolean * `enum` - Enum * `multi_enum` - Multi enum * `color` - Color * `quantity` - Quantity
  @BuiltValueEnumConst(wireName: r'boolean')
  static const DataTypeEnum boolean = _$boolean;
  /// * `text` - Text * `number` - Number * `boolean` - Boolean * `enum` - Enum * `multi_enum` - Multi enum * `color` - Color * `quantity` - Quantity
  @BuiltValueEnumConst(wireName: r'enum')
  static const DataTypeEnum enum_ = _$enum_;
  /// * `text` - Text * `number` - Number * `boolean` - Boolean * `enum` - Enum * `multi_enum` - Multi enum * `color` - Color * `quantity` - Quantity
  @BuiltValueEnumConst(wireName: r'multi_enum')
  static const DataTypeEnum multiEnum = _$multiEnum;
  /// * `text` - Text * `number` - Number * `boolean` - Boolean * `enum` - Enum * `multi_enum` - Multi enum * `color` - Color * `quantity` - Quantity
  @BuiltValueEnumConst(wireName: r'color')
  static const DataTypeEnum color = _$color;
  /// * `text` - Text * `number` - Number * `boolean` - Boolean * `enum` - Enum * `multi_enum` - Multi enum * `color` - Color * `quantity` - Quantity
  @BuiltValueEnumConst(wireName: r'quantity')
  static const DataTypeEnum quantity = _$quantity;

  static Serializer<DataTypeEnum> get serializer => _$dataTypeEnumSerializer;

  const DataTypeEnum._(String name): super(name);

  static BuiltSet<DataTypeEnum> get values => _$values;
  static DataTypeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class DataTypeEnumMixin = Object with _$DataTypeEnumMixin;
