//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'frequency_enum.g.dart';

class FrequencyEnum extends EnumClass {

  /// * `immediate` - Immediate * `daily` - Daily * `weekly` - Weekly
  @BuiltValueEnumConst(wireName: r'immediate')
  static const FrequencyEnum immediate = _$immediate;
  /// * `immediate` - Immediate * `daily` - Daily * `weekly` - Weekly
  @BuiltValueEnumConst(wireName: r'daily')
  static const FrequencyEnum daily = _$daily;
  /// * `immediate` - Immediate * `daily` - Daily * `weekly` - Weekly
  @BuiltValueEnumConst(wireName: r'weekly')
  static const FrequencyEnum weekly = _$weekly;

  static Serializer<FrequencyEnum> get serializer => _$frequencyEnumSerializer;

  const FrequencyEnum._(String name): super(name);

  static BuiltSet<FrequencyEnum> get values => _$values;
  static FrequencyEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class FrequencyEnumMixin = Object with _$FrequencyEnumMixin;
