//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/sandbox_payment_outcome_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'sandbox_payment.g.dart';

/// SandboxPayment
///
/// Properties:
/// * [attemptToken]
/// * [outcome]
@BuiltValue()
abstract class SandboxPayment implements Built<SandboxPayment, SandboxPaymentBuilder> {
  @BuiltValueField(wireName: r'attempt_token')
  String get attemptToken;

  @BuiltValueField(wireName: r'outcome')
  SandboxPaymentOutcomeEnum get outcome;
  // enum outcomeEnum {  captured,  failed,  pending,  unknown,  };

  SandboxPayment._();

  factory SandboxPayment([void updates(SandboxPaymentBuilder b)]) = _$SandboxPayment;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SandboxPaymentBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<SandboxPayment> get serializer => _$SandboxPaymentSerializer();
}

class _$SandboxPaymentSerializer implements PrimitiveSerializer<SandboxPayment> {
  @override
  final Iterable<Type> types = const [SandboxPayment, _$SandboxPayment];

  @override
  final String wireName = r'SandboxPayment';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    SandboxPayment object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'attempt_token';
    yield serializers.serialize(
      object.attemptToken,
      specifiedType: const FullType(String),
    );
    yield r'outcome';
    yield serializers.serialize(
      object.outcome,
      specifiedType: const FullType(SandboxPaymentOutcomeEnum),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    SandboxPayment object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required SandboxPaymentBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'attempt_token':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.attemptToken = valueDes;
          break;
        case r'outcome':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(SandboxPaymentOutcomeEnum),
          ) as SandboxPaymentOutcomeEnum;
          result.outcome = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  SandboxPayment deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SandboxPaymentBuilder();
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
