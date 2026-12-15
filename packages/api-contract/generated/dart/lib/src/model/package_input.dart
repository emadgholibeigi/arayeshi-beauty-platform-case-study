//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/package_line_input.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'package_input.g.dart';

/// PackageInput
///
/// Properties:
/// * [lines]
/// * [weightGrams]
@BuiltValue()
abstract class PackageInput implements Built<PackageInput, PackageInputBuilder> {
  @BuiltValueField(wireName: r'lines')
  BuiltList<PackageLineInput> get lines;

  @BuiltValueField(wireName: r'weight_grams')
  int get weightGrams;

  PackageInput._();

  factory PackageInput([void updates(PackageInputBuilder b)]) = _$PackageInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(PackageInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<PackageInput> get serializer => _$PackageInputSerializer();
}

class _$PackageInputSerializer implements PrimitiveSerializer<PackageInput> {
  @override
  final Iterable<Type> types = const [PackageInput, _$PackageInput];

  @override
  final String wireName = r'PackageInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    PackageInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'lines';
    yield serializers.serialize(
      object.lines,
      specifiedType: const FullType(BuiltList, [FullType(PackageLineInput)]),
    );
    yield r'weight_grams';
    yield serializers.serialize(
      object.weightGrams,
      specifiedType: const FullType(int),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    PackageInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required PackageInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'lines':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(PackageLineInput)]),
          ) as BuiltList<PackageLineInput>;
          result.lines.replace(valueDes);
          break;
        case r'weight_grams':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.weightGrams = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  PackageInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = PackageInputBuilder();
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
