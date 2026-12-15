//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/entity_type_enum.dart';
import 'package:arayeshi_api/src/model/ai_provider_input_base_url.dart';
import 'package:arayeshi_api/src/model/media_asset_status_enum.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'media_asset.g.dart';

/// MediaAsset
///
/// Properties:
/// * [id]
/// * [createdAt]
/// * [updatedAt]
/// * [entityType]
/// * [entityId]
/// * [kind]
/// * [originalUrl]
/// * [storageKey]
/// * [checksumSha256]
/// * [altFa]
/// * [altEn]
/// * [aspectRatio]
/// * [dominantColor]
/// * [position]
/// * [licenseCode]
/// * [licenseUrl]
/// * [attribution]
/// * [territories]
/// * [rightsExpiresAt]
/// * [status]
/// * [rightsVerifiedAt]
/// * [source_]
/// * [rightsVerifiedBy]
@BuiltValue()
abstract class MediaAsset implements Built<MediaAsset, MediaAssetBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'created_at')
  DateTime get createdAt;

  @BuiltValueField(wireName: r'updated_at')
  DateTime get updatedAt;

  @BuiltValueField(wireName: r'entity_type')
  EntityTypeEnum get entityType;
  // enum entityTypeEnum {  brand,  product,  sku,  };

  @BuiltValueField(wireName: r'entity_id')
  String get entityId;

  @BuiltValueField(wireName: r'kind')
  String? get kind;

  @BuiltValueField(wireName: r'original_url')
  String get originalUrl;

  @BuiltValueField(wireName: r'storage_key')
  String? get storageKey;

  @BuiltValueField(wireName: r'checksum_sha256')
  String get checksumSha256;

  @BuiltValueField(wireName: r'alt_fa')
  String get altFa;

  @BuiltValueField(wireName: r'alt_en')
  String? get altEn;

  @BuiltValueField(wireName: r'aspect_ratio')
  String? get aspectRatio;

  @BuiltValueField(wireName: r'dominant_color')
  String? get dominantColor;

  @BuiltValueField(wireName: r'position')
  int? get position;

  @BuiltValueField(wireName: r'license_code')
  String get licenseCode;

  @BuiltValueField(wireName: r'license_url')
  AIProviderInputBaseUrl? get licenseUrl;

  @BuiltValueField(wireName: r'attribution')
  String? get attribution;

  @BuiltValueField(wireName: r'territories')
  JsonObject? get territories;

  @BuiltValueField(wireName: r'rights_expires_at')
  DateTime? get rightsExpiresAt;

  @BuiltValueField(wireName: r'status')
  MediaAssetStatusEnum get status;
  // enum statusEnum {  quarantined,  approved,  expired,  takedown,  };

  @BuiltValueField(wireName: r'rights_verified_at')
  DateTime? get rightsVerifiedAt;

  @BuiltValueField(wireName: r'source')
  String get source_;

  @BuiltValueField(wireName: r'rights_verified_by')
  String? get rightsVerifiedBy;

  MediaAsset._();

  factory MediaAsset([void updates(MediaAssetBuilder b)]) = _$MediaAsset;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(MediaAssetBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<MediaAsset> get serializer => _$MediaAssetSerializer();
}

class _$MediaAssetSerializer implements PrimitiveSerializer<MediaAsset> {
  @override
  final Iterable<Type> types = const [MediaAsset, _$MediaAsset];

  @override
  final String wireName = r'MediaAsset';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    MediaAsset object, {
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
    yield r'entity_type';
    yield serializers.serialize(
      object.entityType,
      specifiedType: const FullType(EntityTypeEnum),
    );
    yield r'entity_id';
    yield serializers.serialize(
      object.entityId,
      specifiedType: const FullType(String),
    );
    if (object.kind != null) {
      yield r'kind';
      yield serializers.serialize(
        object.kind,
        specifiedType: const FullType(String),
      );
    }
    yield r'original_url';
    yield serializers.serialize(
      object.originalUrl,
      specifiedType: const FullType(String),
    );
    if (object.storageKey != null) {
      yield r'storage_key';
      yield serializers.serialize(
        object.storageKey,
        specifiedType: const FullType(String),
      );
    }
    yield r'checksum_sha256';
    yield serializers.serialize(
      object.checksumSha256,
      specifiedType: const FullType(String),
    );
    yield r'alt_fa';
    yield serializers.serialize(
      object.altFa,
      specifiedType: const FullType(String),
    );
    if (object.altEn != null) {
      yield r'alt_en';
      yield serializers.serialize(
        object.altEn,
        specifiedType: const FullType(String),
      );
    }
    if (object.aspectRatio != null) {
      yield r'aspect_ratio';
      yield serializers.serialize(
        object.aspectRatio,
        specifiedType: const FullType(String),
      );
    }
    if (object.dominantColor != null) {
      yield r'dominant_color';
      yield serializers.serialize(
        object.dominantColor,
        specifiedType: const FullType(String),
      );
    }
    if (object.position != null) {
      yield r'position';
      yield serializers.serialize(
        object.position,
        specifiedType: const FullType(int),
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
    if (object.attribution != null) {
      yield r'attribution';
      yield serializers.serialize(
        object.attribution,
        specifiedType: const FullType(String),
      );
    }
    if (object.territories != null) {
      yield r'territories';
      yield serializers.serialize(
        object.territories,
        specifiedType: const FullType.nullable(JsonObject),
      );
    }
    if (object.rightsExpiresAt != null) {
      yield r'rights_expires_at';
      yield serializers.serialize(
        object.rightsExpiresAt,
        specifiedType: const FullType.nullable(DateTime),
      );
    }
    yield r'status';
    yield serializers.serialize(
      object.status,
      specifiedType: const FullType(MediaAssetStatusEnum),
    );
    yield r'rights_verified_at';
    yield object.rightsVerifiedAt == null ? null : serializers.serialize(
      object.rightsVerifiedAt,
      specifiedType: const FullType.nullable(DateTime),
    );
    yield r'source';
    yield serializers.serialize(
      object.source_,
      specifiedType: const FullType(String),
    );
    yield r'rights_verified_by';
    yield object.rightsVerifiedBy == null ? null : serializers.serialize(
      object.rightsVerifiedBy,
      specifiedType: const FullType.nullable(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    MediaAsset object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required MediaAssetBuilder result,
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
        case r'entity_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(EntityTypeEnum),
          ) as EntityTypeEnum;
          result.entityType = valueDes;
          break;
        case r'entity_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.entityId = valueDes;
          break;
        case r'kind':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.kind = valueDes;
          break;
        case r'original_url':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.originalUrl = valueDes;
          break;
        case r'storage_key':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.storageKey = valueDes;
          break;
        case r'checksum_sha256':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.checksumSha256 = valueDes;
          break;
        case r'alt_fa':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.altFa = valueDes;
          break;
        case r'alt_en':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.altEn = valueDes;
          break;
        case r'aspect_ratio':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.aspectRatio = valueDes;
          break;
        case r'dominant_color':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.dominantColor = valueDes;
          break;
        case r'position':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(int),
          ) as int?;
          if (valueDes == null) continue;
          result.position = valueDes;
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
        case r'attribution':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.attribution = valueDes;
          break;
        case r'territories':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(JsonObject),
          ) as JsonObject?;
          if (valueDes == null) continue;
          result.territories = valueDes;
          break;
        case r'rights_expires_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.rightsExpiresAt = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(MediaAssetStatusEnum),
          ) as MediaAssetStatusEnum;
          result.status = valueDes;
          break;
        case r'rights_verified_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.rightsVerifiedAt = valueDes;
          break;
        case r'source':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.source_ = valueDes;
          break;
        case r'rights_verified_by':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.rightsVerifiedBy = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  MediaAsset deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = MediaAssetBuilder();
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
