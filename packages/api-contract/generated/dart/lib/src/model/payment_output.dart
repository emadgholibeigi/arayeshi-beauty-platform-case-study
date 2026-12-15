//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/payment_attempt_output.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'payment_output.g.dart';

/// PaymentOutput
///
/// Properties:
/// * [id]
/// * [publicReference]
/// * [checkoutId]
/// * [status]
/// * [provider]
/// * [amountMinor]
/// * [currency]
/// * [expiresAt]
/// * [attempt]
/// * [orderPublicNumber]
@BuiltValue()
abstract class PaymentOutput implements Built<PaymentOutput, PaymentOutputBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'public_reference')
  String get publicReference;

  @BuiltValueField(wireName: r'checkout_id')
  String get checkoutId;

  @BuiltValueField(wireName: r'status')
  String get status;

  @BuiltValueField(wireName: r'provider')
  String get provider;

  @BuiltValueField(wireName: r'amount_minor')
  int get amountMinor;

  @BuiltValueField(wireName: r'currency')
  String get currency;

  @BuiltValueField(wireName: r'expires_at')
  DateTime get expiresAt;

  @BuiltValueField(wireName: r'attempt')
  PaymentAttemptOutput? get attempt;

  @BuiltValueField(wireName: r'order_public_number')
  String? get orderPublicNumber;

  PaymentOutput._();

  factory PaymentOutput([void updates(PaymentOutputBuilder b)]) = _$PaymentOutput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(PaymentOutputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<PaymentOutput> get serializer => _$PaymentOutputSerializer();
}

class _$PaymentOutputSerializer implements PrimitiveSerializer<PaymentOutput> {
  @override
  final Iterable<Type> types = const [PaymentOutput, _$PaymentOutput];

  @override
  final String wireName = r'PaymentOutput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    PaymentOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'id';
    yield serializers.serialize(
      object.id,
      specifiedType: const FullType(String),
    );
    yield r'public_reference';
    yield serializers.serialize(
      object.publicReference,
      specifiedType: const FullType(String),
    );
    yield r'checkout_id';
    yield serializers.serialize(
      object.checkoutId,
      specifiedType: const FullType(String),
    );
    yield r'status';
    yield serializers.serialize(
      object.status,
      specifiedType: const FullType(String),
    );
    yield r'provider';
    yield serializers.serialize(
      object.provider,
      specifiedType: const FullType(String),
    );
    yield r'amount_minor';
    yield serializers.serialize(
      object.amountMinor,
      specifiedType: const FullType(int),
    );
    yield r'currency';
    yield serializers.serialize(
      object.currency,
      specifiedType: const FullType(String),
    );
    yield r'expires_at';
    yield serializers.serialize(
      object.expiresAt,
      specifiedType: const FullType(DateTime),
    );
    yield r'attempt';
    yield object.attempt == null ? null : serializers.serialize(
      object.attempt,
      specifiedType: const FullType.nullable(PaymentAttemptOutput),
    );
    yield r'order_public_number';
    yield object.orderPublicNumber == null ? null : serializers.serialize(
      object.orderPublicNumber,
      specifiedType: const FullType.nullable(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    PaymentOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required PaymentOutputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.id = valueDes;
          break;
        case r'public_reference':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.publicReference = valueDes;
          break;
        case r'checkout_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.checkoutId = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.status = valueDes;
          break;
        case r'provider':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.provider = valueDes;
          break;
        case r'amount_minor':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.amountMinor = valueDes;
          break;
        case r'currency':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.currency = valueDes;
          break;
        case r'expires_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.expiresAt = valueDes;
          break;
        case r'attempt':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(PaymentAttemptOutput),
          ) as PaymentAttemptOutput?;
          if (valueDes == null) continue;
          result.attempt.replace(valueDes);
          break;
        case r'order_public_number':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.orderPublicNumber = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  PaymentOutput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = PaymentOutputBuilder();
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
