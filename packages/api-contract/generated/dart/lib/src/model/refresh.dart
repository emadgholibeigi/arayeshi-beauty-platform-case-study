//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/client_type_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'refresh.g.dart';

/// Refresh
///
/// Properties:
/// * [refreshToken]
/// * [clientType]
@BuiltValue()
abstract class Refresh implements Built<Refresh, RefreshBuilder> {
  @BuiltValueField(wireName: r'refresh_token')
  String? get refreshToken;

  @BuiltValueField(wireName: r'client_type')
  ClientTypeEnum? get clientType;
  // enum clientTypeEnum {  web,  mobile,  };

  Refresh._();

  factory Refresh([void updates(RefreshBuilder b)]) = _$Refresh;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(RefreshBuilder b) => b
      ..clientType = ClientTypeEnum.mobile;

  @BuiltValueSerializer(custom: true)
  static Serializer<Refresh> get serializer => _$RefreshSerializer();
}

class _$RefreshSerializer implements PrimitiveSerializer<Refresh> {
  @override
  final Iterable<Type> types = const [Refresh, _$Refresh];

  @override
  final String wireName = r'Refresh';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    Refresh object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    if (object.refreshToken != null) {
      yield r'refresh_token';
      yield serializers.serialize(
        object.refreshToken,
        specifiedType: const FullType(String),
      );
    }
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
    Refresh object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required RefreshBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'refresh_token':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.refreshToken = valueDes;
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
  Refresh deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = RefreshBuilder();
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
