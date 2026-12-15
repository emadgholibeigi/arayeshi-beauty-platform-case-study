//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/client_type_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'mfa_verify.g.dart';

/// MfaVerify
///
/// Properties:
/// * [preauthToken]
/// * [methodId]
/// * [code]
/// * [clientType]
@BuiltValue()
abstract class MfaVerify implements Built<MfaVerify, MfaVerifyBuilder> {
  @BuiltValueField(wireName: r'preauth_token')
  String get preauthToken;

  @BuiltValueField(wireName: r'method_id')
  String? get methodId;

  @BuiltValueField(wireName: r'code')
  String get code;

  @BuiltValueField(wireName: r'client_type')
  ClientTypeEnum? get clientType;
  // enum clientTypeEnum {  web,  mobile,  };

  MfaVerify._();

  factory MfaVerify([void updates(MfaVerifyBuilder b)]) = _$MfaVerify;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(MfaVerifyBuilder b) => b
      ..clientType = ClientTypeEnum.mobile;

  @BuiltValueSerializer(custom: true)
  static Serializer<MfaVerify> get serializer => _$MfaVerifySerializer();
}

class _$MfaVerifySerializer implements PrimitiveSerializer<MfaVerify> {
  @override
  final Iterable<Type> types = const [MfaVerify, _$MfaVerify];

  @override
  final String wireName = r'MfaVerify';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    MfaVerify object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'preauth_token';
    yield serializers.serialize(
      object.preauthToken,
      specifiedType: const FullType(String),
    );
    if (object.methodId != null) {
      yield r'method_id';
      yield serializers.serialize(
        object.methodId,
        specifiedType: const FullType(String),
      );
    }
    yield r'code';
    yield serializers.serialize(
      object.code,
      specifiedType: const FullType(String),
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
    MfaVerify object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required MfaVerifyBuilder result,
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
        case r'method_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.methodId = valueDes;
          break;
        case r'code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.code = valueDes;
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
  MfaVerify deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = MfaVerifyBuilder();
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
