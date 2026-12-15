//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/seller_verification_status_enum.dart';
import 'package:arayeshi_api/src/model/authenticity_evidence_source_url.dart';
import 'package:arayeshi_api/src/model/evidence_type_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'authenticity_evidence.g.dart';

/// AuthenticityEvidence
///
/// Properties:
/// * [id]
/// * [createdAt]
/// * [updatedAt]
/// * [evidenceType]
/// * [sourceUrl]
/// * [validFrom]
/// * [validTo]
/// * [status]
/// * [reviewedAt]
/// * [reviewNote]
/// * [seller]
/// * [upload]
/// * [reviewedBy]
@BuiltValue()
abstract class AuthenticityEvidence implements Built<AuthenticityEvidence, AuthenticityEvidenceBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'created_at')
  DateTime get createdAt;

  @BuiltValueField(wireName: r'updated_at')
  DateTime get updatedAt;

  @BuiltValueField(wireName: r'evidence_type')
  EvidenceTypeEnum get evidenceType;
  // enum evidenceTypeEnum {  authorization,  source_invoice,  distributor_contract,  sample_inspection,  };

  @BuiltValueField(wireName: r'source_url')
  AuthenticityEvidenceSourceUrl? get sourceUrl;

  @BuiltValueField(wireName: r'valid_from')
  DateTime get validFrom;

  @BuiltValueField(wireName: r'valid_to')
  DateTime? get validTo;

  @BuiltValueField(wireName: r'status')
  SellerVerificationStatusEnum get status;
  // enum statusEnum {  pending,  verified,  rejected,  expired,  };

  @BuiltValueField(wireName: r'reviewed_at')
  DateTime? get reviewedAt;

  @BuiltValueField(wireName: r'review_note')
  String get reviewNote;

  @BuiltValueField(wireName: r'seller')
  String get seller;

  @BuiltValueField(wireName: r'upload')
  String? get upload;

  @BuiltValueField(wireName: r'reviewed_by')
  String? get reviewedBy;

  AuthenticityEvidence._();

  factory AuthenticityEvidence([void updates(AuthenticityEvidenceBuilder b)]) = _$AuthenticityEvidence;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(AuthenticityEvidenceBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<AuthenticityEvidence> get serializer => _$AuthenticityEvidenceSerializer();
}

class _$AuthenticityEvidenceSerializer implements PrimitiveSerializer<AuthenticityEvidence> {
  @override
  final Iterable<Type> types = const [AuthenticityEvidence, _$AuthenticityEvidence];

  @override
  final String wireName = r'AuthenticityEvidence';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    AuthenticityEvidence object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'id';
    yield serializers.serialize(
      object.id,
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
    yield r'evidence_type';
    yield serializers.serialize(
      object.evidenceType,
      specifiedType: const FullType(EvidenceTypeEnum),
    );
    if (object.sourceUrl != null) {
      yield r'source_url';
      yield serializers.serialize(
        object.sourceUrl,
        specifiedType: const FullType(AuthenticityEvidenceSourceUrl),
      );
    }
    yield r'valid_from';
    yield serializers.serialize(
      object.validFrom,
      specifiedType: const FullType(DateTime),
    );
    if (object.validTo != null) {
      yield r'valid_to';
      yield serializers.serialize(
        object.validTo,
        specifiedType: const FullType.nullable(DateTime),
      );
    }
    yield r'status';
    yield serializers.serialize(
      object.status,
      specifiedType: const FullType(SellerVerificationStatusEnum),
    );
    yield r'reviewed_at';
    yield object.reviewedAt == null ? null : serializers.serialize(
      object.reviewedAt,
      specifiedType: const FullType.nullable(DateTime),
    );
    yield r'review_note';
    yield serializers.serialize(
      object.reviewNote,
      specifiedType: const FullType(String),
    );
    yield r'seller';
    yield serializers.serialize(
      object.seller,
      specifiedType: const FullType(String),
    );
    if (object.upload != null) {
      yield r'upload';
      yield serializers.serialize(
        object.upload,
        specifiedType: const FullType.nullable(String),
      );
    }
    yield r'reviewed_by';
    yield object.reviewedBy == null ? null : serializers.serialize(
      object.reviewedBy,
      specifiedType: const FullType.nullable(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    AuthenticityEvidence object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required AuthenticityEvidenceBuilder result,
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
        case r'evidence_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(EvidenceTypeEnum),
          ) as EvidenceTypeEnum;
          result.evidenceType = valueDes;
          break;
        case r'source_url':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(AuthenticityEvidenceSourceUrl),
          ) as AuthenticityEvidenceSourceUrl?;
          if (valueDes == null) continue;
          result.sourceUrl.replace(valueDes);
          break;
        case r'valid_from':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.validFrom = valueDes;
          break;
        case r'valid_to':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.validTo = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(SellerVerificationStatusEnum),
          ) as SellerVerificationStatusEnum;
          result.status = valueDes;
          break;
        case r'reviewed_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.reviewedAt = valueDes;
          break;
        case r'review_note':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.reviewNote = valueDes;
          break;
        case r'seller':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.seller = valueDes;
          break;
        case r'upload':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.upload = valueDes;
          break;
        case r'reviewed_by':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.reviewedBy = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  AuthenticityEvidence deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = AuthenticityEvidenceBuilder();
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
