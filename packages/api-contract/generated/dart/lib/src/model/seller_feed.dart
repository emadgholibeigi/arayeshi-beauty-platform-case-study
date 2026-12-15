//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/seller_feed_status_enum.dart';
import 'package:arayeshi_api/src/model/seller_feed_kind_enum.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'seller_feed.g.dart';

/// SellerFeed
///
/// Properties:
/// * [id]
/// * [createdAt]
/// * [updatedAt]
/// * [name]
/// * [kind]
/// * [status]
/// * [mapping]
/// * [endpointHost]
/// * [freshnessSlaMinutes]
/// * [lastSuccessAt]
/// * [consecutiveFailures]
/// * [seller]
@BuiltValue()
abstract class SellerFeed implements Built<SellerFeed, SellerFeedBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'created_at')
  DateTime get createdAt;

  @BuiltValueField(wireName: r'updated_at')
  DateTime get updatedAt;

  @BuiltValueField(wireName: r'name')
  String get name;

  @BuiltValueField(wireName: r'kind')
  SellerFeedKindEnum get kind;
  // enum kindEnum {  csv,  api,  webhook,  };

  @BuiltValueField(wireName: r'status')
  SellerFeedStatusEnum? get status;
  // enum statusEnum {  draft,  active,  degraded,  paused,  };

  @BuiltValueField(wireName: r'mapping')
  JsonObject? get mapping;

  @BuiltValueField(wireName: r'endpoint_host')
  String? get endpointHost;

  @BuiltValueField(wireName: r'freshness_sla_minutes')
  int? get freshnessSlaMinutes;

  @BuiltValueField(wireName: r'last_success_at')
  DateTime? get lastSuccessAt;

  @BuiltValueField(wireName: r'consecutive_failures')
  int get consecutiveFailures;

  @BuiltValueField(wireName: r'seller')
  String get seller;

  SellerFeed._();

  factory SellerFeed([void updates(SellerFeedBuilder b)]) = _$SellerFeed;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SellerFeedBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<SellerFeed> get serializer => _$SellerFeedSerializer();
}

class _$SellerFeedSerializer implements PrimitiveSerializer<SellerFeed> {
  @override
  final Iterable<Type> types = const [SellerFeed, _$SellerFeed];

  @override
  final String wireName = r'SellerFeed';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    SellerFeed object, {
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
    yield r'name';
    yield serializers.serialize(
      object.name,
      specifiedType: const FullType(String),
    );
    yield r'kind';
    yield serializers.serialize(
      object.kind,
      specifiedType: const FullType(SellerFeedKindEnum),
    );
    if (object.status != null) {
      yield r'status';
      yield serializers.serialize(
        object.status,
        specifiedType: const FullType(SellerFeedStatusEnum),
      );
    }
    if (object.mapping != null) {
      yield r'mapping';
      yield serializers.serialize(
        object.mapping,
        specifiedType: const FullType.nullable(JsonObject),
      );
    }
    if (object.endpointHost != null) {
      yield r'endpoint_host';
      yield serializers.serialize(
        object.endpointHost,
        specifiedType: const FullType(String),
      );
    }
    if (object.freshnessSlaMinutes != null) {
      yield r'freshness_sla_minutes';
      yield serializers.serialize(
        object.freshnessSlaMinutes,
        specifiedType: const FullType(int),
      );
    }
    yield r'last_success_at';
    yield object.lastSuccessAt == null ? null : serializers.serialize(
      object.lastSuccessAt,
      specifiedType: const FullType.nullable(DateTime),
    );
    yield r'consecutive_failures';
    yield serializers.serialize(
      object.consecutiveFailures,
      specifiedType: const FullType(int),
    );
    yield r'seller';
    yield serializers.serialize(
      object.seller,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    SellerFeed object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required SellerFeedBuilder result,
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
            specifiedType: const FullType(SellerFeedKindEnum),
          ) as SellerFeedKindEnum;
          result.kind = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(SellerFeedStatusEnum),
          ) as SellerFeedStatusEnum?;
          if (valueDes == null) continue;
          result.status = valueDes;
          break;
        case r'mapping':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(JsonObject),
          ) as JsonObject?;
          if (valueDes == null) continue;
          result.mapping = valueDes;
          break;
        case r'endpoint_host':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.endpointHost = valueDes;
          break;
        case r'freshness_sla_minutes':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(int),
          ) as int?;
          if (valueDes == null) continue;
          result.freshnessSlaMinutes = valueDes;
          break;
        case r'last_success_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.lastSuccessAt = valueDes;
          break;
        case r'consecutive_failures':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.consecutiveFailures = valueDes;
          break;
        case r'seller':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.seller = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  SellerFeed deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SellerFeedBuilder();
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
