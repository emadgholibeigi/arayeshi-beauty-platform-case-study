//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'currency_enum.g.dart';

class CurrencyEnum extends EnumClass {

  /// * `IRR` - IRR * `USD` - USD * `EUR` - EUR * `AED` - AED
  @BuiltValueEnumConst(wireName: r'IRR')
  static const CurrencyEnum IRR = _$IRR;
  /// * `IRR` - IRR * `USD` - USD * `EUR` - EUR * `AED` - AED
  @BuiltValueEnumConst(wireName: r'USD')
  static const CurrencyEnum USD = _$USD;
  /// * `IRR` - IRR * `USD` - USD * `EUR` - EUR * `AED` - AED
  @BuiltValueEnumConst(wireName: r'EUR')
  static const CurrencyEnum EUR = _$EUR;
  /// * `IRR` - IRR * `USD` - USD * `EUR` - EUR * `AED` - AED
  @BuiltValueEnumConst(wireName: r'AED')
  static const CurrencyEnum AED = _$AED;

  static Serializer<CurrencyEnum> get serializer => _$currencyEnumSerializer;

  const CurrencyEnum._(String name): super(name);

  static BuiltSet<CurrencyEnum> get values => _$values;
  static CurrencyEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class CurrencyEnumMixin = Object with _$CurrencyEnumMixin;
