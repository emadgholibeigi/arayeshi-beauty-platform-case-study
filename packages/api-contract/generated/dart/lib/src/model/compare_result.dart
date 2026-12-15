//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'compare_result.g.dart';

/// CompareResult
///
/// Properties:
/// * [category]
/// * [products]
/// * [rows]
/// * [sourceNotice]
@BuiltValue()
abstract class CompareResult implements Built<CompareResult, CompareResultBuilder> {
  @BuiltValueField(wireName: r'category')
  BuiltMap<String, JsonObject?> get category;

  @BuiltValueField(wireName: r'products')
  BuiltList<BuiltMap<String, JsonObject?>> get products;

  @BuiltValueField(wireName: r'rows')
  BuiltList<BuiltMap<String, JsonObject?>> get rows;

  @BuiltValueField(wireName: r'source_notice')
  String get sourceNotice;

  CompareResult._();

  factory CompareResult([void updates(CompareResultBuilder b)]) = _$CompareResult;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(CompareResultBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<CompareResult> get serializer => _$CompareResultSerializer();
}

class _$CompareResultSerializer implements PrimitiveSerializer<CompareResult> {
  @override
  final Iterable<Type> types = const [CompareResult, _$CompareResult];

  @override
  final String wireName = r'CompareResult';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    CompareResult object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'category';
    yield serializers.serialize(
      object.category,
      specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
    );
    yield r'products';
    yield serializers.serialize(
      object.products,
      specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
    );
    yield r'rows';
    yield serializers.serialize(
      object.rows,
      specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
    );
    yield r'source_notice';
    yield serializers.serialize(
      object.sourceNotice,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    CompareResult object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required CompareResultBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'category':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>;
          result.category.replace(valueDes);
          break;
        case r'products':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
          ) as BuiltList<BuiltMap<String, JsonObject?>>;
          result.products.replace(valueDes);
          break;
        case r'rows':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
          ) as BuiltList<BuiltMap<String, JsonObject?>>;
          result.rows.replace(valueDes);
          break;
        case r'source_notice':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.sourceNotice = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  CompareResult deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = CompareResultBuilder();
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
