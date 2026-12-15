//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'appeal_decision_decision_enum.g.dart';

class AppealDecisionDecisionEnum extends EnumClass {

  /// * `upheld` - upheld * `overturned` - overturned
  @BuiltValueEnumConst(wireName: r'upheld')
  static const AppealDecisionDecisionEnum upheld = _$upheld;
  /// * `upheld` - upheld * `overturned` - overturned
  @BuiltValueEnumConst(wireName: r'overturned')
  static const AppealDecisionDecisionEnum overturned = _$overturned;

  static Serializer<AppealDecisionDecisionEnum> get serializer => _$appealDecisionDecisionEnumSerializer;

  const AppealDecisionDecisionEnum._(String name): super(name);

  static BuiltSet<AppealDecisionDecisionEnum> get values => _$values;
  static AppealDecisionDecisionEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class AppealDecisionDecisionEnumMixin = Object with _$AppealDecisionDecisionEnumMixin;
