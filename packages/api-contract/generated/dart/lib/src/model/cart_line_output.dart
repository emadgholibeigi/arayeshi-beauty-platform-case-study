//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/bundle_summary.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'cart_line_output.g.dart';

/// CartLineOutput
///
/// Properties:
/// * [id]
/// * [offerId]
/// * [quantity]
/// * [fulfillmentMode]
/// * [bundle]
/// * [snapshot]
/// * [current]
/// * [changes]
/// * [estimatedTotalMinor]
@BuiltValue()
abstract class CartLineOutput implements Built<CartLineOutput, CartLineOutputBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'offer_id')
  String get offerId;

  @BuiltValueField(wireName: r'quantity')
  int get quantity;

  @BuiltValueField(wireName: r'fulfillment_mode')
  String get fulfillmentMode;

  @BuiltValueField(wireName: r'bundle')
  BundleSummary? get bundle;

  @BuiltValueField(wireName: r'snapshot')
  BuiltMap<String, JsonObject?> get snapshot;

  @BuiltValueField(wireName: r'current')
  BuiltMap<String, JsonObject?> get current;

  @BuiltValueField(wireName: r'changes')
  BuiltList<String> get changes;

  @BuiltValueField(wireName: r'estimated_total_minor')
  int get estimatedTotalMinor;

  CartLineOutput._();

  factory CartLineOutput([void updates(CartLineOutputBuilder b)]) = _$CartLineOutput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(CartLineOutputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<CartLineOutput> get serializer => _$CartLineOutputSerializer();
}

class _$CartLineOutputSerializer implements PrimitiveSerializer<CartLineOutput> {
  @override
  final Iterable<Type> types = const [CartLineOutput, _$CartLineOutput];

  @override
  final String wireName = r'CartLineOutput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    CartLineOutput object, {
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
    yield r'quantity';
    yield serializers.serialize(
      object.quantity,
      specifiedType: const FullType(int),
    );
    yield r'fulfillment_mode';
    yield serializers.serialize(
      object.fulfillmentMode,
      specifiedType: const FullType(String),
    );
    yield r'bundle';
    yield object.bundle == null ? null : serializers.serialize(
      object.bundle,
      specifiedType: const FullType.nullable(BundleSummary),
    );
    yield r'snapshot';
    yield serializers.serialize(
      object.snapshot,
      specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
    );
    yield r'current';
    yield serializers.serialize(
      object.current,
      specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
    );
    yield r'changes';
    yield serializers.serialize(
      object.changes,
      specifiedType: const FullType(BuiltList, [FullType(String)]),
    );
    yield r'estimated_total_minor';
    yield serializers.serialize(
      object.estimatedTotalMinor,
      specifiedType: const FullType(int),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    CartLineOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required CartLineOutputBuilder result,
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
        case r'quantity':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.quantity = valueDes;
          break;
        case r'fulfillment_mode':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.fulfillmentMode = valueDes;
          break;
        case r'bundle':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BundleSummary),
          ) as BundleSummary?;
          if (valueDes == null) continue;
          result.bundle.replace(valueDes);
          break;
        case r'snapshot':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>;
          result.snapshot.replace(valueDes);
          break;
        case r'current':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>;
          result.current.replace(valueDes);
          break;
        case r'changes':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(String)]),
          ) as BuiltList<String>;
          result.changes.replace(valueDes);
          break;
        case r'estimated_total_minor':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.estimatedTotalMinor = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  CartLineOutput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = CartLineOutputBuilder();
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
