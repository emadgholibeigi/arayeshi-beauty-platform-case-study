//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'provider_enum.g.dart';

class ProviderEnum extends EnumClass {

  /// * `sandbox` - sandbox * `zarinpal` - zarinpal * `cash_on_delivery` - cash_on_delivery * `installment` - installment
  @BuiltValueEnumConst(wireName: r'sandbox')
  static const ProviderEnum sandbox = _$sandbox;
  /// * `sandbox` - sandbox * `zarinpal` - zarinpal * `cash_on_delivery` - cash_on_delivery * `installment` - installment
  @BuiltValueEnumConst(wireName: r'zarinpal')
  static const ProviderEnum zarinpal = _$zarinpal;
  /// * `sandbox` - sandbox * `zarinpal` - zarinpal * `cash_on_delivery` - cash_on_delivery * `installment` - installment
  @BuiltValueEnumConst(wireName: r'cash_on_delivery')
  static const ProviderEnum cashOnDelivery = _$cashOnDelivery;
  /// * `sandbox` - sandbox * `zarinpal` - zarinpal * `cash_on_delivery` - cash_on_delivery * `installment` - installment
  @BuiltValueEnumConst(wireName: r'installment')
  static const ProviderEnum installment = _$installment;

  static Serializer<ProviderEnum> get serializer => _$providerEnumSerializer;

  const ProviderEnum._(String name): super(name);

  static BuiltSet<ProviderEnum> get values => _$values;
  static ProviderEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class ProviderEnumMixin = Object with _$ProviderEnumMixin;
