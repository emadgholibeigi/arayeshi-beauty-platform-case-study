//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'approval_input.g.dart';

/// ApprovalInput
///
/// Properties:
/// * [reason]
@BuiltValue()
abstract class ApprovalInput implements Built<ApprovalInput, ApprovalInputBuilder> {
  @BuiltValueField(wireName: r'reason')
  String get reason;

  ApprovalInput._();

  factory ApprovalInput([void updates(ApprovalInputBuilder b)]) = _$ApprovalInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ApprovalInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ApprovalInput> get serializer => _$ApprovalInputSerializer();
}

class _$ApprovalInputSerializer implements PrimitiveSerializer<ApprovalInput> {
  @override
  final Iterable<Type> types = const [ApprovalInput, _$ApprovalInput];

  @override
  final String wireName = r'ApprovalInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ApprovalInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'reason';
    yield serializers.serialize(
      object.reason,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    ApprovalInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ApprovalInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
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
  ApprovalInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ApprovalInputBuilder();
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
