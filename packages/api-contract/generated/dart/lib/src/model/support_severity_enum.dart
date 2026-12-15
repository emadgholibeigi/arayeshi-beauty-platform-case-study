//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'support_severity_enum.g.dart';

class SupportSeverityEnum extends EnumClass {

  /// * `low` - low * `normal` - normal * `high` - high * `urgent` - urgent
  @BuiltValueEnumConst(wireName: r'low')
  static const SupportSeverityEnum low = _$low;
  /// * `low` - low * `normal` - normal * `high` - high * `urgent` - urgent
  @BuiltValueEnumConst(wireName: r'normal')
  static const SupportSeverityEnum normal = _$normal;
  /// * `low` - low * `normal` - normal * `high` - high * `urgent` - urgent
  @BuiltValueEnumConst(wireName: r'high')
  static const SupportSeverityEnum high = _$high;
  /// * `low` - low * `normal` - normal * `high` - high * `urgent` - urgent
  @BuiltValueEnumConst(wireName: r'urgent')
  static const SupportSeverityEnum urgent = _$urgent;

  static Serializer<SupportSeverityEnum> get serializer => _$supportSeverityEnumSerializer;

  const SupportSeverityEnum._(String name): super(name);

  static BuiltSet<SupportSeverityEnum> get values => _$values;
  static SupportSeverityEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class SupportSeverityEnumMixin = Object with _$SupportSeverityEnumMixin;
