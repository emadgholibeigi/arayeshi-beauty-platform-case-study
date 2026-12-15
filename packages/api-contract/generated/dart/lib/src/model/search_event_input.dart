//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/search_event_input_event_type_enum.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'search_event_input.g.dart';

/// SearchEventInput
///
/// Properties:
/// * [eventType]
/// * [analyticsConsent]
/// * [consentVersion]
/// * [sessionId]
/// * [query]
/// * [filters]
/// * [resultCount]
/// * [resultEntityType]
/// * [resultEntityId]
/// * [position]
/// * [latencyMs]
/// * [backend]
/// * [metadata]
@BuiltValue()
abstract class SearchEventInput implements Built<SearchEventInput, SearchEventInputBuilder> {
  @BuiltValueField(wireName: r'event_type')
  SearchEventInputEventTypeEnum get eventType;
  // enum eventTypeEnum {  search,  zero_result,  suggestion,  filter,  click,  compare,  wishlist,  };

  @BuiltValueField(wireName: r'analytics_consent')
  bool get analyticsConsent;

  @BuiltValueField(wireName: r'consent_version')
  String? get consentVersion;

  @BuiltValueField(wireName: r'session_id')
  String get sessionId;

  @BuiltValueField(wireName: r'query')
  String? get query;

  @BuiltValueField(wireName: r'filters')
  JsonObject? get filters;

  @BuiltValueField(wireName: r'result_count')
  int? get resultCount;

  @BuiltValueField(wireName: r'result_entity_type')
  String? get resultEntityType;

  @BuiltValueField(wireName: r'result_entity_id')
  String? get resultEntityId;

  @BuiltValueField(wireName: r'position')
  int? get position;

  @BuiltValueField(wireName: r'latency_ms')
  int? get latencyMs;

  @BuiltValueField(wireName: r'backend')
  String? get backend;

  @BuiltValueField(wireName: r'metadata')
  JsonObject? get metadata;

  SearchEventInput._();

  factory SearchEventInput([void updates(SearchEventInputBuilder b)]) = _$SearchEventInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SearchEventInputBuilder b) => b
      ..resultCount = 0;

  @BuiltValueSerializer(custom: true)
  static Serializer<SearchEventInput> get serializer => _$SearchEventInputSerializer();
}

class _$SearchEventInputSerializer implements PrimitiveSerializer<SearchEventInput> {
  @override
  final Iterable<Type> types = const [SearchEventInput, _$SearchEventInput];

  @override
  final String wireName = r'SearchEventInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    SearchEventInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'event_type';
    yield serializers.serialize(
      object.eventType,
      specifiedType: const FullType(SearchEventInputEventTypeEnum),
    );
    yield r'analytics_consent';
    yield serializers.serialize(
      object.analyticsConsent,
      specifiedType: const FullType(bool),
    );
    if (object.consentVersion != null) {
      yield r'consent_version';
      yield serializers.serialize(
        object.consentVersion,
        specifiedType: const FullType(String),
      );
    }
    yield r'session_id';
    yield serializers.serialize(
      object.sessionId,
      specifiedType: const FullType(String),
    );
    if (object.query != null) {
      yield r'query';
      yield serializers.serialize(
        object.query,
        specifiedType: const FullType(String),
      );
    }
    if (object.filters != null) {
      yield r'filters';
      yield serializers.serialize(
        object.filters,
        specifiedType: const FullType.nullable(JsonObject),
      );
    }
    if (object.resultCount != null) {
      yield r'result_count';
      yield serializers.serialize(
        object.resultCount,
        specifiedType: const FullType(int),
      );
    }
    if (object.resultEntityType != null) {
      yield r'result_entity_type';
      yield serializers.serialize(
        object.resultEntityType,
        specifiedType: const FullType(String),
      );
    }
    if (object.resultEntityId != null) {
      yield r'result_entity_id';
      yield serializers.serialize(
        object.resultEntityId,
        specifiedType: const FullType.nullable(String),
      );
    }
    if (object.position != null) {
      yield r'position';
      yield serializers.serialize(
        object.position,
        specifiedType: const FullType.nullable(int),
      );
    }
    if (object.latencyMs != null) {
      yield r'latency_ms';
      yield serializers.serialize(
        object.latencyMs,
        specifiedType: const FullType.nullable(int),
      );
    }
    if (object.backend != null) {
      yield r'backend';
      yield serializers.serialize(
        object.backend,
        specifiedType: const FullType(String),
      );
    }
    if (object.metadata != null) {
      yield r'metadata';
      yield serializers.serialize(
        object.metadata,
        specifiedType: const FullType.nullable(JsonObject),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    SearchEventInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required SearchEventInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'event_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(SearchEventInputEventTypeEnum),
          ) as SearchEventInputEventTypeEnum;
          result.eventType = valueDes;
          break;
        case r'analytics_consent':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(bool),
          ) as bool;
          result.analyticsConsent = valueDes;
          break;
        case r'consent_version':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.consentVersion = valueDes;
          break;
        case r'session_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.sessionId = valueDes;
          break;
        case r'query':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.query = valueDes;
          break;
        case r'filters':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(JsonObject),
          ) as JsonObject?;
          if (valueDes == null) continue;
          result.filters = valueDes;
          break;
        case r'result_count':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(int),
          ) as int?;
          if (valueDes == null) continue;
          result.resultCount = valueDes;
          break;
        case r'result_entity_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.resultEntityType = valueDes;
          break;
        case r'result_entity_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.resultEntityId = valueDes;
          break;
        case r'position':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(int),
          ) as int?;
          if (valueDes == null) continue;
          result.position = valueDes;
          break;
        case r'latency_ms':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(int),
          ) as int?;
          if (valueDes == null) continue;
          result.latencyMs = valueDes;
          break;
        case r'backend':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.backend = valueDes;
          break;
        case r'metadata':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(JsonObject),
          ) as JsonObject?;
          if (valueDes == null) continue;
          result.metadata = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  SearchEventInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SearchEventInputBuilder();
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
