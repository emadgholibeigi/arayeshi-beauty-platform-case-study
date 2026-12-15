//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/console_user_update_status_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'patched_console_user_update.g.dart';

/// PatchedConsoleUserUpdate
///
/// Properties:
/// * [status]
/// * [revokeSessions]
/// * [reason]
@BuiltValue()
abstract class PatchedConsoleUserUpdate implements Built<PatchedConsoleUserUpdate, PatchedConsoleUserUpdateBuilder> {
  @BuiltValueField(wireName: r'status')
  ConsoleUserUpdateStatusEnum? get status;
  // enum statusEnum {  active,  suspended,  deleted,  };

  @BuiltValueField(wireName: r'revoke_sessions')
  bool? get revokeSessions;

  @BuiltValueField(wireName: r'reason')
  String? get reason;

  PatchedConsoleUserUpdate._();

  factory PatchedConsoleUserUpdate([void updates(PatchedConsoleUserUpdateBuilder b)]) = _$PatchedConsoleUserUpdate;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(PatchedConsoleUserUpdateBuilder b) => b
      ..revokeSessions = true;

  @BuiltValueSerializer(custom: true)
  static Serializer<PatchedConsoleUserUpdate> get serializer => _$PatchedConsoleUserUpdateSerializer();
}

class _$PatchedConsoleUserUpdateSerializer implements PrimitiveSerializer<PatchedConsoleUserUpdate> {
  @override
  final Iterable<Type> types = const [PatchedConsoleUserUpdate, _$PatchedConsoleUserUpdate];

  @override
  final String wireName = r'PatchedConsoleUserUpdate';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    PatchedConsoleUserUpdate object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    if (object.status != null) {
      yield r'status';
      yield serializers.serialize(
        object.status,
        specifiedType: const FullType(ConsoleUserUpdateStatusEnum),
      );
    }
    if (object.revokeSessions != null) {
      yield r'revoke_sessions';
      yield serializers.serialize(
        object.revokeSessions,
        specifiedType: const FullType(bool),
      );
    }
    if (object.reason != null) {
      yield r'reason';
      yield serializers.serialize(
        object.reason,
        specifiedType: const FullType(String),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    PatchedConsoleUserUpdate object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required PatchedConsoleUserUpdateBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(ConsoleUserUpdateStatusEnum),
          ) as ConsoleUserUpdateStatusEnum?;
          if (valueDes == null) continue;
          result.status = valueDes;
          break;
        case r'revoke_sessions':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.revokeSessions = valueDes;
          break;
        case r'reason':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.reason = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  PatchedConsoleUserUpdate deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = PatchedConsoleUserUpdateBuilder();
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
