//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/source_kind_enum.dart';
import 'package:arayeshi_api/src/model/ai_provider_input_base_url.dart';
import 'package:arayeshi_api/src/model/source_status_enum.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'model_source.g.dart';

/// ModelSource
///
/// Properties:
/// * [id]
/// * [code]
/// * [name]
/// * [kind]
/// * [publisher]
/// * [baseUrl]
/// * [termsUrl]
/// * [licenseCode]
/// * [licenseUrl]
/// * [usageScope]
/// * [markets]
/// * [locales]
/// * [redistributionAllowed]
/// * [attributionRequired]
/// * [automatedAccessAllowed]
/// * [status]
/// * [legalNotes]
/// * [reviewedAt]
/// * [nextReviewAt]
@BuiltValue()
abstract class ModelSource implements Built<ModelSource, ModelSourceBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'code')
  String get code;

  @BuiltValueField(wireName: r'name')
  String get name;

  @BuiltValueField(wireName: r'kind')
  SourceKindEnum get kind;
  // enum kindEnum {  official_brand,  regulator,  official_distributor,  packaging,  licensed_provider,  open_data,  expert,  demo,  };

  @BuiltValueField(wireName: r'publisher')
  String get publisher;

  @BuiltValueField(wireName: r'base_url')
  String get baseUrl;

  @BuiltValueField(wireName: r'terms_url')
  AIProviderInputBaseUrl? get termsUrl;

  @BuiltValueField(wireName: r'license_code')
  String get licenseCode;

  @BuiltValueField(wireName: r'license_url')
  AIProviderInputBaseUrl? get licenseUrl;

  @BuiltValueField(wireName: r'usage_scope')
  JsonObject? get usageScope;

  @BuiltValueField(wireName: r'markets')
  JsonObject? get markets;

  @BuiltValueField(wireName: r'locales')
  JsonObject? get locales;

  @BuiltValueField(wireName: r'redistribution_allowed')
  bool? get redistributionAllowed;

  @BuiltValueField(wireName: r'attribution_required')
  bool? get attributionRequired;

  @BuiltValueField(wireName: r'automated_access_allowed')
  bool? get automatedAccessAllowed;

  @BuiltValueField(wireName: r'status')
  SourceStatusEnum? get status;
  // enum statusEnum {  active,  review,  paused,  revoked,  };

  @BuiltValueField(wireName: r'legal_notes')
  String? get legalNotes;

  @BuiltValueField(wireName: r'reviewed_at')
  DateTime? get reviewedAt;

  @BuiltValueField(wireName: r'next_review_at')
  DateTime? get nextReviewAt;

  ModelSource._();

  factory ModelSource([void updates(ModelSourceBuilder b)]) = _$ModelSource;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ModelSourceBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ModelSource> get serializer => _$ModelSourceSerializer();
}

class _$ModelSourceSerializer implements PrimitiveSerializer<ModelSource> {
  @override
  final Iterable<Type> types = const [ModelSource, _$ModelSource];

  @override
  final String wireName = r'ModelSource';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ModelSource object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'id';
    yield serializers.serialize(
      object.id,
      specifiedType: const FullType(String),
    );
    yield r'code';
    yield serializers.serialize(
      object.code,
      specifiedType: const FullType(String),
    );
    yield r'name';
    yield serializers.serialize(
      object.name,
      specifiedType: const FullType(String),
    );
    yield r'kind';
    yield serializers.serialize(
      object.kind,
      specifiedType: const FullType(SourceKindEnum),
    );
    yield r'publisher';
    yield serializers.serialize(
      object.publisher,
      specifiedType: const FullType(String),
    );
    yield r'base_url';
    yield serializers.serialize(
      object.baseUrl,
      specifiedType: const FullType(String),
    );
    if (object.termsUrl != null) {
      yield r'terms_url';
      yield serializers.serialize(
        object.termsUrl,
        specifiedType: const FullType(AIProviderInputBaseUrl),
      );
    }
    yield r'license_code';
    yield serializers.serialize(
      object.licenseCode,
      specifiedType: const FullType(String),
    );
    if (object.licenseUrl != null) {
      yield r'license_url';
      yield serializers.serialize(
        object.licenseUrl,
        specifiedType: const FullType(AIProviderInputBaseUrl),
      );
    }
    if (object.usageScope != null) {
      yield r'usage_scope';
      yield serializers.serialize(
        object.usageScope,
        specifiedType: const FullType.nullable(JsonObject),
      );
    }
    if (object.markets != null) {
      yield r'markets';
      yield serializers.serialize(
        object.markets,
        specifiedType: const FullType.nullable(JsonObject),
      );
    }
    if (object.locales != null) {
      yield r'locales';
      yield serializers.serialize(
        object.locales,
        specifiedType: const FullType.nullable(JsonObject),
      );
    }
    if (object.redistributionAllowed != null) {
      yield r'redistribution_allowed';
      yield serializers.serialize(
        object.redistributionAllowed,
        specifiedType: const FullType(bool),
      );
    }
    if (object.attributionRequired != null) {
      yield r'attribution_required';
      yield serializers.serialize(
        object.attributionRequired,
        specifiedType: const FullType(bool),
      );
    }
    if (object.automatedAccessAllowed != null) {
      yield r'automated_access_allowed';
      yield serializers.serialize(
        object.automatedAccessAllowed,
        specifiedType: const FullType(bool),
      );
    }
    if (object.status != null) {
      yield r'status';
      yield serializers.serialize(
        object.status,
        specifiedType: const FullType(SourceStatusEnum),
      );
    }
    if (object.legalNotes != null) {
      yield r'legal_notes';
      yield serializers.serialize(
        object.legalNotes,
        specifiedType: const FullType(String),
      );
    }
    if (object.reviewedAt != null) {
      yield r'reviewed_at';
      yield serializers.serialize(
        object.reviewedAt,
        specifiedType: const FullType.nullable(DateTime),
      );
    }
    if (object.nextReviewAt != null) {
      yield r'next_review_at';
      yield serializers.serialize(
        object.nextReviewAt,
        specifiedType: const FullType.nullable(DateTime),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    ModelSource object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ModelSourceBuilder result,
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
        case r'code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.code = valueDes;
          break;
        case r'name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.name = valueDes;
          break;
        case r'kind':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(SourceKindEnum),
          ) as SourceKindEnum;
          result.kind = valueDes;
          break;
        case r'publisher':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.publisher = valueDes;
          break;
        case r'base_url':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.baseUrl = valueDes;
          break;
        case r'terms_url':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(AIProviderInputBaseUrl),
          ) as AIProviderInputBaseUrl?;
          if (valueDes == null) continue;
          result.termsUrl.replace(valueDes);
          break;
        case r'license_code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.licenseCode = valueDes;
          break;
        case r'license_url':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(AIProviderInputBaseUrl),
          ) as AIProviderInputBaseUrl?;
          if (valueDes == null) continue;
          result.licenseUrl.replace(valueDes);
          break;
        case r'usage_scope':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(JsonObject),
          ) as JsonObject?;
          if (valueDes == null) continue;
          result.usageScope = valueDes;
          break;
        case r'markets':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(JsonObject),
          ) as JsonObject?;
          if (valueDes == null) continue;
          result.markets = valueDes;
          break;
        case r'locales':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(JsonObject),
          ) as JsonObject?;
          if (valueDes == null) continue;
          result.locales = valueDes;
          break;
        case r'redistribution_allowed':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.redistributionAllowed = valueDes;
          break;
        case r'attribution_required':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.attributionRequired = valueDes;
          break;
        case r'automated_access_allowed':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.automatedAccessAllowed = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(SourceStatusEnum),
          ) as SourceStatusEnum?;
          if (valueDes == null) continue;
          result.status = valueDes;
          break;
        case r'legal_notes':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.legalNotes = valueDes;
          break;
        case r'reviewed_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.reviewedAt = valueDes;
          break;
        case r'next_review_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.nextReviewAt = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ModelSource deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ModelSourceBuilder();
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
