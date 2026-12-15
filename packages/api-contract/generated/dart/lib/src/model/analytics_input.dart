//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/surface_enum.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'analytics_input.g.dart';

/// AnalyticsInput
///
/// Properties:
/// * [eventName]
/// * [occurredAt]
/// * [surface]
/// * [properties]
/// * [consentScope]
/// * [objectType]
/// * [objectId]
@BuiltValue()
abstract class AnalyticsInput implements Built<AnalyticsInput, AnalyticsInputBuilder> {
  @BuiltValueField(wireName: r'event_name')
  String get eventName;

  @BuiltValueField(wireName: r'occurred_at')
  DateTime get occurredAt;

  @BuiltValueField(wireName: r'surface')
  SurfaceEnum get surface;
  // enum surfaceEnum {  storefront,  android,  ios,  windows,  };

  @BuiltValueField(wireName: r'properties')
  BuiltMap<String, JsonObject?>? get properties;

  @BuiltValueField(wireName: r'consent_scope')
  String get consentScope;

  @BuiltValueField(wireName: r'object_type')
  String? get objectType;

  @BuiltValueField(wireName: r'object_id')
  String? get objectId;

  AnalyticsInput._();

  factory AnalyticsInput([void updates(AnalyticsInputBuilder b)]) = _$AnalyticsInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(AnalyticsInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<AnalyticsInput> get serializer => _$AnalyticsInputSerializer();
}

class _$AnalyticsInputSerializer implements PrimitiveSerializer<AnalyticsInput> {
  @override
  final Iterable<Type> types = const [AnalyticsInput, _$AnalyticsInput];

  @override
  final String wireName = r'AnalyticsInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    AnalyticsInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'event_name';
    yield serializers.serialize(
      object.eventName,
      specifiedType: const FullType(String),
    );
    yield r'occurred_at';
    yield serializers.serialize(
      object.occurredAt,
      specifiedType: const FullType(DateTime),
    );
    yield r'surface';
    yield serializers.serialize(
      object.surface,
      specifiedType: const FullType(SurfaceEnum),
    );
    if (object.properties != null) {
      yield r'properties';
      yield serializers.serialize(
        object.properties,
        specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
      );
    }
    yield r'consent_scope';
    yield serializers.serialize(
      object.consentScope,
      specifiedType: const FullType(String),
    );
    if (object.objectType != null) {
      yield r'object_type';
      yield serializers.serialize(
        object.objectType,
        specifiedType: const FullType(String),
      );
    }
    if (object.objectId != null) {
      yield r'object_id';
      yield serializers.serialize(
        object.objectId,
        specifiedType: const FullType(String),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    AnalyticsInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required AnalyticsInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'event_name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.eventName = valueDes;
          break;
        case r'occurred_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.occurredAt = valueDes;
          break;
        case r'surface':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(SurfaceEnum),
          ) as SurfaceEnum;
          result.surface = valueDes;
          break;
        case r'properties':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>?;
          if (valueDes == null) continue;
          result.properties.replace(valueDes);
          break;
        case r'consent_scope':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.consentScope = valueDes;
          break;
        case r'object_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.objectType = valueDes;
          break;
        case r'object_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.objectId = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  AnalyticsInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = AnalyticsInputBuilder();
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
