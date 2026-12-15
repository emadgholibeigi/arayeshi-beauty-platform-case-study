//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'specialty_enum.g.dart';

class SpecialtyEnum extends EnumClass {

  /// * `cosmetic_product` - cosmetic_product * `skin_care` - skin_care * `hair_care` - hair_care * `authenticity` - authenticity
  @BuiltValueEnumConst(wireName: r'cosmetic_product')
  static const SpecialtyEnum cosmeticProduct = _$cosmeticProduct;
  /// * `cosmetic_product` - cosmetic_product * `skin_care` - skin_care * `hair_care` - hair_care * `authenticity` - authenticity
  @BuiltValueEnumConst(wireName: r'skin_care')
  static const SpecialtyEnum skinCare = _$skinCare;
  /// * `cosmetic_product` - cosmetic_product * `skin_care` - skin_care * `hair_care` - hair_care * `authenticity` - authenticity
  @BuiltValueEnumConst(wireName: r'hair_care')
  static const SpecialtyEnum hairCare = _$hairCare;
  /// * `cosmetic_product` - cosmetic_product * `skin_care` - skin_care * `hair_care` - hair_care * `authenticity` - authenticity
  @BuiltValueEnumConst(wireName: r'authenticity')
  static const SpecialtyEnum authenticity = _$authenticity;

  static Serializer<SpecialtyEnum> get serializer => _$specialtyEnumSerializer;

  const SpecialtyEnum._(String name): super(name);

  static BuiltSet<SpecialtyEnum> get values => _$values;
  static SpecialtyEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class SpecialtyEnumMixin = Object with _$SpecialtyEnumMixin;
