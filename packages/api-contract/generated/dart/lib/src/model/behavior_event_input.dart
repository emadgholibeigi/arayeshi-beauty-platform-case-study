//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/consent_scope_enum.dart';
import 'package:arayeshi_api/src/model/event_enum.dart';
import 'package:arayeshi_api/src/model/surface_enum.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'behavior_event_input.g.dart';

/// BehaviorEventInput
///
/// Properties:
/// * [event]
/// * [surface]
/// * [consentScope]
/// * [idempotencyKey]
/// * [occurredAt]
/// * [sessionToken]
/// * [skuId]
/// * [query]
/// * [context]
@BuiltValue()
abstract class BehaviorEventInput implements Built<BehaviorEventInput, BehaviorEventInputBuilder> {
  @BuiltValueField(wireName: r'event')
  EventEnum get event;
  // enum eventEnum {  view,  search,  click,  wishlist,  cart_add,  purchase,  rating,  return,  hide,  not_interested,  };

  @BuiltValueField(wireName: r'surface')
  SurfaceEnum get surface;
  // enum surfaceEnum {  storefront,  android,  ios,  windows,  };

  @BuiltValueField(wireName: r'consent_scope')
  ConsentScopeEnum get consentScope;
  // enum consentScopeEnum {  personalization,  };

  @BuiltValueField(wireName: r'idempotency_key')
  String get idempotencyKey;

  @BuiltValueField(wireName: r'occurred_at')
  DateTime get occurredAt;

  @BuiltValueField(wireName: r'session_token')
  String? get sessionToken;

  @BuiltValueField(wireName: r'sku_id')
  String? get skuId;

  @BuiltValueField(wireName: r'query')
  String? get query;

  @BuiltValueField(wireName: r'context')
  BuiltMap<String, JsonObject?>? get context;

  BehaviorEventInput._();

  factory BehaviorEventInput([void updates(BehaviorEventInputBuilder b)]) = _$BehaviorEventInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(BehaviorEventInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<BehaviorEventInput> get serializer => _$BehaviorEventInputSerializer();
}

class _$BehaviorEventInputSerializer implements PrimitiveSerializer<BehaviorEventInput> {
  @override
  final Iterable<Type> types = const [BehaviorEventInput, _$BehaviorEventInput];

  @override
  final String wireName = r'BehaviorEventInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    BehaviorEventInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'event';
    yield serializers.serialize(
      object.event,
      specifiedType: const FullType(EventEnum),
    );
    yield r'surface';
    yield serializers.serialize(
      object.surface,
      specifiedType: const FullType(SurfaceEnum),
    );
    yield r'consent_scope';
    yield serializers.serialize(
      object.consentScope,
      specifiedType: const FullType(ConsentScopeEnum),
    );
    yield r'idempotency_key';
    yield serializers.serialize(
      object.idempotencyKey,
      specifiedType: const FullType(String),
    );
    yield r'occurred_at';
    yield serializers.serialize(
      object.occurredAt,
      specifiedType: const FullType(DateTime),
    );
    if (object.sessionToken != null) {
      yield r'session_token';
      yield serializers.serialize(
        object.sessionToken,
        specifiedType: const FullType(String),
      );
    }
    if (object.skuId != null) {
      yield r'sku_id';
      yield serializers.serialize(
        object.skuId,
        specifiedType: const FullType.nullable(String),
      );
    }
    if (object.query != null) {
      yield r'query';
      yield serializers.serialize(
        object.query,
        specifiedType: const FullType(String),
      );
    }
    if (object.context != null) {
      yield r'context';
      yield serializers.serialize(
        object.context,
        specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    BehaviorEventInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required BehaviorEventInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'event':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(EventEnum),
          ) as EventEnum;
          result.event = valueDes;
          break;
        case r'surface':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(SurfaceEnum),
          ) as SurfaceEnum;
          result.surface = valueDes;
          break;
        case r'consent_scope':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(ConsentScopeEnum),
          ) as ConsentScopeEnum;
          result.consentScope = valueDes;
          break;
        case r'idempotency_key':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.idempotencyKey = valueDes;
          break;
        case r'occurred_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.occurredAt = valueDes;
          break;
        case r'session_token':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.sessionToken = valueDes;
          break;
        case r'sku_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.skuId = valueDes;
          break;
        case r'query':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.query = valueDes;
          break;
        case r'context':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>?;
          if (valueDes == null) continue;
          result.context.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  BehaviorEventInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = BehaviorEventInputBuilder();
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
