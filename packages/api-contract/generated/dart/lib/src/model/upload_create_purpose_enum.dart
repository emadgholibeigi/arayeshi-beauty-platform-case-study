//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'upload_create_purpose_enum.g.dart';

class UploadCreatePurposeEnum extends EnumClass {

  /// * `avatar` - avatar * `identity_document` - identity_document * `seller_document` - seller_document * `support_attachment` - support_attachment
  @BuiltValueEnumConst(wireName: r'avatar')
  static const UploadCreatePurposeEnum avatar = _$avatar;
  /// * `avatar` - avatar * `identity_document` - identity_document * `seller_document` - seller_document * `support_attachment` - support_attachment
  @BuiltValueEnumConst(wireName: r'identity_document')
  static const UploadCreatePurposeEnum identityDocument = _$identityDocument;
  /// * `avatar` - avatar * `identity_document` - identity_document * `seller_document` - seller_document * `support_attachment` - support_attachment
  @BuiltValueEnumConst(wireName: r'seller_document')
  static const UploadCreatePurposeEnum sellerDocument = _$sellerDocument;
  /// * `avatar` - avatar * `identity_document` - identity_document * `seller_document` - seller_document * `support_attachment` - support_attachment
  @BuiltValueEnumConst(wireName: r'support_attachment')
  static const UploadCreatePurposeEnum supportAttachment = _$supportAttachment;

  static Serializer<UploadCreatePurposeEnum> get serializer => _$uploadCreatePurposeEnumSerializer;

  const UploadCreatePurposeEnum._(String name): super(name);

  static BuiltSet<UploadCreatePurposeEnum> get values => _$values;
  static UploadCreatePurposeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class UploadCreatePurposeEnumMixin = Object with _$UploadCreatePurposeEnumMixin;
