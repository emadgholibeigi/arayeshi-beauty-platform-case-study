//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'visual_match_input.g.dart';

/// VisualMatchInput
///
/// Properties:
/// * [skuId]
/// * [confidence]
/// * [evidence]
@BuiltValue()
abstract class VisualMatchInput implements Built<VisualMatchInput, VisualMatchInputBuilder> {
  @BuiltValueField(wireName: r'sku_id')
  String get skuId;

  @BuiltValueField(wireName: r'confidence')
  double get confidence;

  @BuiltValueField(wireName: r'evidence')
  BuiltMap<String, JsonObject?>? get evidence;

  VisualMatchInput._();

  factory VisualMatchInput([void updates(VisualMatchInputBuilder b)]) = _$VisualMatchInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(VisualMatchInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<VisualMatchInput> get serializer => _$VisualMatchInputSerializer();
}

class _$VisualMatchInputSerializer implements PrimitiveSerializer<VisualMatchInput> {
  @override
  final Iterable<Type> types = const [VisualMatchInput, _$VisualMatchInput];

  @override
  final String wireName = r'VisualMatchInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    VisualMatchInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'sku_id';
    yield serializers.serialize(
      object.skuId,
      specifiedType: const FullType(String),
    );
    yield r'confidence';
    yield serializers.serialize(
      object.confidence,
      specifiedType: const FullType(double),
    );
    if (object.evidence != null) {
      yield r'evidence';
      yield serializers.serialize(
        object.evidence,
        specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    VisualMatchInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required VisualMatchInputBuilder result,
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
        case r'confidence':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(double),
          ) as double;
          result.confidence = valueDes;
          break;
        case r'evidence':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>?;
          if (valueDes == null) continue;
          result.evidence.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  VisualMatchInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = VisualMatchInputBuilder();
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
