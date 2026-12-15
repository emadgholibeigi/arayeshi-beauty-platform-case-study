//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'mfa_enroll.g.dart';

/// MfaEnroll
///
/// Properties:
/// * [preauthToken]
@BuiltValue()
abstract class MfaEnroll implements Built<MfaEnroll, MfaEnrollBuilder> {
  @BuiltValueField(wireName: r'preauth_token')
  String get preauthToken;

  MfaEnroll._();

  factory MfaEnroll([void updates(MfaEnrollBuilder b)]) = _$MfaEnroll;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(MfaEnrollBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<MfaEnroll> get serializer => _$MfaEnrollSerializer();
}

class _$MfaEnrollSerializer implements PrimitiveSerializer<MfaEnroll> {
  @override
  final Iterable<Type> types = const [MfaEnroll, _$MfaEnroll];

  @override
  final String wireName = r'MfaEnroll';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    MfaEnroll object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'preauth_token';
    yield serializers.serialize(
      object.preauthToken,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    MfaEnroll object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required MfaEnrollBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'preauth_token':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.preauthToken = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  MfaEnroll deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = MfaEnrollBuilder();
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
