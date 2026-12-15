//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'consent_action.g.dart';

/// ConsentAction
///
/// Properties:
/// * [documentId]
@BuiltValue()
abstract class ConsentAction implements Built<ConsentAction, ConsentActionBuilder> {
  @BuiltValueField(wireName: r'document_id')
  int get documentId;

  ConsentAction._();

  factory ConsentAction([void updates(ConsentActionBuilder b)]) = _$ConsentAction;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ConsentActionBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ConsentAction> get serializer => _$ConsentActionSerializer();
}

class _$ConsentActionSerializer implements PrimitiveSerializer<ConsentAction> {
  @override
  final Iterable<Type> types = const [ConsentAction, _$ConsentAction];

  @override
  final String wireName = r'ConsentAction';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ConsentAction object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'document_id';
    yield serializers.serialize(
      object.documentId,
      specifiedType: const FullType(int),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    ConsentAction object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ConsentActionBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'document_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.documentId = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ConsentAction deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ConsentActionBuilder();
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
