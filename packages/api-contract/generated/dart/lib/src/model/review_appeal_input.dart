//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'review_appeal_input.g.dart';

/// ReviewAppealInput
///
/// Properties:
/// * [reason]
@BuiltValue()
abstract class ReviewAppealInput implements Built<ReviewAppealInput, ReviewAppealInputBuilder> {
  @BuiltValueField(wireName: r'reason')
  String get reason;

  ReviewAppealInput._();

  factory ReviewAppealInput([void updates(ReviewAppealInputBuilder b)]) = _$ReviewAppealInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ReviewAppealInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ReviewAppealInput> get serializer => _$ReviewAppealInputSerializer();
}

class _$ReviewAppealInputSerializer implements PrimitiveSerializer<ReviewAppealInput> {
  @override
  final Iterable<Type> types = const [ReviewAppealInput, _$ReviewAppealInput];

  @override
  final String wireName = r'ReviewAppealInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ReviewAppealInput object, {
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
    ReviewAppealInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ReviewAppealInputBuilder result,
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
  ReviewAppealInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ReviewAppealInputBuilder();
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
