//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'installment_decision_input_decision_enum.g.dart';

class InstallmentDecisionInputDecisionEnum extends EnumClass {

  /// * `approved` - approved * `rejected` - rejected
  @BuiltValueEnumConst(wireName: r'approved')
  static const InstallmentDecisionInputDecisionEnum approved = _$approved;
  /// * `approved` - approved * `rejected` - rejected
  @BuiltValueEnumConst(wireName: r'rejected')
  static const InstallmentDecisionInputDecisionEnum rejected = _$rejected;

  static Serializer<InstallmentDecisionInputDecisionEnum> get serializer => _$installmentDecisionInputDecisionEnumSerializer;

  const InstallmentDecisionInputDecisionEnum._(String name): super(name);

  static BuiltSet<InstallmentDecisionInputDecisionEnum> get values => _$values;
  static InstallmentDecisionInputDecisionEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class InstallmentDecisionInputDecisionEnumMixin = Object with _$InstallmentDecisionInputDecisionEnumMixin;
