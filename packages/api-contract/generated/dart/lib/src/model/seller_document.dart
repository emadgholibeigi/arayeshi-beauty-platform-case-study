//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/seller_verification_status_enum.dart';
import 'package:arayeshi_api/src/model/document_type_enum.dart';
import 'package:arayeshi_api/src/model/date.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'seller_document.g.dart';

/// SellerDocument
///
/// Properties:
/// * [id]
/// * [uploadStatus]
/// * [createdAt]
/// * [updatedAt]
/// * [documentType]
/// * [issuer]
/// * [issuedAt]
/// * [expiresAt]
/// * [status]
/// * [verifiedAt]
/// * [rejectionReason]
/// * [application]
/// * [seller]
/// * [upload]
/// * [verifiedBy]
@BuiltValue()
abstract class SellerDocument implements Built<SellerDocument, SellerDocumentBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'upload_status')
  String get uploadStatus;

  @BuiltValueField(wireName: r'created_at')
  DateTime get createdAt;

  @BuiltValueField(wireName: r'updated_at')
  DateTime get updatedAt;

  @BuiltValueField(wireName: r'document_type')
  DocumentTypeEnum get documentType;
  // enum documentTypeEnum {  identity,  registration,  tax,  bank,  beneficial_owner,  source_of_goods,  authorization,  warehouse,  };

  @BuiltValueField(wireName: r'issuer')
  String? get issuer;

  @BuiltValueField(wireName: r'issued_at')
  Date? get issuedAt;

  @BuiltValueField(wireName: r'expires_at')
  Date? get expiresAt;

  @BuiltValueField(wireName: r'status')
  SellerVerificationStatusEnum get status;
  // enum statusEnum {  pending,  verified,  rejected,  expired,  };

  @BuiltValueField(wireName: r'verified_at')
  DateTime? get verifiedAt;

  @BuiltValueField(wireName: r'rejection_reason')
  String get rejectionReason;

  @BuiltValueField(wireName: r'application')
  String get application;

  @BuiltValueField(wireName: r'seller')
  String? get seller;

  @BuiltValueField(wireName: r'upload')
  String get upload;

  @BuiltValueField(wireName: r'verified_by')
  String? get verifiedBy;

  SellerDocument._();

  factory SellerDocument([void updates(SellerDocumentBuilder b)]) = _$SellerDocument;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SellerDocumentBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<SellerDocument> get serializer => _$SellerDocumentSerializer();
}

class _$SellerDocumentSerializer implements PrimitiveSerializer<SellerDocument> {
  @override
  final Iterable<Type> types = const [SellerDocument, _$SellerDocument];

  @override
  final String wireName = r'SellerDocument';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    SellerDocument object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'id';
    yield serializers.serialize(
      object.id,
      specifiedType: const FullType(String),
    );
    yield r'upload_status';
    yield serializers.serialize(
      object.uploadStatus,
      specifiedType: const FullType(String),
    );
    yield r'created_at';
    yield serializers.serialize(
      object.createdAt,
      specifiedType: const FullType(DateTime),
    );
    yield r'updated_at';
    yield serializers.serialize(
      object.updatedAt,
      specifiedType: const FullType(DateTime),
    );
    yield r'document_type';
    yield serializers.serialize(
      object.documentType,
      specifiedType: const FullType(DocumentTypeEnum),
    );
    if (object.issuer != null) {
      yield r'issuer';
      yield serializers.serialize(
        object.issuer,
        specifiedType: const FullType(String),
      );
    }
    if (object.issuedAt != null) {
      yield r'issued_at';
      yield serializers.serialize(
        object.issuedAt,
        specifiedType: const FullType.nullable(Date),
      );
    }
    if (object.expiresAt != null) {
      yield r'expires_at';
      yield serializers.serialize(
        object.expiresAt,
        specifiedType: const FullType.nullable(Date),
      );
    }
    yield r'status';
    yield serializers.serialize(
      object.status,
      specifiedType: const FullType(SellerVerificationStatusEnum),
    );
    yield r'verified_at';
    yield object.verifiedAt == null ? null : serializers.serialize(
      object.verifiedAt,
      specifiedType: const FullType.nullable(DateTime),
    );
    yield r'rejection_reason';
    yield serializers.serialize(
      object.rejectionReason,
      specifiedType: const FullType(String),
    );
    yield r'application';
    yield serializers.serialize(
      object.application,
      specifiedType: const FullType(String),
    );
    yield r'seller';
    yield object.seller == null ? null : serializers.serialize(
      object.seller,
      specifiedType: const FullType.nullable(String),
    );
    yield r'upload';
    yield serializers.serialize(
      object.upload,
      specifiedType: const FullType(String),
    );
    yield r'verified_by';
    yield object.verifiedBy == null ? null : serializers.serialize(
      object.verifiedBy,
      specifiedType: const FullType.nullable(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    SellerDocument object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required SellerDocumentBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.id = valueDes;
          break;
        case r'upload_status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.uploadStatus = valueDes;
          break;
        case r'created_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.createdAt = valueDes;
          break;
        case r'updated_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.updatedAt = valueDes;
          break;
        case r'document_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DocumentTypeEnum),
          ) as DocumentTypeEnum;
          result.documentType = valueDes;
          break;
        case r'issuer':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.issuer = valueDes;
          break;
        case r'issued_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(Date),
          ) as Date?;
          if (valueDes == null) continue;
          result.issuedAt = valueDes;
          break;
        case r'expires_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(Date),
          ) as Date?;
          if (valueDes == null) continue;
          result.expiresAt = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(SellerVerificationStatusEnum),
          ) as SellerVerificationStatusEnum;
          result.status = valueDes;
          break;
        case r'verified_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.verifiedAt = valueDes;
          break;
        case r'rejection_reason':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.rejectionReason = valueDes;
          break;
        case r'application':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.application = valueDes;
          break;
        case r'seller':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.seller = valueDes;
          break;
        case r'upload':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.upload = valueDes;
          break;
        case r'verified_by':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.verifiedBy = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  SellerDocument deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SellerDocumentBuilder();
    final serializedList = (serialized as Iterable<Object?>).toList();
    final unhandled = <Object?>[];
    _deserializeProperties(
      serializers,
      serialized,
      specifiedType: specifiedType,
      serializedList: serializedList,
      unhandled: unhandled,
      result: result,
    );
    return result.build();
  }
}
