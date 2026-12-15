//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'revalidation.g.dart';

/// Revalidation
///
/// Properties:
/// * [note]
@BuiltValue()
abstract class Revalidation implements Built<Revalidation, RevalidationBuilder> {
  @BuiltValueField(wireName: r'note')
  String get note;

  Revalidation._();

  factory Revalidation([void updates(RevalidationBuilder b)]) = _$Revalidation;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(RevalidationBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<Revalidation> get serializer => _$RevalidationSerializer();
}

class _$RevalidationSerializer implements PrimitiveSerializer<Revalidation> {
  @override
  final Iterable<Type> types = const [Revalidation, _$Revalidation];

  @override
  final String wireName = r'Revalidation';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    Revalidation object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'note';
    yield serializers.serialize(
      object.note,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    Revalidation object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required RevalidationBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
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
  Revalidation deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = RevalidationBuilder();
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
