//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'identify_input.g.dart';

/// IdentifyInput
///
/// Properties:
/// * [barcode]
/// * [ocrText]
@BuiltValue()
abstract class IdentifyInput implements Built<IdentifyInput, IdentifyInputBuilder> {
  @BuiltValueField(wireName: r'barcode')
  String? get barcode;

  @BuiltValueField(wireName: r'ocr_text')
  String? get ocrText;

  IdentifyInput._();

  factory IdentifyInput([void updates(IdentifyInputBuilder b)]) = _$IdentifyInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(IdentifyInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<IdentifyInput> get serializer => _$IdentifyInputSerializer();
}

class _$IdentifyInputSerializer implements PrimitiveSerializer<IdentifyInput> {
  @override
  final Iterable<Type> types = const [IdentifyInput, _$IdentifyInput];

  @override
  final String wireName = r'IdentifyInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    IdentifyInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    if (object.barcode != null) {
      yield r'barcode';
      yield serializers.serialize(
        object.barcode,
        specifiedType: const FullType(String),
      );
    }
    if (object.ocrText != null) {
      yield r'ocr_text';
      yield serializers.serialize(
        object.ocrText,
        specifiedType: const FullType(String),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    IdentifyInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required IdentifyInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'barcode':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.barcode = valueDes;
          break;
        case r'ocr_text':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.ocrText = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  IdentifyInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = IdentifyInputBuilder();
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
