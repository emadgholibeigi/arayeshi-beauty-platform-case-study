//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'product_audio_publish_input.g.dart';

/// ProductAudioPublishInput
///
/// Properties:
/// * [scriptId]
/// * [provider]
/// * [modelId]
/// * [storageReference]
/// * [contentHash]
/// * [mimeType]
/// * [durationMs]
/// * [qualityReport]
/// * [publish]
@BuiltValue()
abstract class ProductAudioPublishInput implements Built<ProductAudioPublishInput, ProductAudioPublishInputBuilder> {
  @BuiltValueField(wireName: r'script_id')
  String get scriptId;

  @BuiltValueField(wireName: r'provider')
  String get provider;

  @BuiltValueField(wireName: r'model_id')
  String get modelId;

  @BuiltValueField(wireName: r'storage_reference')
  String get storageReference;

  @BuiltValueField(wireName: r'content_hash')
  String get contentHash;

  @BuiltValueField(wireName: r'mime_type')
  String? get mimeType;

  @BuiltValueField(wireName: r'duration_ms')
  int get durationMs;

  @BuiltValueField(wireName: r'quality_report')
  BuiltMap<String, JsonObject?> get qualityReport;

  @BuiltValueField(wireName: r'publish')
  bool? get publish;

  ProductAudioPublishInput._();

  factory ProductAudioPublishInput([void updates(ProductAudioPublishInputBuilder b)]) = _$ProductAudioPublishInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ProductAudioPublishInputBuilder b) => b
      ..mimeType = 'audio/mpeg'
      ..publish = false;

  @BuiltValueSerializer(custom: true)
  static Serializer<ProductAudioPublishInput> get serializer => _$ProductAudioPublishInputSerializer();
}

class _$ProductAudioPublishInputSerializer implements PrimitiveSerializer<ProductAudioPublishInput> {
  @override
  final Iterable<Type> types = const [ProductAudioPublishInput, _$ProductAudioPublishInput];

  @override
  final String wireName = r'ProductAudioPublishInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ProductAudioPublishInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'script_id';
    yield serializers.serialize(
      object.scriptId,
      specifiedType: const FullType(String),
    );
    yield r'provider';
    yield serializers.serialize(
      object.provider,
      specifiedType: const FullType(String),
    );
    yield r'model_id';
    yield serializers.serialize(
      object.modelId,
      specifiedType: const FullType(String),
    );
    yield r'storage_reference';
    yield serializers.serialize(
      object.storageReference,
      specifiedType: const FullType(String),
    );
    yield r'content_hash';
    yield serializers.serialize(
      object.contentHash,
      specifiedType: const FullType(String),
    );
    if (object.mimeType != null) {
      yield r'mime_type';
      yield serializers.serialize(
        object.mimeType,
        specifiedType: const FullType(String),
      );
    }
    yield r'duration_ms';
    yield serializers.serialize(
      object.durationMs,
      specifiedType: const FullType(int),
    );
    yield r'quality_report';
    yield serializers.serialize(
      object.qualityReport,
      specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
    );
    if (object.publish != null) {
      yield r'publish';
      yield serializers.serialize(
        object.publish,
        specifiedType: const FullType(bool),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    ProductAudioPublishInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ProductAudioPublishInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'script_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.scriptId = valueDes;
          break;
        case r'provider':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.provider = valueDes;
          break;
        case r'model_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.modelId = valueDes;
          break;
        case r'storage_reference':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.storageReference = valueDes;
          break;
        case r'content_hash':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.contentHash = valueDes;
          break;
        case r'mime_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.mimeType = valueDes;
          break;
        case r'duration_ms':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.durationMs = valueDes;
          break;
        case r'quality_report':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>;
          result.qualityReport.replace(valueDes);
          break;
        case r'publish':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.publish = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ProductAudioPublishInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ProductAudioPublishInputBuilder();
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
