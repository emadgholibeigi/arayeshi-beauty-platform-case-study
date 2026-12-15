//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'saved_look_input.g.dart';

/// SavedLookInput
///
/// Properties:
/// * [skuId]
/// * [title]
@BuiltValue()
abstract class SavedLookInput implements Built<SavedLookInput, SavedLookInputBuilder> {
  @BuiltValueField(wireName: r'sku_id')
  String get skuId;

  @BuiltValueField(wireName: r'title')
  String get title;

  SavedLookInput._();

  factory SavedLookInput([void updates(SavedLookInputBuilder b)]) = _$SavedLookInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SavedLookInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<SavedLookInput> get serializer => _$SavedLookInputSerializer();
}

class _$SavedLookInputSerializer implements PrimitiveSerializer<SavedLookInput> {
  @override
  final Iterable<Type> types = const [SavedLookInput, _$SavedLookInput];

  @override
  final String wireName = r'SavedLookInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    SavedLookInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'sku_id';
    yield serializers.serialize(
      object.skuId,
      specifiedType: const FullType(String),
    );
    yield r'title';
    yield serializers.serialize(
      object.title,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    SavedLookInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required SavedLookInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'sku_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.skuId = valueDes;
          break;
        case r'title':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.title = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  SavedLookInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SavedLookInputBuilder();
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
