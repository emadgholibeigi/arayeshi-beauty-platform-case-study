//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/visual_session_input_mode_enum.dart';
import 'package:arayeshi_api/src/model/processing_mode_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'visual_session_input.g.dart';

/// VisualSessionInput
///
/// Properties:
/// * [mode]
/// * [processingMode]
/// * [consentId]
/// * [retainAsset]
@BuiltValue()
abstract class VisualSessionInput implements Built<VisualSessionInput, VisualSessionInputBuilder> {
  @BuiltValueField(wireName: r'mode')
  VisualSessionInputModeEnum get mode;
  // enum modeEnum {  try_on,  shade_match,  barcode,  ocr,  visual_search,  skin_guidance,  };

  @BuiltValueField(wireName: r'processing_mode')
  ProcessingModeEnum? get processingMode;
  // enum processingModeEnum {  on_device,  cloud,  };

  @BuiltValueField(wireName: r'consent_id')
  String? get consentId;

  @BuiltValueField(wireName: r'retain_asset')
  bool? get retainAsset;

  VisualSessionInput._();

  factory VisualSessionInput([void updates(VisualSessionInputBuilder b)]) = _$VisualSessionInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(VisualSessionInputBuilder b) => b
      ..processingMode = ProcessingModeEnum.onDevice
      ..retainAsset = false;

  @BuiltValueSerializer(custom: true)
  static Serializer<VisualSessionInput> get serializer => _$VisualSessionInputSerializer();
}

class _$VisualSessionInputSerializer implements PrimitiveSerializer<VisualSessionInput> {
  @override
  final Iterable<Type> types = const [VisualSessionInput, _$VisualSessionInput];

  @override
  final String wireName = r'VisualSessionInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    VisualSessionInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'mode';
    yield serializers.serialize(
      object.mode,
      specifiedType: const FullType(VisualSessionInputModeEnum),
    );
    if (object.processingMode != null) {
      yield r'processing_mode';
      yield serializers.serialize(
        object.processingMode,
        specifiedType: const FullType(ProcessingModeEnum),
      );
    }
    if (object.consentId != null) {
      yield r'consent_id';
      yield serializers.serialize(
        object.consentId,
        specifiedType: const FullType.nullable(String),
      );
    }
    if (object.retainAsset != null) {
      yield r'retain_asset';
      yield serializers.serialize(
        object.retainAsset,
        specifiedType: const FullType(bool),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    VisualSessionInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required VisualSessionInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'mode':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(VisualSessionInputModeEnum),
          ) as VisualSessionInputModeEnum;
          result.mode = valueDes;
          break;
        case r'processing_mode':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(ProcessingModeEnum),
          ) as ProcessingModeEnum?;
          if (valueDes == null) continue;
          result.processingMode = valueDes;
          break;
        case r'consent_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.consentId = valueDes;
          break;
        case r'retain_asset':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.retainAsset = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  VisualSessionInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = VisualSessionInputBuilder();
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
