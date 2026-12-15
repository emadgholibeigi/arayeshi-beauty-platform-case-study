//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'impersonation_input.g.dart';

/// ImpersonationInput
///
/// Properties:
/// * [subjectId]
/// * [ticketReference]
/// * [reason]
/// * [mfaVerified]
@BuiltValue()
abstract class ImpersonationInput implements Built<ImpersonationInput, ImpersonationInputBuilder> {
  @BuiltValueField(wireName: r'subject_id')
  String get subjectId;

  @BuiltValueField(wireName: r'ticket_reference')
  String get ticketReference;

  @BuiltValueField(wireName: r'reason')
  String get reason;

  @BuiltValueField(wireName: r'mfa_verified')
  bool get mfaVerified;

  ImpersonationInput._();

  factory ImpersonationInput([void updates(ImpersonationInputBuilder b)]) = _$ImpersonationInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ImpersonationInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ImpersonationInput> get serializer => _$ImpersonationInputSerializer();
}

class _$ImpersonationInputSerializer implements PrimitiveSerializer<ImpersonationInput> {
  @override
  final Iterable<Type> types = const [ImpersonationInput, _$ImpersonationInput];

  @override
  final String wireName = r'ImpersonationInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ImpersonationInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'subject_id';
    yield serializers.serialize(
      object.subjectId,
      specifiedType: const FullType(String),
    );
    yield r'ticket_reference';
    yield serializers.serialize(
      object.ticketReference,
      specifiedType: const FullType(String),
    );
    yield r'reason';
    yield serializers.serialize(
      object.reason,
      specifiedType: const FullType(String),
    );
    yield r'mfa_verified';
    yield serializers.serialize(
      object.mfaVerified,
      specifiedType: const FullType(bool),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    ImpersonationInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ImpersonationInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'subject_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.subjectId = valueDes;
          break;
        case r'ticket_reference':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.ticketReference = valueDes;
          break;
        case r'reason':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.reason = valueDes;
          break;
        case r'mfa_verified':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(bool),
          ) as bool;
          result.mfaVerified = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ImpersonationInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ImpersonationInputBuilder();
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
