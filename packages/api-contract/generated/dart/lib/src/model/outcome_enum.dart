//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'outcome_enum.g.dart';

class OutcomeEnum extends EnumClass {

  /// * `captured` - captured * `failed` - failed * `pending` - pending * `unknown` - unknown
  @BuiltValueEnumConst(wireName: r'captured')
  static const OutcomeEnum captured = _$captured;
  /// * `captured` - captured * `failed` - failed * `pending` - pending * `unknown` - unknown
  @BuiltValueEnumConst(wireName: r'failed')
  static const OutcomeEnum failed = _$failed;
  /// * `captured` - captured * `failed` - failed * `pending` - pending * `unknown` - unknown
  @BuiltValueEnumConst(wireName: r'pending')
  static const OutcomeEnum pending = _$pending;
  /// * `captured` - captured * `failed` - failed * `pending` - pending * `unknown` - unknown
  @BuiltValueEnumConst(wireName: r'unknown')
  static const OutcomeEnum unknown = _$unknown;

  static Serializer<OutcomeEnum> get serializer => _$outcomeEnumSerializer;

  const OutcomeEnum._(String name): super(name);

  static BuiltSet<OutcomeEnum> get values => _$values;
  static OutcomeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class OutcomeEnumMixin = Object with _$OutcomeEnumMixin;
