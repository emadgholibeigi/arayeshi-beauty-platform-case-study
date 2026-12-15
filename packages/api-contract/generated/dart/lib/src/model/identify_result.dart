//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'identify_result.g.dart';

/// IdentifyResult
///
/// Properties:
/// * [method]
/// * [persistedInput]
/// * [notice]
/// * [matches]
@BuiltValue()
abstract class IdentifyResult implements Built<IdentifyResult, IdentifyResultBuilder> {
  @BuiltValueField(wireName: r'method')
  String get method;

  @BuiltValueField(wireName: r'persisted_input')
  bool get persistedInput;

  @BuiltValueField(wireName: r'notice')
  String? get notice;

  @BuiltValueField(wireName: r'matches')
  BuiltList<BuiltMap<String, JsonObject?>> get matches;

  IdentifyResult._();

  factory IdentifyResult([void updates(IdentifyResultBuilder b)]) = _$IdentifyResult;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(IdentifyResultBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<IdentifyResult> get serializer => _$IdentifyResultSerializer();
}

class _$IdentifyResultSerializer implements PrimitiveSerializer<IdentifyResult> {
  @override
  final Iterable<Type> types = const [IdentifyResult, _$IdentifyResult];

  @override
  final String wireName = r'IdentifyResult';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    IdentifyResult object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'method';
    yield serializers.serialize(
      object.method,
      specifiedType: const FullType(String),
    );
    yield r'persisted_input';
    yield serializers.serialize(
      object.persistedInput,
      specifiedType: const FullType(bool),
    );
    if (object.notice != null) {
      yield r'notice';
      yield serializers.serialize(
        object.notice,
        specifiedType: const FullType(String),
      );
    }
    yield r'matches';
    yield serializers.serialize(
      object.matches,
      specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    IdentifyResult object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required IdentifyResultBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'method':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.method = valueDes;
          break;
        case r'persisted_input':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(bool),
          ) as bool;
          result.persistedInput = valueDes;
          break;
        case r'notice':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.notice = valueDes;
          break;
        case r'matches':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
          ) as BuiltList<BuiltMap<String, JsonObject?>>;
          result.matches.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  IdentifyResult deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = IdentifyResultBuilder();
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
