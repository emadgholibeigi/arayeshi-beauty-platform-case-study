//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/provider_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'payment_intent_input.g.dart';

/// PaymentIntentInput
///
/// Properties:
/// * [provider]
@BuiltValue()
abstract class PaymentIntentInput implements Built<PaymentIntentInput, PaymentIntentInputBuilder> {
  @BuiltValueField(wireName: r'provider')
  ProviderEnum? get provider;
  // enum providerEnum {  sandbox,  zarinpal,  cash_on_delivery,  installment,  };

  PaymentIntentInput._();

  factory PaymentIntentInput([void updates(PaymentIntentInputBuilder b)]) = _$PaymentIntentInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(PaymentIntentInputBuilder b) => b
      ..provider = ProviderEnum.sandbox;

  @BuiltValueSerializer(custom: true)
  static Serializer<PaymentIntentInput> get serializer => _$PaymentIntentInputSerializer();
}

class _$PaymentIntentInputSerializer implements PrimitiveSerializer<PaymentIntentInput> {
  @override
  final Iterable<Type> types = const [PaymentIntentInput, _$PaymentIntentInput];

  @override
  final String wireName = r'PaymentIntentInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    PaymentIntentInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    if (object.provider != null) {
      yield r'provider';
      yield serializers.serialize(
        object.provider,
        specifiedType: const FullType(ProviderEnum),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    PaymentIntentInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required PaymentIntentInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'provider':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(ProviderEnum),
          ) as ProviderEnum?;
          if (valueDes == null) continue;
          result.provider = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  PaymentIntentInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = PaymentIntentInputBuilder();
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
