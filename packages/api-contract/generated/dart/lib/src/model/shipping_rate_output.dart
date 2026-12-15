//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'shipping_rate_output.g.dart';

/// ShippingRateOutput
///
/// Properties:
/// * [rateId]
/// * [serviceId]
/// * [serviceCode]
/// * [name]
/// * [kind]
/// * [provider]
/// * [amountMinor]
/// * [minimumHours]
/// * [maximumHours]
/// * [cutoffHourLocal]
@BuiltValue()
abstract class ShippingRateOutput implements Built<ShippingRateOutput, ShippingRateOutputBuilder> {
  @BuiltValueField(wireName: r'rate_id')
  String get rateId;

  @BuiltValueField(wireName: r'service_id')
  String get serviceId;

  @BuiltValueField(wireName: r'service_code')
  String get serviceCode;

  @BuiltValueField(wireName: r'name')
  String get name;

  @BuiltValueField(wireName: r'kind')
  String get kind;

  @BuiltValueField(wireName: r'provider')
  String get provider;

  @BuiltValueField(wireName: r'amount_minor')
  int get amountMinor;

  @BuiltValueField(wireName: r'minimum_hours')
  int get minimumHours;

  @BuiltValueField(wireName: r'maximum_hours')
  int get maximumHours;

  @BuiltValueField(wireName: r'cutoff_hour_local')
  int get cutoffHourLocal;

  ShippingRateOutput._();

  factory ShippingRateOutput([void updates(ShippingRateOutputBuilder b)]) = _$ShippingRateOutput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ShippingRateOutputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ShippingRateOutput> get serializer => _$ShippingRateOutputSerializer();
}

class _$ShippingRateOutputSerializer implements PrimitiveSerializer<ShippingRateOutput> {
  @override
  final Iterable<Type> types = const [ShippingRateOutput, _$ShippingRateOutput];

  @override
  final String wireName = r'ShippingRateOutput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ShippingRateOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'rate_id';
    yield serializers.serialize(
      object.rateId,
      specifiedType: const FullType(String),
    );
    yield r'service_id';
    yield serializers.serialize(
      object.serviceId,
      specifiedType: const FullType(String),
    );
    yield r'service_code';
    yield serializers.serialize(
      object.serviceCode,
      specifiedType: const FullType(String),
    );
    yield r'name';
    yield serializers.serialize(
      object.name,
      specifiedType: const FullType(String),
    );
    yield r'kind';
    yield serializers.serialize(
      object.kind,
      specifiedType: const FullType(String),
    );
    yield r'provider';
    yield serializers.serialize(
      object.provider,
      specifiedType: const FullType(String),
    );
    yield r'amount_minor';
    yield serializers.serialize(
      object.amountMinor,
      specifiedType: const FullType(int),
    );
    yield r'minimum_hours';
    yield serializers.serialize(
      object.minimumHours,
      specifiedType: const FullType(int),
    );
    yield r'maximum_hours';
    yield serializers.serialize(
      object.maximumHours,
      specifiedType: const FullType(int),
    );
    yield r'cutoff_hour_local';
    yield serializers.serialize(
      object.cutoffHourLocal,
      specifiedType: const FullType(int),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    ShippingRateOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ShippingRateOutputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'rate_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.rateId = valueDes;
          break;
        case r'service_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.serviceId = valueDes;
          break;
        case r'service_code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.serviceCode = valueDes;
          break;
        case r'name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.name = valueDes;
          break;
        case r'kind':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.kind = valueDes;
          break;
        case r'provider':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.provider = valueDes;
          break;
        case r'amount_minor':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.amountMinor = valueDes;
          break;
        case r'minimum_hours':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.minimumHours = valueDes;
          break;
        case r'maximum_hours':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.maximumHours = valueDes;
          break;
        case r'cutoff_hour_local':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.cutoffHourLocal = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ShippingRateOutput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ShippingRateOutputBuilder();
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
