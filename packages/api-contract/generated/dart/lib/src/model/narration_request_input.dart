//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'narration_request_input.g.dart';

/// NarrationRequestInput
///
/// Properties:
/// * [productId]
/// * [productRevisionId]
/// * [locale]
/// * [voice]
/// * [tone]
/// * [targetDurationSeconds]
@BuiltValue()
abstract class NarrationRequestInput implements Built<NarrationRequestInput, NarrationRequestInputBuilder> {
  @BuiltValueField(wireName: r'product_id')
  String get productId;

  @BuiltValueField(wireName: r'product_revision_id')
  String get productRevisionId;

  @BuiltValueField(wireName: r'locale')
  String? get locale;

  @BuiltValueField(wireName: r'voice')
  String? get voice;

  @BuiltValueField(wireName: r'tone')
  String? get tone;

  @BuiltValueField(wireName: r'target_duration_seconds')
  int? get targetDurationSeconds;

  NarrationRequestInput._();

  factory NarrationRequestInput([void updates(NarrationRequestInputBuilder b)]) = _$NarrationRequestInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(NarrationRequestInputBuilder b) => b
      ..locale = 'fa-IR'
      ..voice = 'warm_fa'
      ..tone = 'warm_professional'
      ..targetDurationSeconds = 90;

  @BuiltValueSerializer(custom: true)
  static Serializer<NarrationRequestInput> get serializer => _$NarrationRequestInputSerializer();
}

class _$NarrationRequestInputSerializer implements PrimitiveSerializer<NarrationRequestInput> {
  @override
  final Iterable<Type> types = const [NarrationRequestInput, _$NarrationRequestInput];

  @override
  final String wireName = r'NarrationRequestInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    NarrationRequestInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'product_id';
    yield serializers.serialize(
      object.productId,
      specifiedType: const FullType(String),
    );
    yield r'product_revision_id';
    yield serializers.serialize(
      object.productRevisionId,
      specifiedType: const FullType(String),
    );
    if (object.locale != null) {
      yield r'locale';
      yield serializers.serialize(
        object.locale,
        specifiedType: const FullType(String),
      );
    }
    if (object.voice != null) {
      yield r'voice';
      yield serializers.serialize(
        object.voice,
        specifiedType: const FullType(String),
      );
    }
    if (object.tone != null) {
      yield r'tone';
      yield serializers.serialize(
        object.tone,
        specifiedType: const FullType(String),
      );
    }
    if (object.targetDurationSeconds != null) {
      yield r'target_duration_seconds';
      yield serializers.serialize(
        object.targetDurationSeconds,
        specifiedType: const FullType(int),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    NarrationRequestInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required NarrationRequestInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'product_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.productId = valueDes;
          break;
        case r'product_revision_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.productRevisionId = valueDes;
          break;
        case r'locale':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.locale = valueDes;
          break;
        case r'voice':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.voice = valueDes;
          break;
        case r'tone':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.tone = valueDes;
          break;
        case r'target_duration_seconds':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(int),
          ) as int?;
          if (valueDes == null) continue;
          result.targetDurationSeconds = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  NarrationRequestInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = NarrationRequestInputBuilder();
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
