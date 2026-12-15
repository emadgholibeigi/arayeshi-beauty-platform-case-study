//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'legal_type_enum.g.dart';

class LegalTypeEnum extends EnumClass {

  /// * `individual` - Individual * `company` - Company
  @BuiltValueEnumConst(wireName: r'individual')
  static const LegalTypeEnum individual = _$individual;
  /// * `individual` - Individual * `company` - Company
  @BuiltValueEnumConst(wireName: r'company')
  static const LegalTypeEnum company = _$company;

  static Serializer<LegalTypeEnum> get serializer => _$legalTypeEnumSerializer;

  const LegalTypeEnum._(String name): super(name);

  static BuiltSet<LegalTypeEnum> get values => _$values;
  static LegalTypeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class LegalTypeEnumMixin = Object with _$LegalTypeEnumMixin;
