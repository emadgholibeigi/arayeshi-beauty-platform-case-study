//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'application_decision_decision_enum.g.dart';

class ApplicationDecisionDecisionEnum extends EnumClass {

  /// * `approve` - approve * `needs_info` - needs_info * `reject` - reject
  @BuiltValueEnumConst(wireName: r'approve')
  static const ApplicationDecisionDecisionEnum approve = _$approve;
  /// * `approve` - approve * `needs_info` - needs_info * `reject` - reject
  @BuiltValueEnumConst(wireName: r'needs_info')
  static const ApplicationDecisionDecisionEnum needsInfo = _$needsInfo;
  /// * `approve` - approve * `needs_info` - needs_info * `reject` - reject
  @BuiltValueEnumConst(wireName: r'reject')
  static const ApplicationDecisionDecisionEnum reject = _$reject;

  static Serializer<ApplicationDecisionDecisionEnum> get serializer => _$applicationDecisionDecisionEnumSerializer;

  const ApplicationDecisionDecisionEnum._(String name): super(name);

  static BuiltSet<ApplicationDecisionDecisionEnum> get values => _$values;
  static ApplicationDecisionDecisionEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class ApplicationDecisionDecisionEnumMixin = Object with _$ApplicationDecisionDecisionEnumMixin;
