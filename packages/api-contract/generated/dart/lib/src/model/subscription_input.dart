//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'subscription_input.g.dart';

/// SubscriptionInput
///
/// Properties:
/// * [planId]
@BuiltValue()
abstract class SubscriptionInput implements Built<SubscriptionInput, SubscriptionInputBuilder> {
  @BuiltValueField(wireName: r'plan_id')
  String get planId;

  SubscriptionInput._();

  factory SubscriptionInput([void updates(SubscriptionInputBuilder b)]) = _$SubscriptionInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SubscriptionInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<SubscriptionInput> get serializer => _$SubscriptionInputSerializer();
}

class _$SubscriptionInputSerializer implements PrimitiveSerializer<SubscriptionInput> {
  @override
  final Iterable<Type> types = const [SubscriptionInput, _$SubscriptionInput];

  @override
  final String wireName = r'SubscriptionInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    SubscriptionInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'plan_id';
    yield serializers.serialize(
      object.planId,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    SubscriptionInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required SubscriptionInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'plan_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.planId = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  SubscriptionInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SubscriptionInputBuilder();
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
