//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/revision.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'queue.g.dart';

/// Queue
///
/// Properties:
/// * [counts]
/// * [candidates]
/// * [revisions]
/// * [qualityIssues]
@BuiltValue()
abstract class Queue implements Built<Queue, QueueBuilder> {
  @BuiltValueField(wireName: r'counts')
  BuiltMap<String, int> get counts;

  @BuiltValueField(wireName: r'candidates')
  BuiltList<BuiltMap<String, JsonObject?>> get candidates;

  @BuiltValueField(wireName: r'revisions')
  BuiltList<Revision> get revisions;

  @BuiltValueField(wireName: r'quality_issues')
  BuiltList<BuiltMap<String, JsonObject?>> get qualityIssues;

  Queue._();

  factory Queue([void updates(QueueBuilder b)]) = _$Queue;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(QueueBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<Queue> get serializer => _$QueueSerializer();
}

class _$QueueSerializer implements PrimitiveSerializer<Queue> {
  @override
  final Iterable<Type> types = const [Queue, _$Queue];

  @override
  final String wireName = r'Queue';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    Queue object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'counts';
    yield serializers.serialize(
      object.counts,
      specifiedType: const FullType(BuiltMap, [FullType(String), FullType(int)]),
    );
    yield r'candidates';
    yield serializers.serialize(
      object.candidates,
      specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
    );
    yield r'revisions';
    yield serializers.serialize(
      object.revisions,
      specifiedType: const FullType(BuiltList, [FullType(Revision)]),
    );
    yield r'quality_issues';
    yield serializers.serialize(
      object.qualityIssues,
      specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    Queue object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required QueueBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'counts':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltMap, [FullType(String), FullType(int)]),
          ) as BuiltMap<String, int>;
          result.counts.replace(valueDes);
          break;
        case r'candidates':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
          ) as BuiltList<BuiltMap<String, JsonObject?>>;
          result.candidates.replace(valueDes);
          break;
        case r'revisions':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(Revision)]),
          ) as BuiltList<Revision>;
          result.revisions.replace(valueDes);
          break;
        case r'quality_issues':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
          ) as BuiltList<BuiltMap<String, JsonObject?>>;
          result.qualityIssues.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  Queue deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = QueueBuilder();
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
