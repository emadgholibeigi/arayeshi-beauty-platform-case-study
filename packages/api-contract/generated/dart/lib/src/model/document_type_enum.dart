//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'document_type_enum.g.dart';

class DocumentTypeEnum extends EnumClass {

  /// * `identity` - Identity * `registration` - Registration * `tax` - Tax * `bank` - Bank * `beneficial_owner` - Beneficial owner * `source_of_goods` - Source of goods * `authorization` - Brand authorization * `warehouse` - Warehouse
  @BuiltValueEnumConst(wireName: r'identity')
  static const DocumentTypeEnum identity = _$identity;
  /// * `identity` - Identity * `registration` - Registration * `tax` - Tax * `bank` - Bank * `beneficial_owner` - Beneficial owner * `source_of_goods` - Source of goods * `authorization` - Brand authorization * `warehouse` - Warehouse
  @BuiltValueEnumConst(wireName: r'registration')
  static const DocumentTypeEnum registration = _$registration;
  /// * `identity` - Identity * `registration` - Registration * `tax` - Tax * `bank` - Bank * `beneficial_owner` - Beneficial owner * `source_of_goods` - Source of goods * `authorization` - Brand authorization * `warehouse` - Warehouse
  @BuiltValueEnumConst(wireName: r'tax')
  static const DocumentTypeEnum tax = _$tax;
  /// * `identity` - Identity * `registration` - Registration * `tax` - Tax * `bank` - Bank * `beneficial_owner` - Beneficial owner * `source_of_goods` - Source of goods * `authorization` - Brand authorization * `warehouse` - Warehouse
  @BuiltValueEnumConst(wireName: r'bank')
  static const DocumentTypeEnum bank = _$bank;
  /// * `identity` - Identity * `registration` - Registration * `tax` - Tax * `bank` - Bank * `beneficial_owner` - Beneficial owner * `source_of_goods` - Source of goods * `authorization` - Brand authorization * `warehouse` - Warehouse
  @BuiltValueEnumConst(wireName: r'beneficial_owner')
  static const DocumentTypeEnum beneficialOwner = _$beneficialOwner;
  /// * `identity` - Identity * `registration` - Registration * `tax` - Tax * `bank` - Bank * `beneficial_owner` - Beneficial owner * `source_of_goods` - Source of goods * `authorization` - Brand authorization * `warehouse` - Warehouse
  @BuiltValueEnumConst(wireName: r'source_of_goods')
  static const DocumentTypeEnum sourceOfGoods = _$sourceOfGoods;
  /// * `identity` - Identity * `registration` - Registration * `tax` - Tax * `bank` - Bank * `beneficial_owner` - Beneficial owner * `source_of_goods` - Source of goods * `authorization` - Brand authorization * `warehouse` - Warehouse
  @BuiltValueEnumConst(wireName: r'authorization')
  static const DocumentTypeEnum authorization = _$authorization;
  /// * `identity` - Identity * `registration` - Registration * `tax` - Tax * `bank` - Bank * `beneficial_owner` - Beneficial owner * `source_of_goods` - Source of goods * `authorization` - Brand authorization * `warehouse` - Warehouse
  @BuiltValueEnumConst(wireName: r'warehouse')
  static const DocumentTypeEnum warehouse = _$warehouse;

  static Serializer<DocumentTypeEnum> get serializer => _$documentTypeEnumSerializer;

  const DocumentTypeEnum._(String name): super(name);

  static BuiltSet<DocumentTypeEnum> get values => _$values;
  static DocumentTypeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class DocumentTypeEnumMixin = Object with _$DocumentTypeEnumMixin;
