//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'payment_attempt_output.g.dart';

/// PaymentAttemptOutput
///
/// Properties:
/// * [providerReference]
/// * [status]
/// * [redirectUrl]
@BuiltValue()
abstract class PaymentAttemptOutput implements Built<PaymentAttemptOutput, PaymentAttemptOutputBuilder> {
  @BuiltValueField(wireName: r'provider_reference')
  String get providerReference;

  @BuiltValueField(wireName: r'status')
  String get status;

  @BuiltValueField(wireName: r'redirect_url')
  String? get redirectUrl;

  PaymentAttemptOutput._();

  factory PaymentAttemptOutput([void updates(PaymentAttemptOutputBuilder b)]) = _$PaymentAttemptOutput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(PaymentAttemptOutputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<PaymentAttemptOutput> get serializer => _$PaymentAttemptOutputSerializer();
}

class _$PaymentAttemptOutputSerializer implements PrimitiveSerializer<PaymentAttemptOutput> {
  @override
  final Iterable<Type> types = const [PaymentAttemptOutput, _$PaymentAttemptOutput];

  @override
  final String wireName = r'PaymentAttemptOutput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    PaymentAttemptOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'provider_reference';
    yield serializers.serialize(
      object.providerReference,
      specifiedType: const FullType(String),
    );
    yield r'status';
    yield serializers.serialize(
      object.status,
      specifiedType: const FullType(String),
    );
    yield r'redirect_url';
    yield object.redirectUrl == null ? null : serializers.serialize(
      object.redirectUrl,
      specifiedType: const FullType.nullable(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    PaymentAttemptOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required PaymentAttemptOutputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'provider_reference':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.providerReference = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.status = valueDes;
          break;
        case r'redirect_url':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.redirectUrl = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  PaymentAttemptOutput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = PaymentAttemptOutputBuilder();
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
