//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'proposal_type_enum.g.dart';

class ProposalTypeEnum extends EnumClass {

  /// * `correction` - correction * `new_brand` - new_brand * `new_product` - new_product * `new_sku` - new_sku
  @BuiltValueEnumConst(wireName: r'correction')
  static const ProposalTypeEnum correction = _$correction;
  /// * `correction` - correction * `new_brand` - new_brand * `new_product` - new_product * `new_sku` - new_sku
  @BuiltValueEnumConst(wireName: r'new_brand')
  static const ProposalTypeEnum newBrand = _$newBrand;
  /// * `correction` - correction * `new_brand` - new_brand * `new_product` - new_product * `new_sku` - new_sku
  @BuiltValueEnumConst(wireName: r'new_product')
  static const ProposalTypeEnum newProduct = _$newProduct;
  /// * `correction` - correction * `new_brand` - new_brand * `new_product` - new_product * `new_sku` - new_sku
  @BuiltValueEnumConst(wireName: r'new_sku')
  static const ProposalTypeEnum newSku = _$newSku;

  static Serializer<ProposalTypeEnum> get serializer => _$proposalTypeEnumSerializer;

  const ProposalTypeEnum._(String name): super(name);

  static BuiltSet<ProposalTypeEnum> get values => _$values;
  static ProposalTypeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class ProposalTypeEnumMixin = Object with _$ProposalTypeEnumMixin;
