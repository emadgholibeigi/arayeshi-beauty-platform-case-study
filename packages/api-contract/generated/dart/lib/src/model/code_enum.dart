//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'code_enum.g.dart';

class CodeEnum extends EnumClass {

  /// * `sandbox` - sandbox * `zarinpal` - zarinpal * `cash_on_delivery` - cash_on_delivery
  @BuiltValueEnumConst(wireName: r'sandbox')
  static const CodeEnum sandbox = _$sandbox;
  /// * `sandbox` - sandbox * `zarinpal` - zarinpal * `cash_on_delivery` - cash_on_delivery
  @BuiltValueEnumConst(wireName: r'zarinpal')
  static const CodeEnum zarinpal = _$zarinpal;
  /// * `sandbox` - sandbox * `zarinpal` - zarinpal * `cash_on_delivery` - cash_on_delivery
  @BuiltValueEnumConst(wireName: r'cash_on_delivery')
  static const CodeEnum cashOnDelivery = _$cashOnDelivery;

  static Serializer<CodeEnum> get serializer => _$codeEnumSerializer;

  const CodeEnum._(String name): super(name);

  static BuiltSet<CodeEnum> get values => _$values;
  static CodeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class CodeEnumMixin = Object with _$CodeEnumMixin;
