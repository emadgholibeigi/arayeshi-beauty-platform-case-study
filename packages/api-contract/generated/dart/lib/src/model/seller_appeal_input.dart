//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'seller_appeal_input.g.dart';

/// SellerAppealInput
///
/// Properties:
/// * [reason]
/// * [sellerId]
@BuiltValue()
abstract class SellerAppealInput implements Built<SellerAppealInput, SellerAppealInputBuilder> {
  @BuiltValueField(wireName: r'reason')
  String get reason;

  @BuiltValueField(wireName: r'seller_id')
  String get sellerId;

  SellerAppealInput._();

  factory SellerAppealInput([void updates(SellerAppealInputBuilder b)]) = _$SellerAppealInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SellerAppealInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<SellerAppealInput> get serializer => _$SellerAppealInputSerializer();
}

class _$SellerAppealInputSerializer implements PrimitiveSerializer<SellerAppealInput> {
  @override
  final Iterable<Type> types = const [SellerAppealInput, _$SellerAppealInput];

  @override
  final String wireName = r'SellerAppealInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    SellerAppealInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'reason';
    yield serializers.serialize(
      object.reason,
      specifiedType: const FullType(String),
    );
    yield r'seller_id';
    yield serializers.serialize(
      object.sellerId,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    SellerAppealInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required SellerAppealInputBuilder result,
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
        case r'seller_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.sellerId = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  SellerAppealInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SellerAppealInputBuilder();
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
