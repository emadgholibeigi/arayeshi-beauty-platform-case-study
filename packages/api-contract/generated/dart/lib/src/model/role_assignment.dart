//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'role_assignment.g.dart';

/// RoleAssignment
///
/// Properties:
/// * [userId]
/// * [roleCode]
/// * [scopeType]
/// * [scopeId]
/// * [validTo]
/// * [reason]
@BuiltValue()
abstract class RoleAssignment implements Built<RoleAssignment, RoleAssignmentBuilder> {
  @BuiltValueField(wireName: r'user_id')
  String get userId;

  @BuiltValueField(wireName: r'role_code')
  String get roleCode;

  @BuiltValueField(wireName: r'scope_type')
  String? get scopeType;

  @BuiltValueField(wireName: r'scope_id')
  String? get scopeId;

  @BuiltValueField(wireName: r'valid_to')
  DateTime? get validTo;

  @BuiltValueField(wireName: r'reason')
  String get reason;

  RoleAssignment._();

  factory RoleAssignment([void updates(RoleAssignmentBuilder b)]) = _$RoleAssignment;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(RoleAssignmentBuilder b) => b
      ..scopeType = 'global'
      ..scopeId = '*';

  @BuiltValueSerializer(custom: true)
  static Serializer<RoleAssignment> get serializer => _$RoleAssignmentSerializer();
}

class _$RoleAssignmentSerializer implements PrimitiveSerializer<RoleAssignment> {
  @override
  final Iterable<Type> types = const [RoleAssignment, _$RoleAssignment];

  @override
  final String wireName = r'RoleAssignment';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    RoleAssignment object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'user_id';
    yield serializers.serialize(
      object.userId,
      specifiedType: const FullType(String),
    );
    yield r'role_code';
    yield serializers.serialize(
      object.roleCode,
      specifiedType: const FullType(String),
    );
    if (object.scopeType != null) {
      yield r'scope_type';
      yield serializers.serialize(
        object.scopeType,
        specifiedType: const FullType(String),
      );
    }
    if (object.scopeId != null) {
      yield r'scope_id';
      yield serializers.serialize(
        object.scopeId,
        specifiedType: const FullType(String),
      );
    }
    if (object.validTo != null) {
      yield r'valid_to';
      yield serializers.serialize(
        object.validTo,
        specifiedType: const FullType.nullable(DateTime),
      );
    }
    yield r'reason';
    yield serializers.serialize(
      object.reason,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    RoleAssignment object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required RoleAssignmentBuilder result,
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
        case r'role_code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.roleCode = valueDes;
          break;
        case r'scope_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.scopeType = valueDes;
          break;
        case r'scope_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.scopeId = valueDes;
          break;
        case r'valid_to':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.validTo = valueDes;
          break;
        case r'reason':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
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
  RoleAssignment deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = RoleAssignmentBuilder();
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
