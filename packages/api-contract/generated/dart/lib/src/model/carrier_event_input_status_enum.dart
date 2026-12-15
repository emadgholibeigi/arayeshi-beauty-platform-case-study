//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'carrier_event_input_status_enum.g.dart';

class CarrierEventInputStatusEnum extends EnumClass {

  /// * `label_created` - label_created * `pickup_scheduled` - pickup_scheduled * `in_transit` - in_transit * `out_for_delivery` - out_for_delivery * `delivered` - delivered * `delivery_failed` - delivery_failed * `return_to_origin` - return_to_origin * `lost` - lost * `damaged` - damaged
  @BuiltValueEnumConst(wireName: r'label_created')
  static const CarrierEventInputStatusEnum labelCreated = _$labelCreated;
  /// * `label_created` - label_created * `pickup_scheduled` - pickup_scheduled * `in_transit` - in_transit * `out_for_delivery` - out_for_delivery * `delivered` - delivered * `delivery_failed` - delivery_failed * `return_to_origin` - return_to_origin * `lost` - lost * `damaged` - damaged
  @BuiltValueEnumConst(wireName: r'pickup_scheduled')
  static const CarrierEventInputStatusEnum pickupScheduled = _$pickupScheduled;
  /// * `label_created` - label_created * `pickup_scheduled` - pickup_scheduled * `in_transit` - in_transit * `out_for_delivery` - out_for_delivery * `delivered` - delivered * `delivery_failed` - delivery_failed * `return_to_origin` - return_to_origin * `lost` - lost * `damaged` - damaged
  @BuiltValueEnumConst(wireName: r'in_transit')
  static const CarrierEventInputStatusEnum inTransit = _$inTransit;
  /// * `label_created` - label_created * `pickup_scheduled` - pickup_scheduled * `in_transit` - in_transit * `out_for_delivery` - out_for_delivery * `delivered` - delivered * `delivery_failed` - delivery_failed * `return_to_origin` - return_to_origin * `lost` - lost * `damaged` - damaged
  @BuiltValueEnumConst(wireName: r'out_for_delivery')
  static const CarrierEventInputStatusEnum outForDelivery = _$outForDelivery;
  /// * `label_created` - label_created * `pickup_scheduled` - pickup_scheduled * `in_transit` - in_transit * `out_for_delivery` - out_for_delivery * `delivered` - delivered * `delivery_failed` - delivery_failed * `return_to_origin` - return_to_origin * `lost` - lost * `damaged` - damaged
  @BuiltValueEnumConst(wireName: r'delivered')
  static const CarrierEventInputStatusEnum delivered = _$delivered;
  /// * `label_created` - label_created * `pickup_scheduled` - pickup_scheduled * `in_transit` - in_transit * `out_for_delivery` - out_for_delivery * `delivered` - delivered * `delivery_failed` - delivery_failed * `return_to_origin` - return_to_origin * `lost` - lost * `damaged` - damaged
  @BuiltValueEnumConst(wireName: r'delivery_failed')
  static const CarrierEventInputStatusEnum deliveryFailed = _$deliveryFailed;
  /// * `label_created` - label_created * `pickup_scheduled` - pickup_scheduled * `in_transit` - in_transit * `out_for_delivery` - out_for_delivery * `delivered` - delivered * `delivery_failed` - delivery_failed * `return_to_origin` - return_to_origin * `lost` - lost * `damaged` - damaged
  @BuiltValueEnumConst(wireName: r'return_to_origin')
  static const CarrierEventInputStatusEnum returnToOrigin = _$returnToOrigin;
  /// * `label_created` - label_created * `pickup_scheduled` - pickup_scheduled * `in_transit` - in_transit * `out_for_delivery` - out_for_delivery * `delivered` - delivered * `delivery_failed` - delivery_failed * `return_to_origin` - return_to_origin * `lost` - lost * `damaged` - damaged
  @BuiltValueEnumConst(wireName: r'lost')
  static const CarrierEventInputStatusEnum lost = _$lost;
  /// * `label_created` - label_created * `pickup_scheduled` - pickup_scheduled * `in_transit` - in_transit * `out_for_delivery` - out_for_delivery * `delivered` - delivered * `delivery_failed` - delivery_failed * `return_to_origin` - return_to_origin * `lost` - lost * `damaged` - damaged
  @BuiltValueEnumConst(wireName: r'damaged')
  static const CarrierEventInputStatusEnum damaged = _$damaged;

  static Serializer<CarrierEventInputStatusEnum> get serializer => _$carrierEventInputStatusEnumSerializer;

  const CarrierEventInputStatusEnum._(String name): super(name);

  static BuiltSet<CarrierEventInputStatusEnum> get values => _$values;
  static CarrierEventInputStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class CarrierEventInputStatusEnumMixin = Object with _$CarrierEventInputStatusEnumMixin;
