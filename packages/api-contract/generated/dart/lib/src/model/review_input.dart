//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'review_input.g.dart';

/// ReviewInput
///
/// Properties:
/// * [approve]
/// * [note]
@BuiltValue()
abstract class ReviewInput implements Built<ReviewInput, ReviewInputBuilder> {
  @BuiltValueField(wireName: r'approve')
  bool get approve;

  @BuiltValueField(wireName: r'note')
  String get note;

  ReviewInput._();

  factory ReviewInput([void updates(ReviewInputBuilder b)]) = _$ReviewInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ReviewInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ReviewInput> get serializer => _$ReviewInputSerializer();
}

class _$ReviewInputSerializer implements PrimitiveSerializer<ReviewInput> {
  @override
  final Iterable<Type> types = const [ReviewInput, _$ReviewInput];

  @override
  final String wireName = r'ReviewInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ReviewInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'approve';
    yield serializers.serialize(
      object.approve,
      specifiedType: const FullType(bool),
    );
    yield r'note';
    yield serializers.serialize(
      object.note,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    ReviewInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ReviewInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'approve':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(bool),
          ) as bool;
          result.approve = valueDes;
          break;
        case r'note':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.note = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ReviewInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ReviewInputBuilder();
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
