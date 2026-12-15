//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'narration_script_input.g.dart';

/// NarrationScriptInput
///
/// Properties:
/// * [script]
/// * [transcript]
/// * [pronunciationGuide]
/// * [citations]
/// * [generatedByModel]
/// * [approve]
@BuiltValue()
abstract class NarrationScriptInput implements Built<NarrationScriptInput, NarrationScriptInputBuilder> {
  @BuiltValueField(wireName: r'script')
  String get script;

  @BuiltValueField(wireName: r'transcript')
  String get transcript;

  @BuiltValueField(wireName: r'pronunciation_guide')
  BuiltMap<String, JsonObject?>? get pronunciationGuide;

  @BuiltValueField(wireName: r'citations')
  BuiltList<BuiltMap<String, JsonObject?>> get citations;

  @BuiltValueField(wireName: r'generated_by_model')
  String get generatedByModel;

  @BuiltValueField(wireName: r'approve')
  bool? get approve;

  NarrationScriptInput._();

  factory NarrationScriptInput([void updates(NarrationScriptInputBuilder b)]) = _$NarrationScriptInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(NarrationScriptInputBuilder b) => b
      ..approve = false;

  @BuiltValueSerializer(custom: true)
  static Serializer<NarrationScriptInput> get serializer => _$NarrationScriptInputSerializer();
}

class _$NarrationScriptInputSerializer implements PrimitiveSerializer<NarrationScriptInput> {
  @override
  final Iterable<Type> types = const [NarrationScriptInput, _$NarrationScriptInput];

  @override
  final String wireName = r'NarrationScriptInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    NarrationScriptInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'script';
    yield serializers.serialize(
      object.script,
      specifiedType: const FullType(String),
    );
    yield r'transcript';
    yield serializers.serialize(
      object.transcript,
      specifiedType: const FullType(String),
    );
    if (object.pronunciationGuide != null) {
      yield r'pronunciation_guide';
      yield serializers.serialize(
        object.pronunciationGuide,
        specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
      );
    }
    yield r'citations';
    yield serializers.serialize(
      object.citations,
      specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
    );
    yield r'generated_by_model';
    yield serializers.serialize(
      object.generatedByModel,
      specifiedType: const FullType(String),
    );
    if (object.approve != null) {
      yield r'approve';
      yield serializers.serialize(
        object.approve,
        specifiedType: const FullType(bool),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    NarrationScriptInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required NarrationScriptInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'script':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.script = valueDes;
          break;
        case r'transcript':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.transcript = valueDes;
          break;
        case r'pronunciation_guide':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>?;
          if (valueDes == null) continue;
          result.pronunciationGuide.replace(valueDes);
          break;
        case r'citations':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
          ) as BuiltList<BuiltMap<String, JsonObject?>>;
          result.citations.replace(valueDes);
          break;
        case r'generated_by_model':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.generatedByModel = valueDes;
          break;
        case r'approve':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.approve = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  NarrationScriptInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = NarrationScriptInputBuilder();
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
