//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/inspection_item.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'inspection_input.g.dart';

/// InspectionInput
///
/// Properties:
/// * [outcomes]
/// * [note]
@BuiltValue()
abstract class InspectionInput implements Built<InspectionInput, InspectionInputBuilder> {
  @BuiltValueField(wireName: r'outcomes')
  BuiltList<InspectionItem> get outcomes;

  @BuiltValueField(wireName: r'note')
  String get note;

  InspectionInput._();

  factory InspectionInput([void updates(InspectionInputBuilder b)]) = _$InspectionInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(InspectionInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<InspectionInput> get serializer => _$InspectionInputSerializer();
}

class _$InspectionInputSerializer implements PrimitiveSerializer<InspectionInput> {
  @override
  final Iterable<Type> types = const [InspectionInput, _$InspectionInput];

  @override
  final String wireName = r'InspectionInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    InspectionInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'outcomes';
    yield serializers.serialize(
      object.outcomes,
      specifiedType: const FullType(BuiltList, [FullType(InspectionItem)]),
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
    InspectionInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required InspectionInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'outcomes':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(InspectionItem)]),
          ) as BuiltList<InspectionItem>;
          result.outcomes.replace(valueDes);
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
  InspectionInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = InspectionInputBuilder();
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
