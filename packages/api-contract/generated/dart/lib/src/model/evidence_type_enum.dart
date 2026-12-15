//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'evidence_type_enum.g.dart';

class EvidenceTypeEnum extends EnumClass {

  /// * `authorization` - Authorization * `source_invoice` - Source invoice * `distributor_contract` - Distributor contract * `sample_inspection` - Sample inspection
  @BuiltValueEnumConst(wireName: r'authorization')
  static const EvidenceTypeEnum authorization = _$authorization;
  /// * `authorization` - Authorization * `source_invoice` - Source invoice * `distributor_contract` - Distributor contract * `sample_inspection` - Sample inspection
  @BuiltValueEnumConst(wireName: r'source_invoice')
  static const EvidenceTypeEnum sourceInvoice = _$sourceInvoice;
  /// * `authorization` - Authorization * `source_invoice` - Source invoice * `distributor_contract` - Distributor contract * `sample_inspection` - Sample inspection
  @BuiltValueEnumConst(wireName: r'distributor_contract')
  static const EvidenceTypeEnum distributorContract = _$distributorContract;
  /// * `authorization` - Authorization * `source_invoice` - Source invoice * `distributor_contract` - Distributor contract * `sample_inspection` - Sample inspection
  @BuiltValueEnumConst(wireName: r'sample_inspection')
  static const EvidenceTypeEnum sampleInspection = _$sampleInspection;

  static Serializer<EvidenceTypeEnum> get serializer => _$evidenceTypeEnumSerializer;

  const EvidenceTypeEnum._(String name): super(name);

  static BuiltSet<EvidenceTypeEnum> get values => _$values;
  static EvidenceTypeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class EvidenceTypeEnumMixin = Object with _$EvidenceTypeEnumMixin;
