//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'gift_receipt_output.g.dart';

/// GiftReceiptOutput
///
/// Properties:
/// * [number]
/// * [hidesPrices]
/// * [contentHash]
@BuiltValue()
abstract class GiftReceiptOutput implements Built<GiftReceiptOutput, GiftReceiptOutputBuilder> {
  @BuiltValueField(wireName: r'number')
  String get number;

  @BuiltValueField(wireName: r'hides_prices')
  bool get hidesPrices;

  @BuiltValueField(wireName: r'content_hash')
  String get contentHash;

  GiftReceiptOutput._();

  factory GiftReceiptOutput([void updates(GiftReceiptOutputBuilder b)]) = _$GiftReceiptOutput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(GiftReceiptOutputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<GiftReceiptOutput> get serializer => _$GiftReceiptOutputSerializer();
}

class _$GiftReceiptOutputSerializer implements PrimitiveSerializer<GiftReceiptOutput> {
  @override
  final Iterable<Type> types = const [GiftReceiptOutput, _$GiftReceiptOutput];

  @override
  final String wireName = r'GiftReceiptOutput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    GiftReceiptOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'number';
    yield serializers.serialize(
      object.number,
      specifiedType: const FullType(String),
    );
    yield r'hides_prices';
    yield serializers.serialize(
      object.hidesPrices,
      specifiedType: const FullType(bool),
    );
    yield r'content_hash';
    yield serializers.serialize(
      object.contentHash,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    GiftReceiptOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required GiftReceiptOutputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'number':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.number = valueDes;
          break;
        case r'hides_prices':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(bool),
          ) as bool;
          result.hidesPrices = valueDes;
          break;
        case r'content_hash':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.contentHash = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  GiftReceiptOutput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = GiftReceiptOutputBuilder();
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
