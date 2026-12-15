//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'saved_for_later_input.g.dart';

/// SavedForLaterInput
///
/// Properties:
/// * [offerId]
/// * [quantity]
@BuiltValue()
abstract class SavedForLaterInput implements Built<SavedForLaterInput, SavedForLaterInputBuilder> {
  @BuiltValueField(wireName: r'offer_id')
  String get offerId;

  @BuiltValueField(wireName: r'quantity')
  int? get quantity;

  SavedForLaterInput._();

  factory SavedForLaterInput([void updates(SavedForLaterInputBuilder b)]) = _$SavedForLaterInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SavedForLaterInputBuilder b) => b
      ..quantity = 1;

  @BuiltValueSerializer(custom: true)
  static Serializer<SavedForLaterInput> get serializer => _$SavedForLaterInputSerializer();
}

class _$SavedForLaterInputSerializer implements PrimitiveSerializer<SavedForLaterInput> {
  @override
  final Iterable<Type> types = const [SavedForLaterInput, _$SavedForLaterInput];

  @override
  final String wireName = r'SavedForLaterInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    SavedForLaterInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'offer_id';
    yield serializers.serialize(
      object.offerId,
      specifiedType: const FullType(String),
    );
    if (object.quantity != null) {
      yield r'quantity';
      yield serializers.serialize(
        object.quantity,
        specifiedType: const FullType(int),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    SavedForLaterInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required SavedForLaterInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'offer_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.offerId = valueDes;
          break;
        case r'quantity':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(int),
          ) as int?;
          if (valueDes == null) continue;
          result.quantity = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  SavedForLaterInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SavedForLaterInputBuilder();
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
