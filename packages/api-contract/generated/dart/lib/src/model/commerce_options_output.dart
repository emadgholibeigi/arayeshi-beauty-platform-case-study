//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'commerce_options_output.g.dart';

/// CommerceOptionsOutput
///
/// Properties:
/// * [bundles]
/// * [giftWrap]
/// * [preorders]
@BuiltValue()
abstract class CommerceOptionsOutput implements Built<CommerceOptionsOutput, CommerceOptionsOutputBuilder> {
  @BuiltValueField(wireName: r'bundles')
  BuiltList<BuiltMap<String, JsonObject?>> get bundles;

  @BuiltValueField(wireName: r'gift_wrap')
  BuiltList<BuiltMap<String, JsonObject?>> get giftWrap;

  @BuiltValueField(wireName: r'preorders')
  BuiltList<BuiltMap<String, JsonObject?>> get preorders;

  CommerceOptionsOutput._();

  factory CommerceOptionsOutput([void updates(CommerceOptionsOutputBuilder b)]) = _$CommerceOptionsOutput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(CommerceOptionsOutputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<CommerceOptionsOutput> get serializer => _$CommerceOptionsOutputSerializer();
}

class _$CommerceOptionsOutputSerializer implements PrimitiveSerializer<CommerceOptionsOutput> {
  @override
  final Iterable<Type> types = const [CommerceOptionsOutput, _$CommerceOptionsOutput];

  @override
  final String wireName = r'CommerceOptionsOutput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    CommerceOptionsOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'bundles';
    yield serializers.serialize(
      object.bundles,
      specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
    );
    yield r'gift_wrap';
    yield serializers.serialize(
      object.giftWrap,
      specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
    );
    yield r'preorders';
    yield serializers.serialize(
      object.preorders,
      specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    CommerceOptionsOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required CommerceOptionsOutputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'bundles':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
          ) as BuiltList<BuiltMap<String, JsonObject?>>;
          result.bundles.replace(valueDes);
          break;
        case r'gift_wrap':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
          ) as BuiltList<BuiltMap<String, JsonObject?>>;
          result.giftWrap.replace(valueDes);
          break;
        case r'preorders':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
          ) as BuiltList<BuiltMap<String, JsonObject?>>;
          result.preorders.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  CommerceOptionsOutput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = CommerceOptionsOutputBuilder();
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
