//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/code_enum.dart';
import 'package:built_collection/built_collection.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'payment_provider_config_input.g.dart';

/// PaymentProviderConfigInput
///
/// Properties:
/// * [code]
/// * [displayName]
/// * [enabled]
/// * [sandbox]
/// * [credentialReference]
/// * [publicSettings]
/// * [supportedMethods]
@BuiltValue()
abstract class PaymentProviderConfigInput implements Built<PaymentProviderConfigInput, PaymentProviderConfigInputBuilder> {
  @BuiltValueField(wireName: r'code')
  CodeEnum get code;
  // enum codeEnum {  sandbox,  zarinpal,  cash_on_delivery,  };

  @BuiltValueField(wireName: r'display_name')
  String get displayName;

  @BuiltValueField(wireName: r'enabled')
  bool? get enabled;

  @BuiltValueField(wireName: r'sandbox')
  bool? get sandbox;

  @BuiltValueField(wireName: r'credential_reference')
  String? get credentialReference;

  @BuiltValueField(wireName: r'public_settings')
  BuiltMap<String, JsonObject?>? get publicSettings;

  @BuiltValueField(wireName: r'supported_methods')
  BuiltList<String>? get supportedMethods;

  PaymentProviderConfigInput._();

  factory PaymentProviderConfigInput([void updates(PaymentProviderConfigInputBuilder b)]) = _$PaymentProviderConfigInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(PaymentProviderConfigInputBuilder b) => b
      ..enabled = false
      ..sandbox = true;

  @BuiltValueSerializer(custom: true)
  static Serializer<PaymentProviderConfigInput> get serializer => _$PaymentProviderConfigInputSerializer();
}

class _$PaymentProviderConfigInputSerializer implements PrimitiveSerializer<PaymentProviderConfigInput> {
  @override
  final Iterable<Type> types = const [PaymentProviderConfigInput, _$PaymentProviderConfigInput];

  @override
  final String wireName = r'PaymentProviderConfigInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    PaymentProviderConfigInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'code';
    yield serializers.serialize(
      object.code,
      specifiedType: const FullType(CodeEnum),
    );
    yield r'display_name';
    yield serializers.serialize(
      object.displayName,
      specifiedType: const FullType(String),
    );
    if (object.enabled != null) {
      yield r'enabled';
      yield serializers.serialize(
        object.enabled,
        specifiedType: const FullType(bool),
      );
    }
    if (object.sandbox != null) {
      yield r'sandbox';
      yield serializers.serialize(
        object.sandbox,
        specifiedType: const FullType(bool),
      );
    }
    if (object.credentialReference != null) {
      yield r'credential_reference';
      yield serializers.serialize(
        object.credentialReference,
        specifiedType: const FullType(String),
      );
    }
    if (object.publicSettings != null) {
      yield r'public_settings';
      yield serializers.serialize(
        object.publicSettings,
        specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
      );
    }
    if (object.supportedMethods != null) {
      yield r'supported_methods';
      yield serializers.serialize(
        object.supportedMethods,
        specifiedType: const FullType(BuiltList, [FullType(String)]),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    PaymentProviderConfigInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required PaymentProviderConfigInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(CodeEnum),
          ) as CodeEnum;
          result.code = valueDes;
          break;
        case r'display_name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.displayName = valueDes;
          break;
        case r'enabled':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.enabled = valueDes;
          break;
        case r'sandbox':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.sandbox = valueDes;
          break;
        case r'credential_reference':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.credentialReference = valueDes;
          break;
        case r'public_settings':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>?;
          if (valueDes == null) continue;
          result.publicSettings.replace(valueDes);
          break;
        case r'supported_methods':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BuiltList, [FullType(String)]),
          ) as BuiltList<String>?;
          if (valueDes == null) continue;
          result.supportedMethods.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  PaymentProviderConfigInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = PaymentProviderConfigInputBuilder();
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
