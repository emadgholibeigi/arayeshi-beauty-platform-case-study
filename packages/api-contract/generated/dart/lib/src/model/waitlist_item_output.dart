//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'waitlist_item_output.g.dart';

/// WaitlistItemOutput
///
/// Properties:
/// * [id]
/// * [status]
/// * [skuId]
/// * [skuName]
/// * [market]
@BuiltValue()
abstract class WaitlistItemOutput implements Built<WaitlistItemOutput, WaitlistItemOutputBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'status')
  String get status;

  @BuiltValueField(wireName: r'sku_id')
  String get skuId;

  @BuiltValueField(wireName: r'sku_name')
  String get skuName;

  @BuiltValueField(wireName: r'market')
  String get market;

  WaitlistItemOutput._();

  factory WaitlistItemOutput([void updates(WaitlistItemOutputBuilder b)]) = _$WaitlistItemOutput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(WaitlistItemOutputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<WaitlistItemOutput> get serializer => _$WaitlistItemOutputSerializer();
}

class _$WaitlistItemOutputSerializer implements PrimitiveSerializer<WaitlistItemOutput> {
  @override
  final Iterable<Type> types = const [WaitlistItemOutput, _$WaitlistItemOutput];

  @override
  final String wireName = r'WaitlistItemOutput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    WaitlistItemOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'id';
    yield serializers.serialize(
      object.id,
      specifiedType: const FullType(String),
    );
    yield r'status';
    yield serializers.serialize(
      object.status,
      specifiedType: const FullType(String),
    );
    yield r'sku_id';
    yield serializers.serialize(
      object.skuId,
      specifiedType: const FullType(String),
    );
    yield r'sku_name';
    yield serializers.serialize(
      object.skuName,
      specifiedType: const FullType(String),
    );
    yield r'market';
    yield serializers.serialize(
      object.market,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    WaitlistItemOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required WaitlistItemOutputBuilder result,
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
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.status = valueDes;
          break;
        case r'sku_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.skuId = valueDes;
          break;
        case r'sku_name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.skuName = valueDes;
          break;
        case r'market':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.market = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  WaitlistItemOutput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = WaitlistItemOutputBuilder();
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
