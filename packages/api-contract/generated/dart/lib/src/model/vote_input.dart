//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'vote_input.g.dart';

/// VoteInput
///
/// Properties:
/// * [helpful]
/// * [deviceFingerprint]
@BuiltValue()
abstract class VoteInput implements Built<VoteInput, VoteInputBuilder> {
  @BuiltValueField(wireName: r'helpful')
  bool get helpful;

  @BuiltValueField(wireName: r'device_fingerprint')
  String? get deviceFingerprint;

  VoteInput._();

  factory VoteInput([void updates(VoteInputBuilder b)]) = _$VoteInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(VoteInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<VoteInput> get serializer => _$VoteInputSerializer();
}

class _$VoteInputSerializer implements PrimitiveSerializer<VoteInput> {
  @override
  final Iterable<Type> types = const [VoteInput, _$VoteInput];

  @override
  final String wireName = r'VoteInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    VoteInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'helpful';
    yield serializers.serialize(
      object.helpful,
      specifiedType: const FullType(bool),
    );
    if (object.deviceFingerprint != null) {
      yield r'device_fingerprint';
      yield serializers.serialize(
        object.deviceFingerprint,
        specifiedType: const FullType(String),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    VoteInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required VoteInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'helpful':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(bool),
          ) as bool;
          result.helpful = valueDes;
          break;
        case r'device_fingerprint':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.deviceFingerprint = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  VoteInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = VoteInputBuilder();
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
