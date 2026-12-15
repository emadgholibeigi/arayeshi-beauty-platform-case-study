//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'generic_output.g.dart';

/// GenericOutput
///
/// Properties:
/// * [data]
@BuiltValue()
abstract class GenericOutput implements Built<GenericOutput, GenericOutputBuilder> {
  @BuiltValueField(wireName: r'data')
  BuiltMap<String, JsonObject?>? get data;

  GenericOutput._();

  factory GenericOutput([void updates(GenericOutputBuilder b)]) = _$GenericOutput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(GenericOutputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<GenericOutput> get serializer => _$GenericOutputSerializer();
}

class _$GenericOutputSerializer implements PrimitiveSerializer<GenericOutput> {
  @override
  final Iterable<Type> types = const [GenericOutput, _$GenericOutput];

  @override
  final String wireName = r'GenericOutput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    GenericOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    if (object.data != null) {
      yield r'data';
      yield serializers.serialize(
        object.data,
        specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    GenericOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required GenericOutputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'data':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>?;
          if (valueDes == null) continue;
          result.data.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  GenericOutput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = GenericOutputBuilder();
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
