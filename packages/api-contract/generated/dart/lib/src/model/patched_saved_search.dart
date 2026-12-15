//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/frequency_enum.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'patched_saved_search.g.dart';

/// PatchedSavedSearch
///
/// Properties:
/// * [id]
/// * [name]
/// * [query]
/// * [filters]
/// * [alertOptIn]
/// * [frequency]
/// * [cooldownHours]
/// * [lastNotifiedAt]
/// * [createdAt]
/// * [updatedAt]
@BuiltValue()
abstract class PatchedSavedSearch implements Built<PatchedSavedSearch, PatchedSavedSearchBuilder> {
  @BuiltValueField(wireName: r'id')
  String? get id;

  @BuiltValueField(wireName: r'name')
  String? get name;

  @BuiltValueField(wireName: r'query')
  String? get query;

  @BuiltValueField(wireName: r'filters')
  JsonObject? get filters;

  @BuiltValueField(wireName: r'alert_opt_in')
  bool? get alertOptIn;

  @BuiltValueField(wireName: r'frequency')
  FrequencyEnum? get frequency;
  // enum frequencyEnum {  immediate,  daily,  weekly,  };

  @BuiltValueField(wireName: r'cooldown_hours')
  int? get cooldownHours;

  @BuiltValueField(wireName: r'last_notified_at')
  DateTime? get lastNotifiedAt;

  @BuiltValueField(wireName: r'created_at')
  DateTime? get createdAt;

  @BuiltValueField(wireName: r'updated_at')
  DateTime? get updatedAt;

  PatchedSavedSearch._();

  factory PatchedSavedSearch([void updates(PatchedSavedSearchBuilder b)]) = _$PatchedSavedSearch;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(PatchedSavedSearchBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<PatchedSavedSearch> get serializer => _$PatchedSavedSearchSerializer();
}

class _$PatchedSavedSearchSerializer implements PrimitiveSerializer<PatchedSavedSearch> {
  @override
  final Iterable<Type> types = const [PatchedSavedSearch, _$PatchedSavedSearch];

  @override
  final String wireName = r'PatchedSavedSearch';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    PatchedSavedSearch object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    if (object.id != null) {
      yield r'id';
      yield serializers.serialize(
        object.id,
        specifiedType: const FullType(String),
      );
    }
    if (object.name != null) {
      yield r'name';
      yield serializers.serialize(
        object.name,
        specifiedType: const FullType(String),
      );
    }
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
    if (object.alertOptIn != null) {
      yield r'alert_opt_in';
      yield serializers.serialize(
        object.alertOptIn,
        specifiedType: const FullType(bool),
      );
    }
    if (object.frequency != null) {
      yield r'frequency';
      yield serializers.serialize(
        object.frequency,
        specifiedType: const FullType(FrequencyEnum),
      );
    }
    if (object.cooldownHours != null) {
      yield r'cooldown_hours';
      yield serializers.serialize(
        object.cooldownHours,
        specifiedType: const FullType(int),
      );
    }
    if (object.lastNotifiedAt != null) {
      yield r'last_notified_at';
      yield serializers.serialize(
        object.lastNotifiedAt,
        specifiedType: const FullType.nullable(DateTime),
      );
    }
    if (object.createdAt != null) {
      yield r'created_at';
      yield serializers.serialize(
        object.createdAt,
        specifiedType: const FullType(DateTime),
      );
    }
    if (object.updatedAt != null) {
      yield r'updated_at';
      yield serializers.serialize(
        object.updatedAt,
        specifiedType: const FullType(DateTime),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    PatchedSavedSearch object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required PatchedSavedSearchBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.id = valueDes;
          break;
        case r'name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.name = valueDes;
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
        case r'alert_opt_in':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.alertOptIn = valueDes;
          break;
        case r'frequency':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(FrequencyEnum),
          ) as FrequencyEnum?;
          if (valueDes == null) continue;
          result.frequency = valueDes;
          break;
        case r'cooldown_hours':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(int),
          ) as int?;
          if (valueDes == null) continue;
          result.cooldownHours = valueDes;
          break;
        case r'last_notified_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.lastNotifiedAt = valueDes;
          break;
        case r'created_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.createdAt = valueDes;
          break;
        case r'updated_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.updatedAt = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  PatchedSavedSearch deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = PatchedSavedSearchBuilder();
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
