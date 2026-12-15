//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'waitlist_input.g.dart';

/// WaitlistInput
///
/// Properties:
/// * [skuId]
/// * [market]
/// * [consentId]
@BuiltValue()
abstract class WaitlistInput implements Built<WaitlistInput, WaitlistInputBuilder> {
  @BuiltValueField(wireName: r'sku_id')
  String get skuId;

  @BuiltValueField(wireName: r'market')
  String get market;

  @BuiltValueField(wireName: r'consent_id')
  String get consentId;

  WaitlistInput._();

  factory WaitlistInput([void updates(WaitlistInputBuilder b)]) = _$WaitlistInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(WaitlistInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<WaitlistInput> get serializer => _$WaitlistInputSerializer();
}

class _$WaitlistInputSerializer implements PrimitiveSerializer<WaitlistInput> {
  @override
  final Iterable<Type> types = const [WaitlistInput, _$WaitlistInput];

  @override
  final String wireName = r'WaitlistInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    WaitlistInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'sku_id';
    yield serializers.serialize(
      object.skuId,
      specifiedType: const FullType(String),
    );
    yield r'market';
    yield serializers.serialize(
      object.market,
      specifiedType: const FullType(String),
    );
    yield r'consent_id';
    yield serializers.serialize(
      object.consentId,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    WaitlistInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required WaitlistInputBuilder result,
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
        case r'market':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.market = valueDes;
          break;
        case r'consent_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.consentId = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  WaitlistInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = WaitlistInputBuilder();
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
