//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/ai_provider_input_kind_enum.dart';
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/data_classification_limit_enum.dart';
import 'package:arayeshi_api/src/model/ai_provider_input_base_url.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'ai_provider_input.g.dart';

/// AIProviderInput
///
/// Properties:
/// * [code]
/// * [kind]
/// * [displayName]
/// * [baseUrl]
/// * [credentialReference]
/// * [enabled]
/// * [priority]
/// * [dataClassificationLimit]
/// * [settings]
@BuiltValue()
abstract class AIProviderInput implements Built<AIProviderInput, AIProviderInputBuilder> {
  @BuiltValueField(wireName: r'code')
  String get code;

  @BuiltValueField(wireName: r'kind')
  AIProviderInputKindEnum get kind;
  // enum kindEnum {  openai,  deepseek,  self_hosted,  sandbox,  };

  @BuiltValueField(wireName: r'display_name')
  String get displayName;

  @BuiltValueField(wireName: r'base_url')
  AIProviderInputBaseUrl? get baseUrl;

  @BuiltValueField(wireName: r'credential_reference')
  String? get credentialReference;

  @BuiltValueField(wireName: r'enabled')
  bool? get enabled;

  @BuiltValueField(wireName: r'priority')
  int? get priority;

  @BuiltValueField(wireName: r'data_classification_limit')
  DataClassificationLimitEnum? get dataClassificationLimit;
  // enum dataClassificationLimitEnum {  public,  internal,  sensitive,  };

  @BuiltValueField(wireName: r'settings')
  BuiltMap<String, JsonObject?>? get settings;

  AIProviderInput._();

  factory AIProviderInput([void updates(AIProviderInputBuilder b)]) = _$AIProviderInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(AIProviderInputBuilder b) => b
      ..enabled = false
      ..priority = 100
      ..dataClassificationLimit = DataClassificationLimitEnum.public;

  @BuiltValueSerializer(custom: true)
  static Serializer<AIProviderInput> get serializer => _$AIProviderInputSerializer();
}

class _$AIProviderInputSerializer implements PrimitiveSerializer<AIProviderInput> {
  @override
  final Iterable<Type> types = const [AIProviderInput, _$AIProviderInput];

  @override
  final String wireName = r'AIProviderInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    AIProviderInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'code';
    yield serializers.serialize(
      object.code,
      specifiedType: const FullType(String),
    );
    yield r'kind';
    yield serializers.serialize(
      object.kind,
      specifiedType: const FullType(AIProviderInputKindEnum),
    );
    yield r'display_name';
    yield serializers.serialize(
      object.displayName,
      specifiedType: const FullType(String),
    );
    if (object.baseUrl != null) {
      yield r'base_url';
      yield serializers.serialize(
        object.baseUrl,
        specifiedType: const FullType(AIProviderInputBaseUrl),
      );
    }
    if (object.credentialReference != null) {
      yield r'credential_reference';
      yield serializers.serialize(
        object.credentialReference,
        specifiedType: const FullType(String),
      );
    }
    if (object.enabled != null) {
      yield r'enabled';
      yield serializers.serialize(
        object.enabled,
        specifiedType: const FullType(bool),
      );
    }
    if (object.priority != null) {
      yield r'priority';
      yield serializers.serialize(
        object.priority,
        specifiedType: const FullType(int),
      );
    }
    if (object.dataClassificationLimit != null) {
      yield r'data_classification_limit';
      yield serializers.serialize(
        object.dataClassificationLimit,
        specifiedType: const FullType(DataClassificationLimitEnum),
      );
    }
    if (object.settings != null) {
      yield r'settings';
      yield serializers.serialize(
        object.settings,
        specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    AIProviderInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required AIProviderInputBuilder result,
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
        case r'kind':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(AIProviderInputKindEnum),
          ) as AIProviderInputKindEnum;
          result.kind = valueDes;
          break;
        case r'display_name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.displayName = valueDes;
          break;
        case r'base_url':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(AIProviderInputBaseUrl),
          ) as AIProviderInputBaseUrl?;
          if (valueDes == null) continue;
          result.baseUrl.replace(valueDes);
          break;
        case r'credential_reference':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.credentialReference = valueDes;
          break;
        case r'enabled':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.enabled = valueDes;
          break;
        case r'priority':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(int),
          ) as int?;
          if (valueDes == null) continue;
          result.priority = valueDes;
          break;
        case r'data_classification_limit':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DataClassificationLimitEnum),
          ) as DataClassificationLimitEnum?;
          if (valueDes == null) continue;
          result.dataClassificationLimit = valueDes;
          break;
        case r'settings':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>?;
          if (valueDes == null) continue;
          result.settings.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  AIProviderInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = AIProviderInputBuilder();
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
