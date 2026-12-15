//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/brand_master_status_enum.dart';
import 'package:arayeshi_api/src/model/coverage_level_enum.dart';
import 'package:arayeshi_api/src/model/ai_provider_input_base_url.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'brand_master.g.dart';

/// BrandMaster
///
/// Properties:
/// * [id]
/// * [canonicalName]
/// * [slug]
/// * [nameFa]
/// * [countryCode]
/// * [officialWebsite]
/// * [status]
/// * [coverageLevel]
/// * [source_]
/// * [sourceExternalId]
/// * [sourceCheckedAt]
/// * [nextReviewAt]
/// * [owner]
/// * [mergedInto]
/// * [publishedRevision]
/// * [isDemo]
@BuiltValue()
abstract class BrandMaster implements Built<BrandMaster, BrandMasterBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'canonical_name')
  String get canonicalName;

  @BuiltValueField(wireName: r'slug')
  String get slug;

  @BuiltValueField(wireName: r'name_fa')
  String? get nameFa;

  @BuiltValueField(wireName: r'country_code')
  String? get countryCode;

  @BuiltValueField(wireName: r'official_website')
  AIProviderInputBaseUrl? get officialWebsite;

  @BuiltValueField(wireName: r'status')
  BrandMasterStatusEnum? get status;
  // enum statusEnum {  candidate,  active,  inactive,  merged,  rejected,  };

  @BuiltValueField(wireName: r'coverage_level')
  CoverageLevelEnum? get coverageLevel;
  // enum coverageLevelEnum {  D0,  D1,  D2,  D3,  D4,  D5,  };

  @BuiltValueField(wireName: r'source')
  String get source_;

  @BuiltValueField(wireName: r'source_external_id')
  String get sourceExternalId;

  @BuiltValueField(wireName: r'source_checked_at')
  DateTime? get sourceCheckedAt;

  @BuiltValueField(wireName: r'next_review_at')
  DateTime? get nextReviewAt;

  @BuiltValueField(wireName: r'owner')
  String? get owner;

  @BuiltValueField(wireName: r'merged_into')
  String? get mergedInto;

  @BuiltValueField(wireName: r'published_revision')
  String? get publishedRevision;

  @BuiltValueField(wireName: r'is_demo')
  bool? get isDemo;

  BrandMaster._();

  factory BrandMaster([void updates(BrandMasterBuilder b)]) = _$BrandMaster;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(BrandMasterBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<BrandMaster> get serializer => _$BrandMasterSerializer();
}

class _$BrandMasterSerializer implements PrimitiveSerializer<BrandMaster> {
  @override
  final Iterable<Type> types = const [BrandMaster, _$BrandMaster];

  @override
  final String wireName = r'BrandMaster';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    BrandMaster object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'id';
    yield serializers.serialize(
      object.id,
      specifiedType: const FullType(String),
    );
    yield r'canonical_name';
    yield serializers.serialize(
      object.canonicalName,
      specifiedType: const FullType(String),
    );
    yield r'slug';
    yield serializers.serialize(
      object.slug,
      specifiedType: const FullType(String),
    );
    if (object.nameFa != null) {
      yield r'name_fa';
      yield serializers.serialize(
        object.nameFa,
        specifiedType: const FullType(String),
      );
    }
    if (object.countryCode != null) {
      yield r'country_code';
      yield serializers.serialize(
        object.countryCode,
        specifiedType: const FullType(String),
      );
    }
    if (object.officialWebsite != null) {
      yield r'official_website';
      yield serializers.serialize(
        object.officialWebsite,
        specifiedType: const FullType(AIProviderInputBaseUrl),
      );
    }
    if (object.status != null) {
      yield r'status';
      yield serializers.serialize(
        object.status,
        specifiedType: const FullType(BrandMasterStatusEnum),
      );
    }
    if (object.coverageLevel != null) {
      yield r'coverage_level';
      yield serializers.serialize(
        object.coverageLevel,
        specifiedType: const FullType(CoverageLevelEnum),
      );
    }
    yield r'source';
    yield serializers.serialize(
      object.source_,
      specifiedType: const FullType(String),
    );
    yield r'source_external_id';
    yield serializers.serialize(
      object.sourceExternalId,
      specifiedType: const FullType(String),
    );
    if (object.sourceCheckedAt != null) {
      yield r'source_checked_at';
      yield serializers.serialize(
        object.sourceCheckedAt,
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
    if (object.owner != null) {
      yield r'owner';
      yield serializers.serialize(
        object.owner,
        specifiedType: const FullType.nullable(String),
      );
    }
    yield r'merged_into';
    yield object.mergedInto == null ? null : serializers.serialize(
      object.mergedInto,
      specifiedType: const FullType.nullable(String),
    );
    yield r'published_revision';
    yield object.publishedRevision == null ? null : serializers.serialize(
      object.publishedRevision,
      specifiedType: const FullType.nullable(String),
    );
    if (object.isDemo != null) {
      yield r'is_demo';
      yield serializers.serialize(
        object.isDemo,
        specifiedType: const FullType(bool),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    BrandMaster object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required BrandMasterBuilder result,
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
        case r'canonical_name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.canonicalName = valueDes;
          break;
        case r'slug':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.slug = valueDes;
          break;
        case r'name_fa':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.nameFa = valueDes;
          break;
        case r'country_code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.countryCode = valueDes;
          break;
        case r'official_website':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(AIProviderInputBaseUrl),
          ) as AIProviderInputBaseUrl?;
          if (valueDes == null) continue;
          result.officialWebsite.replace(valueDes);
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BrandMasterStatusEnum),
          ) as BrandMasterStatusEnum?;
          if (valueDes == null) continue;
          result.status = valueDes;
          break;
        case r'coverage_level':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(CoverageLevelEnum),
          ) as CoverageLevelEnum?;
          if (valueDes == null) continue;
          result.coverageLevel = valueDes;
          break;
        case r'source':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.source_ = valueDes;
          break;
        case r'source_external_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.sourceExternalId = valueDes;
          break;
        case r'source_checked_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.sourceCheckedAt = valueDes;
          break;
        case r'next_review_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.nextReviewAt = valueDes;
          break;
        case r'owner':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.owner = valueDes;
          break;
        case r'merged_into':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.mergedInto = valueDes;
          break;
        case r'published_revision':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.publishedRevision = valueDes;
          break;
        case r'is_demo':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.isDemo = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  BrandMaster deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = BrandMasterBuilder();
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
