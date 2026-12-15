//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/legal_type_enum.dart';
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/seller_application_status_enum.dart';
import 'package:arayeshi_api/src/model/seller_document.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'seller_application.g.dart';

/// SellerApplication
///
/// Properties:
/// * [id]
/// * [documents]
/// * [createdAt]
/// * [updatedAt]
/// * [legalType]
/// * [displayName]
/// * [registrationCountry]
/// * [requestedScopes]
/// * [status]
/// * [riskFlags]
/// * [checklist]
/// * [contractVersion]
/// * [contractHash]
/// * [contractAcceptedAt]
/// * [submittedAt]
/// * [reviewedAt]
/// * [decisionReason]
/// * [correctiveAction]
/// * [revalidationDueAt]
/// * [lockVersion]
/// * [applicant]
/// * [reviewedBy]
@BuiltValue()
abstract class SellerApplication implements Built<SellerApplication, SellerApplicationBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'documents')
  BuiltList<SellerDocument> get documents;

  @BuiltValueField(wireName: r'created_at')
  DateTime get createdAt;

  @BuiltValueField(wireName: r'updated_at')
  DateTime get updatedAt;

  @BuiltValueField(wireName: r'legal_type')
  LegalTypeEnum get legalType;
  // enum legalTypeEnum {  individual,  company,  };

  @BuiltValueField(wireName: r'display_name')
  String get displayName;

  @BuiltValueField(wireName: r'registration_country')
  String get registrationCountry;

  @BuiltValueField(wireName: r'requested_scopes')
  JsonObject? get requestedScopes;

  @BuiltValueField(wireName: r'status')
  SellerApplicationStatusEnum get status;
  // enum statusEnum {  draft,  submitted,  needs_info,  under_review,  approved,  rejected,  suspended,  terminated,  revalidation_due,  };

  @BuiltValueField(wireName: r'risk_flags')
  JsonObject? get riskFlags;

  @BuiltValueField(wireName: r'checklist')
  JsonObject? get checklist;

  @BuiltValueField(wireName: r'contract_version')
  String get contractVersion;

  @BuiltValueField(wireName: r'contract_hash')
  String get contractHash;

  @BuiltValueField(wireName: r'contract_accepted_at')
  DateTime? get contractAcceptedAt;

  @BuiltValueField(wireName: r'submitted_at')
  DateTime? get submittedAt;

  @BuiltValueField(wireName: r'reviewed_at')
  DateTime? get reviewedAt;

  @BuiltValueField(wireName: r'decision_reason')
  String get decisionReason;

  @BuiltValueField(wireName: r'corrective_action')
  String get correctiveAction;

  @BuiltValueField(wireName: r'revalidation_due_at')
  DateTime? get revalidationDueAt;

  @BuiltValueField(wireName: r'lock_version')
  int get lockVersion;

  @BuiltValueField(wireName: r'applicant')
  String get applicant;

  @BuiltValueField(wireName: r'reviewed_by')
  String? get reviewedBy;

  SellerApplication._();

  factory SellerApplication([void updates(SellerApplicationBuilder b)]) = _$SellerApplication;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SellerApplicationBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<SellerApplication> get serializer => _$SellerApplicationSerializer();
}

class _$SellerApplicationSerializer implements PrimitiveSerializer<SellerApplication> {
  @override
  final Iterable<Type> types = const [SellerApplication, _$SellerApplication];

  @override
  final String wireName = r'SellerApplication';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    SellerApplication object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'id';
    yield serializers.serialize(
      object.id,
      specifiedType: const FullType(String),
    );
    yield r'documents';
    yield serializers.serialize(
      object.documents,
      specifiedType: const FullType(BuiltList, [FullType(SellerDocument)]),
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
    yield r'legal_type';
    yield serializers.serialize(
      object.legalType,
      specifiedType: const FullType(LegalTypeEnum),
    );
    yield r'display_name';
    yield serializers.serialize(
      object.displayName,
      specifiedType: const FullType(String),
    );
    yield r'registration_country';
    yield serializers.serialize(
      object.registrationCountry,
      specifiedType: const FullType(String),
    );
    if (object.requestedScopes != null) {
      yield r'requested_scopes';
      yield serializers.serialize(
        object.requestedScopes,
        specifiedType: const FullType.nullable(JsonObject),
      );
    }
    yield r'status';
    yield serializers.serialize(
      object.status,
      specifiedType: const FullType(SellerApplicationStatusEnum),
    );
    yield r'risk_flags';
    yield object.riskFlags == null ? null : serializers.serialize(
      object.riskFlags,
      specifiedType: const FullType.nullable(JsonObject),
    );
    yield r'checklist';
    yield object.checklist == null ? null : serializers.serialize(
      object.checklist,
      specifiedType: const FullType.nullable(JsonObject),
    );
    yield r'contract_version';
    yield serializers.serialize(
      object.contractVersion,
      specifiedType: const FullType(String),
    );
    yield r'contract_hash';
    yield serializers.serialize(
      object.contractHash,
      specifiedType: const FullType(String),
    );
    yield r'contract_accepted_at';
    yield object.contractAcceptedAt == null ? null : serializers.serialize(
      object.contractAcceptedAt,
      specifiedType: const FullType.nullable(DateTime),
    );
    yield r'submitted_at';
    yield object.submittedAt == null ? null : serializers.serialize(
      object.submittedAt,
      specifiedType: const FullType.nullable(DateTime),
    );
    yield r'reviewed_at';
    yield object.reviewedAt == null ? null : serializers.serialize(
      object.reviewedAt,
      specifiedType: const FullType.nullable(DateTime),
    );
    yield r'decision_reason';
    yield serializers.serialize(
      object.decisionReason,
      specifiedType: const FullType(String),
    );
    yield r'corrective_action';
    yield serializers.serialize(
      object.correctiveAction,
      specifiedType: const FullType(String),
    );
    yield r'revalidation_due_at';
    yield object.revalidationDueAt == null ? null : serializers.serialize(
      object.revalidationDueAt,
      specifiedType: const FullType.nullable(DateTime),
    );
    yield r'lock_version';
    yield serializers.serialize(
      object.lockVersion,
      specifiedType: const FullType(int),
    );
    yield r'applicant';
    yield serializers.serialize(
      object.applicant,
      specifiedType: const FullType(String),
    );
    yield r'reviewed_by';
    yield object.reviewedBy == null ? null : serializers.serialize(
      object.reviewedBy,
      specifiedType: const FullType.nullable(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    SellerApplication object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required SellerApplicationBuilder result,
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
        case r'documents':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(SellerDocument)]),
          ) as BuiltList<SellerDocument>;
          result.documents.replace(valueDes);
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
        case r'legal_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(LegalTypeEnum),
          ) as LegalTypeEnum;
          result.legalType = valueDes;
          break;
        case r'display_name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.displayName = valueDes;
          break;
        case r'registration_country':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.registrationCountry = valueDes;
          break;
        case r'requested_scopes':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(JsonObject),
          ) as JsonObject?;
          if (valueDes == null) continue;
          result.requestedScopes = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(SellerApplicationStatusEnum),
          ) as SellerApplicationStatusEnum;
          result.status = valueDes;
          break;
        case r'risk_flags':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(JsonObject),
          ) as JsonObject?;
          if (valueDes == null) continue;
          result.riskFlags = valueDes;
          break;
        case r'checklist':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(JsonObject),
          ) as JsonObject?;
          if (valueDes == null) continue;
          result.checklist = valueDes;
          break;
        case r'contract_version':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.contractVersion = valueDes;
          break;
        case r'contract_hash':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.contractHash = valueDes;
          break;
        case r'contract_accepted_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.contractAcceptedAt = valueDes;
          break;
        case r'submitted_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.submittedAt = valueDes;
          break;
        case r'reviewed_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.reviewedAt = valueDes;
          break;
        case r'decision_reason':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.decisionReason = valueDes;
          break;
        case r'corrective_action':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.correctiveAction = valueDes;
          break;
        case r'revalidation_due_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.revalidationDueAt = valueDes;
          break;
        case r'lock_version':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.lockVersion = valueDes;
          break;
        case r'applicant':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.applicant = valueDes;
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
  SellerApplication deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SellerApplicationBuilder();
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
