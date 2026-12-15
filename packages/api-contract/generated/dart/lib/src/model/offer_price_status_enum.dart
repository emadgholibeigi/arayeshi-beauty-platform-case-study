//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'offer_price_status_enum.g.dart';

class OfferPriceStatusEnum extends EnumClass {

  /// * `pending_review` - Pending review * `scheduled` - Scheduled * `active` - Active * `superseded` - Superseded * `rejected` - Rejected
  @BuiltValueEnumConst(wireName: r'pending_review')
  static const OfferPriceStatusEnum pendingReview = _$pendingReview;
  /// * `pending_review` - Pending review * `scheduled` - Scheduled * `active` - Active * `superseded` - Superseded * `rejected` - Rejected
  @BuiltValueEnumConst(wireName: r'scheduled')
  static const OfferPriceStatusEnum scheduled = _$scheduled;
  /// * `pending_review` - Pending review * `scheduled` - Scheduled * `active` - Active * `superseded` - Superseded * `rejected` - Rejected
  @BuiltValueEnumConst(wireName: r'active')
  static const OfferPriceStatusEnum active = _$active;
  /// * `pending_review` - Pending review * `scheduled` - Scheduled * `active` - Active * `superseded` - Superseded * `rejected` - Rejected
  @BuiltValueEnumConst(wireName: r'superseded')
  static const OfferPriceStatusEnum superseded = _$superseded;
  /// * `pending_review` - Pending review * `scheduled` - Scheduled * `active` - Active * `superseded` - Superseded * `rejected` - Rejected
  @BuiltValueEnumConst(wireName: r'rejected')
  static const OfferPriceStatusEnum rejected = _$rejected;

  static Serializer<OfferPriceStatusEnum> get serializer => _$offerPriceStatusEnumSerializer;

  const OfferPriceStatusEnum._(String name): super(name);

  static BuiltSet<OfferPriceStatusEnum> get values => _$values;
  static OfferPriceStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class OfferPriceStatusEnumMixin = Object with _$OfferPriceStatusEnumMixin;
