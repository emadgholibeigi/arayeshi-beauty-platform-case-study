//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'gift_input.g.dart';

/// GiftInput
///
/// Properties:
/// * [wrapOptionId]
/// * [recipient]
/// * [message]
/// * [hidePrice]
@BuiltValue()
abstract class GiftInput implements Built<GiftInput, GiftInputBuilder> {
  @BuiltValueField(wireName: r'wrap_option_id')
  String? get wrapOptionId;

  @BuiltValueField(wireName: r'recipient')
  String? get recipient;

  @BuiltValueField(wireName: r'message')
  String? get message;

  @BuiltValueField(wireName: r'hide_price')
  bool? get hidePrice;

  GiftInput._();

  factory GiftInput([void updates(GiftInputBuilder b)]) = _$GiftInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(GiftInputBuilder b) => b
      ..hidePrice = true;

  @BuiltValueSerializer(custom: true)
  static Serializer<GiftInput> get serializer => _$GiftInputSerializer();
}

class _$GiftInputSerializer implements PrimitiveSerializer<GiftInput> {
  @override
  final Iterable<Type> types = const [GiftInput, _$GiftInput];

  @override
  final String wireName = r'GiftInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    GiftInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    if (object.wrapOptionId != null) {
      yield r'wrap_option_id';
      yield serializers.serialize(
        object.wrapOptionId,
        specifiedType: const FullType.nullable(String),
      );
    }
    if (object.recipient != null) {
      yield r'recipient';
      yield serializers.serialize(
        object.recipient,
        specifiedType: const FullType(String),
      );
    }
    if (object.message != null) {
      yield r'message';
      yield serializers.serialize(
        object.message,
        specifiedType: const FullType(String),
      );
    }
    if (object.hidePrice != null) {
      yield r'hide_price';
      yield serializers.serialize(
        object.hidePrice,
        specifiedType: const FullType(bool),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    GiftInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required GiftInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'wrap_option_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.wrapOptionId = valueDes;
          break;
        case r'recipient':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.recipient = valueDes;
          break;
        case r'message':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.message = valueDes;
          break;
        case r'hide_price':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.hidePrice = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  GiftInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = GiftInputBuilder();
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
