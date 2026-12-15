//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'merge_result.g.dart';

/// MergeResult
///
/// Properties:
/// * [mergeId]
/// * [status]
@BuiltValue()
abstract class MergeResult implements Built<MergeResult, MergeResultBuilder> {
  @BuiltValueField(wireName: r'merge_id')
  String get mergeId;

  @BuiltValueField(wireName: r'status')
  String get status;

  MergeResult._();

  factory MergeResult([void updates(MergeResultBuilder b)]) = _$MergeResult;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(MergeResultBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<MergeResult> get serializer => _$MergeResultSerializer();
}

class _$MergeResultSerializer implements PrimitiveSerializer<MergeResult> {
  @override
  final Iterable<Type> types = const [MergeResult, _$MergeResult];

  @override
  final String wireName = r'MergeResult';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    MergeResult object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'merge_id';
    yield serializers.serialize(
      object.mergeId,
      specifiedType: const FullType(String),
    );
    yield r'status';
    yield serializers.serialize(
      object.status,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    MergeResult object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required MergeResultBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'merge_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.mergeId = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.status = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  MergeResult deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = MergeResultBuilder();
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
