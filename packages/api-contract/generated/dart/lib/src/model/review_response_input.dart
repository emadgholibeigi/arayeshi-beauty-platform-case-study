//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'review_response_input.g.dart';

/// ReviewResponseInput
///
/// Properties:
/// * [sellerId]
/// * [body]
@BuiltValue()
abstract class ReviewResponseInput implements Built<ReviewResponseInput, ReviewResponseInputBuilder> {
  @BuiltValueField(wireName: r'seller_id')
  String get sellerId;

  @BuiltValueField(wireName: r'body')
  String get body;

  ReviewResponseInput._();

  factory ReviewResponseInput([void updates(ReviewResponseInputBuilder b)]) = _$ReviewResponseInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ReviewResponseInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ReviewResponseInput> get serializer => _$ReviewResponseInputSerializer();
}

class _$ReviewResponseInputSerializer implements PrimitiveSerializer<ReviewResponseInput> {
  @override
  final Iterable<Type> types = const [ReviewResponseInput, _$ReviewResponseInput];

  @override
  final String wireName = r'ReviewResponseInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ReviewResponseInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'seller_id';
    yield serializers.serialize(
      object.sellerId,
      specifiedType: const FullType(String),
    );
    yield r'body';
    yield serializers.serialize(
      object.body,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    ReviewResponseInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ReviewResponseInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'seller_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.sellerId = valueDes;
          break;
        case r'body':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.body = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ReviewResponseInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ReviewResponseInputBuilder();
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
