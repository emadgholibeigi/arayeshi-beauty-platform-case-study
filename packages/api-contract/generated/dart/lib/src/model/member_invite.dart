//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/role_enum.dart';
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'member_invite.g.dart';

/// MemberInvite
///
/// Properties:
/// * [userId]
/// * [role]
/// * [warehouseScopes]
@BuiltValue()
abstract class MemberInvite implements Built<MemberInvite, MemberInviteBuilder> {
  @BuiltValueField(wireName: r'user_id')
  String get userId;

  @BuiltValueField(wireName: r'role')
  RoleEnum get role;
  // enum roleEnum {  owner,  admin,  store_manager,  order,  inventory,  finance,  analyst,  support,  };

  @BuiltValueField(wireName: r'warehouse_scopes')
  BuiltList<String>? get warehouseScopes;

  MemberInvite._();

  factory MemberInvite([void updates(MemberInviteBuilder b)]) = _$MemberInvite;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(MemberInviteBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<MemberInvite> get serializer => _$MemberInviteSerializer();
}

class _$MemberInviteSerializer implements PrimitiveSerializer<MemberInvite> {
  @override
  final Iterable<Type> types = const [MemberInvite, _$MemberInvite];

  @override
  final String wireName = r'MemberInvite';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    MemberInvite object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'user_id';
    yield serializers.serialize(
      object.userId,
      specifiedType: const FullType(String),
    );
    yield r'role';
    yield serializers.serialize(
      object.role,
      specifiedType: const FullType(RoleEnum),
    );
    if (object.warehouseScopes != null) {
      yield r'warehouse_scopes';
      yield serializers.serialize(
        object.warehouseScopes,
        specifiedType: const FullType(BuiltList, [FullType(String)]),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    MemberInvite object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required MemberInviteBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'user_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.userId = valueDes;
          break;
        case r'role':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(RoleEnum),
          ) as RoleEnum;
          result.role = valueDes;
          break;
        case r'warehouse_scopes':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BuiltList, [FullType(String)]),
          ) as BuiltList<String>?;
          if (valueDes == null) continue;
          result.warehouseScopes.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  MemberInvite deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = MemberInviteBuilder();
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
