//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'checkout_line_output.g.dart';

/// CheckoutLineOutput
///
/// Properties:
/// * [id]
/// * [offerId]
/// * [sellerId]
/// * [quantity]
/// * [isSample]
/// * [fulfillmentMode]
/// * [product]
/// * [priceComponents]
/// * [totalMinor]
@BuiltValue()
abstract class CheckoutLineOutput implements Built<CheckoutLineOutput, CheckoutLineOutputBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'offer_id')
  String get offerId;

  @BuiltValueField(wireName: r'seller_id')
  String get sellerId;

  @BuiltValueField(wireName: r'quantity')
  int get quantity;

  @BuiltValueField(wireName: r'is_sample')
  bool get isSample;

  @BuiltValueField(wireName: r'fulfillment_mode')
  String get fulfillmentMode;

  @BuiltValueField(wireName: r'product')
  BuiltMap<String, JsonObject?> get product;

  @BuiltValueField(wireName: r'price_components')
  BuiltList<BuiltMap<String, JsonObject?>> get priceComponents;

  @BuiltValueField(wireName: r'total_minor')
  int get totalMinor;

  CheckoutLineOutput._();

  factory CheckoutLineOutput([void updates(CheckoutLineOutputBuilder b)]) = _$CheckoutLineOutput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(CheckoutLineOutputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<CheckoutLineOutput> get serializer => _$CheckoutLineOutputSerializer();
}

class _$CheckoutLineOutputSerializer implements PrimitiveSerializer<CheckoutLineOutput> {
  @override
  final Iterable<Type> types = const [CheckoutLineOutput, _$CheckoutLineOutput];

  @override
  final String wireName = r'CheckoutLineOutput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    CheckoutLineOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'id';
    yield serializers.serialize(
      object.id,
      specifiedType: const FullType(String),
    );
    yield r'offer_id';
    yield serializers.serialize(
      object.offerId,
      specifiedType: const FullType(String),
    );
    yield r'seller_id';
    yield serializers.serialize(
      object.sellerId,
      specifiedType: const FullType(String),
    );
    yield r'quantity';
    yield serializers.serialize(
      object.quantity,
      specifiedType: const FullType(int),
    );
    yield r'is_sample';
    yield serializers.serialize(
      object.isSample,
      specifiedType: const FullType(bool),
    );
    yield r'fulfillment_mode';
    yield serializers.serialize(
      object.fulfillmentMode,
      specifiedType: const FullType(String),
    );
    yield r'product';
    yield serializers.serialize(
      object.product,
      specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
    );
    yield r'price_components';
    yield serializers.serialize(
      object.priceComponents,
      specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
    );
    yield r'total_minor';
    yield serializers.serialize(
      object.totalMinor,
      specifiedType: const FullType(int),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    CheckoutLineOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required CheckoutLineOutputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.id = valueDes;
          break;
        case r'offer_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.offerId = valueDes;
          break;
        case r'seller_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.sellerId = valueDes;
          break;
        case r'quantity':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.quantity = valueDes;
          break;
        case r'is_sample':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(bool),
          ) as bool;
          result.isSample = valueDes;
          break;
        case r'fulfillment_mode':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.fulfillmentMode = valueDes;
          break;
        case r'product':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>;
          result.product.replace(valueDes);
          break;
        case r'price_components':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
          ) as BuiltList<BuiltMap<String, JsonObject?>>;
          result.priceComponents.replace(valueDes);
          break;
        case r'total_minor':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.totalMinor = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  CheckoutLineOutput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = CheckoutLineOutputBuilder();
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
