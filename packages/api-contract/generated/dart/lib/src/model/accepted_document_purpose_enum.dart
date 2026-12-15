//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'accepted_document_purpose_enum.g.dart';

class AcceptedDocumentPurposeEnum extends EnumClass {

  /// * `terms_of_sale` - terms_of_sale * `privacy` - privacy * `return_policy` - return_policy
  @BuiltValueEnumConst(wireName: r'terms_of_sale')
  static const AcceptedDocumentPurposeEnum termsOfSale = _$termsOfSale;
  /// * `terms_of_sale` - terms_of_sale * `privacy` - privacy * `return_policy` - return_policy
  @BuiltValueEnumConst(wireName: r'privacy')
  static const AcceptedDocumentPurposeEnum privacy = _$privacy;
  /// * `terms_of_sale` - terms_of_sale * `privacy` - privacy * `return_policy` - return_policy
  @BuiltValueEnumConst(wireName: r'return_policy')
  static const AcceptedDocumentPurposeEnum returnPolicy = _$returnPolicy;

  static Serializer<AcceptedDocumentPurposeEnum> get serializer => _$acceptedDocumentPurposeEnumSerializer;

  const AcceptedDocumentPurposeEnum._(String name): super(name);

  static BuiltSet<AcceptedDocumentPurposeEnum> get values => _$values;
  static AcceptedDocumentPurposeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class AcceptedDocumentPurposeEnumMixin = Object with _$AcceptedDocumentPurposeEnumMixin;
