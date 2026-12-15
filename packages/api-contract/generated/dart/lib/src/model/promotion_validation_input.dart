//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'promotion_validation_input.g.dart';

/// PromotionValidationInput
///
/// Properties:
/// * [code]
/// * [subtotalMinor]
@BuiltValue()
abstract class PromotionValidationInput implements Built<PromotionValidationInput, PromotionValidationInputBuilder> {
  @BuiltValueField(wireName: r'code')
  String get code;

  @BuiltValueField(wireName: r'subtotal_minor')
  int get subtotalMinor;

  PromotionValidationInput._();

  factory PromotionValidationInput([void updates(PromotionValidationInputBuilder b)]) = _$PromotionValidationInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(PromotionValidationInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<PromotionValidationInput> get serializer => _$PromotionValidationInputSerializer();
}

class _$PromotionValidationInputSerializer implements PrimitiveSerializer<PromotionValidationInput> {
  @override
  final Iterable<Type> types = const [PromotionValidationInput, _$PromotionValidationInput];

  @override
  final String wireName = r'PromotionValidationInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    PromotionValidationInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'code';
    yield serializers.serialize(
      object.code,
      specifiedType: const FullType(String),
    );
    yield r'subtotal_minor';
    yield serializers.serialize(
      object.subtotalMinor,
      specifiedType: const FullType(int),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    PromotionValidationInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required PromotionValidationInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.code = valueDes;
          break;
        case r'subtotal_minor':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.subtotalMinor = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  PromotionValidationInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = PromotionValidationInputBuilder();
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
