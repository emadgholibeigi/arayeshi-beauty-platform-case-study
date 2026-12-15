//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'compare_input.g.dart';

/// CompareInput
///
/// Properties:
/// * [products]
@BuiltValue()
abstract class CompareInput implements Built<CompareInput, CompareInputBuilder> {
  @BuiltValueField(wireName: r'products')
  BuiltList<String> get products;

  CompareInput._();

  factory CompareInput([void updates(CompareInputBuilder b)]) = _$CompareInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(CompareInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<CompareInput> get serializer => _$CompareInputSerializer();
}

class _$CompareInputSerializer implements PrimitiveSerializer<CompareInput> {
  @override
  final Iterable<Type> types = const [CompareInput, _$CompareInput];

  @override
  final String wireName = r'CompareInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    CompareInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'products';
    yield serializers.serialize(
      object.products,
      specifiedType: const FullType(BuiltList, [FullType(String)]),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    CompareInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required CompareInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'products':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(String)]),
          ) as BuiltList<String>;
          result.products.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  CompareInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = CompareInputBuilder();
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
