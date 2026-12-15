//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/device_input.dart';
import 'package:arayeshi_api/src/model/client_type_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'otp_verify.g.dart';

/// OtpVerify
///
/// Properties:
/// * [challengeId]
/// * [code]
/// * [device]
/// * [clientType]
@BuiltValue()
abstract class OtpVerify implements Built<OtpVerify, OtpVerifyBuilder> {
  @BuiltValueField(wireName: r'challenge_id')
  String get challengeId;

  @BuiltValueField(wireName: r'code')
  String get code;

  @BuiltValueField(wireName: r'device')
  DeviceInput get device;

  @BuiltValueField(wireName: r'client_type')
  ClientTypeEnum? get clientType;
  // enum clientTypeEnum {  web,  mobile,  };

  OtpVerify._();

  factory OtpVerify([void updates(OtpVerifyBuilder b)]) = _$OtpVerify;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(OtpVerifyBuilder b) => b
      ..clientType = ClientTypeEnum.mobile;

  @BuiltValueSerializer(custom: true)
  static Serializer<OtpVerify> get serializer => _$OtpVerifySerializer();
}

class _$OtpVerifySerializer implements PrimitiveSerializer<OtpVerify> {
  @override
  final Iterable<Type> types = const [OtpVerify, _$OtpVerify];

  @override
  final String wireName = r'OtpVerify';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    OtpVerify object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'challenge_id';
    yield serializers.serialize(
      object.challengeId,
      specifiedType: const FullType(String),
    );
    yield r'code';
    yield serializers.serialize(
      object.code,
      specifiedType: const FullType(String),
    );
    yield r'device';
    yield serializers.serialize(
      object.device,
      specifiedType: const FullType(DeviceInput),
    );
    if (object.clientType != null) {
      yield r'client_type';
      yield serializers.serialize(
        object.clientType,
        specifiedType: const FullType(ClientTypeEnum),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    OtpVerify object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required OtpVerifyBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'challenge_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.challengeId = valueDes;
          break;
        case r'code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.code = valueDes;
          break;
        case r'device':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DeviceInput),
          ) as DeviceInput;
          result.device.replace(valueDes);
          break;
        case r'client_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(ClientTypeEnum),
          ) as ClientTypeEnum?;
          if (valueDes == null) continue;
          result.clientType = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  OtpVerify deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = OtpVerifyBuilder();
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
