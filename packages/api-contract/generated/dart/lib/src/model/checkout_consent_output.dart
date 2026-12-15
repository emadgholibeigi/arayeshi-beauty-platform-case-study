//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'checkout_consent_output.g.dart';

/// CheckoutConsentOutput
///
/// Properties:
/// * [purpose]
/// * [documentVersion]
/// * [contentHash]
/// * [grantedAt]
@BuiltValue()
abstract class CheckoutConsentOutput implements Built<CheckoutConsentOutput, CheckoutConsentOutputBuilder> {
  @BuiltValueField(wireName: r'purpose')
  String get purpose;

  @BuiltValueField(wireName: r'document_version')
  String get documentVersion;

  @BuiltValueField(wireName: r'content_hash')
  String get contentHash;

  @BuiltValueField(wireName: r'granted_at')
  DateTime get grantedAt;

  CheckoutConsentOutput._();

  factory CheckoutConsentOutput([void updates(CheckoutConsentOutputBuilder b)]) = _$CheckoutConsentOutput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(CheckoutConsentOutputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<CheckoutConsentOutput> get serializer => _$CheckoutConsentOutputSerializer();
}

class _$CheckoutConsentOutputSerializer implements PrimitiveSerializer<CheckoutConsentOutput> {
  @override
  final Iterable<Type> types = const [CheckoutConsentOutput, _$CheckoutConsentOutput];

  @override
  final String wireName = r'CheckoutConsentOutput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    CheckoutConsentOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'purpose';
    yield serializers.serialize(
      object.purpose,
      specifiedType: const FullType(String),
    );
    yield r'document_version';
    yield serializers.serialize(
      object.documentVersion,
      specifiedType: const FullType(String),
    );
    yield r'content_hash';
    yield serializers.serialize(
      object.contentHash,
      specifiedType: const FullType(String),
    );
    yield r'granted_at';
    yield serializers.serialize(
      object.grantedAt,
      specifiedType: const FullType(DateTime),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    CheckoutConsentOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required CheckoutConsentOutputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'purpose':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.purpose = valueDes;
          break;
        case r'document_version':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.documentVersion = valueDes;
          break;
        case r'content_hash':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.contentHash = valueDes;
          break;
        case r'granted_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.grantedAt = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  CheckoutConsentOutput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = CheckoutConsentOutputBuilder();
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
