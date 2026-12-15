//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'review_action.g.dart';

/// ReviewAction
///
/// Properties:
/// * [approve]
/// * [note]
@BuiltValue()
abstract class ReviewAction implements Built<ReviewAction, ReviewActionBuilder> {
  @BuiltValueField(wireName: r'approve')
  bool get approve;

  @BuiltValueField(wireName: r'note')
  String get note;

  ReviewAction._();

  factory ReviewAction([void updates(ReviewActionBuilder b)]) = _$ReviewAction;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ReviewActionBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ReviewAction> get serializer => _$ReviewActionSerializer();
}

class _$ReviewActionSerializer implements PrimitiveSerializer<ReviewAction> {
  @override
  final Iterable<Type> types = const [ReviewAction, _$ReviewAction];

  @override
  final String wireName = r'ReviewAction';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ReviewAction object, {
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
    ReviewAction object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ReviewActionBuilder result,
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
  ReviewAction deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ReviewActionBuilder();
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
