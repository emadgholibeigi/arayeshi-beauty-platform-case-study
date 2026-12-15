//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'product_review_input.g.dart';

/// ProductReviewInput
///
/// Properties:
/// * [skuId]
/// * [orderLineId]
/// * [rating]
/// * [dimensions]
/// * [body]
/// * [usageDays]
/// * [selfReportedContext]
@BuiltValue()
abstract class ProductReviewInput implements Built<ProductReviewInput, ProductReviewInputBuilder> {
  @BuiltValueField(wireName: r'sku_id')
  String? get skuId;

  @BuiltValueField(wireName: r'order_line_id')
  String? get orderLineId;

  @BuiltValueField(wireName: r'rating')
  int get rating;

  @BuiltValueField(wireName: r'dimensions')
  BuiltMap<String, JsonObject?>? get dimensions;

  @BuiltValueField(wireName: r'body')
  String get body;

  @BuiltValueField(wireName: r'usage_days')
  int? get usageDays;

  @BuiltValueField(wireName: r'self_reported_context')
  BuiltMap<String, JsonObject?>? get selfReportedContext;

  ProductReviewInput._();

  factory ProductReviewInput([void updates(ProductReviewInputBuilder b)]) = _$ProductReviewInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ProductReviewInputBuilder b) => b
      ..usageDays = 0;

  @BuiltValueSerializer(custom: true)
  static Serializer<ProductReviewInput> get serializer => _$ProductReviewInputSerializer();
}

class _$ProductReviewInputSerializer implements PrimitiveSerializer<ProductReviewInput> {
  @override
  final Iterable<Type> types = const [ProductReviewInput, _$ProductReviewInput];

  @override
  final String wireName = r'ProductReviewInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ProductReviewInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    if (object.skuId != null) {
      yield r'sku_id';
      yield serializers.serialize(
        object.skuId,
        specifiedType: const FullType.nullable(String),
      );
    }
    if (object.orderLineId != null) {
      yield r'order_line_id';
      yield serializers.serialize(
        object.orderLineId,
        specifiedType: const FullType.nullable(String),
      );
    }
    yield r'rating';
    yield serializers.serialize(
      object.rating,
      specifiedType: const FullType(int),
    );
    if (object.dimensions != null) {
      yield r'dimensions';
      yield serializers.serialize(
        object.dimensions,
        specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
      );
    }
    yield r'body';
    yield serializers.serialize(
      object.body,
      specifiedType: const FullType(String),
    );
    if (object.usageDays != null) {
      yield r'usage_days';
      yield serializers.serialize(
        object.usageDays,
        specifiedType: const FullType(int),
      );
    }
    if (object.selfReportedContext != null) {
      yield r'self_reported_context';
      yield serializers.serialize(
        object.selfReportedContext,
        specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    ProductReviewInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ProductReviewInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'sku_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.skuId = valueDes;
          break;
        case r'order_line_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.orderLineId = valueDes;
          break;
        case r'rating':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.rating = valueDes;
          break;
        case r'dimensions':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>?;
          if (valueDes == null) continue;
          result.dimensions.replace(valueDes);
          break;
        case r'body':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.body = valueDes;
          break;
        case r'usage_days':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(int),
          ) as int?;
          if (valueDes == null) continue;
          result.usageDays = valueDes;
          break;
        case r'self_reported_context':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>?;
          if (valueDes == null) continue;
          result.selfReportedContext.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ProductReviewInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ProductReviewInputBuilder();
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
