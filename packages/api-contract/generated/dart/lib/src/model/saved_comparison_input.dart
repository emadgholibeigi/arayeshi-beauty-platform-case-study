//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'saved_comparison_input.g.dart';

/// SavedComparisonInput
///
/// Properties:
/// * [name]
/// * [products]
/// * [public]
@BuiltValue()
abstract class SavedComparisonInput implements Built<SavedComparisonInput, SavedComparisonInputBuilder> {
  @BuiltValueField(wireName: r'name')
  String get name;

  @BuiltValueField(wireName: r'products')
  BuiltList<String> get products;

  @BuiltValueField(wireName: r'public')
  bool? get public;

  SavedComparisonInput._();

  factory SavedComparisonInput([void updates(SavedComparisonInputBuilder b)]) = _$SavedComparisonInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SavedComparisonInputBuilder b) => b
      ..public = false;

  @BuiltValueSerializer(custom: true)
  static Serializer<SavedComparisonInput> get serializer => _$SavedComparisonInputSerializer();
}

class _$SavedComparisonInputSerializer implements PrimitiveSerializer<SavedComparisonInput> {
  @override
  final Iterable<Type> types = const [SavedComparisonInput, _$SavedComparisonInput];

  @override
  final String wireName = r'SavedComparisonInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    SavedComparisonInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'name';
    yield serializers.serialize(
      object.name,
      specifiedType: const FullType(String),
    );
    yield r'products';
    yield serializers.serialize(
      object.products,
      specifiedType: const FullType(BuiltList, [FullType(String)]),
    );
    if (object.public != null) {
      yield r'public';
      yield serializers.serialize(
        object.public,
        specifiedType: const FullType(bool),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    SavedComparisonInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required SavedComparisonInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.name = valueDes;
          break;
        case r'products':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(String)]),
          ) as BuiltList<String>;
          result.products.replace(valueDes);
          break;
        case r'public':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.public = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  SavedComparisonInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SavedComparisonInputBuilder();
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
