//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'offer_status_enum.g.dart';

class OfferStatusEnum extends EnumClass {

  /// * `draft` - Draft * `pending_review` - Pending review * `active` - Active * `paused` - Paused * `suspended` - Suspended * `rejected` - Rejected * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'draft')
  static const OfferStatusEnum draft = _$draft;
  /// * `draft` - Draft * `pending_review` - Pending review * `active` - Active * `paused` - Paused * `suspended` - Suspended * `rejected` - Rejected * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'pending_review')
  static const OfferStatusEnum pendingReview = _$pendingReview;
  /// * `draft` - Draft * `pending_review` - Pending review * `active` - Active * `paused` - Paused * `suspended` - Suspended * `rejected` - Rejected * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'active')
  static const OfferStatusEnum active = _$active;
  /// * `draft` - Draft * `pending_review` - Pending review * `active` - Active * `paused` - Paused * `suspended` - Suspended * `rejected` - Rejected * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'paused')
  static const OfferStatusEnum paused = _$paused;
  /// * `draft` - Draft * `pending_review` - Pending review * `active` - Active * `paused` - Paused * `suspended` - Suspended * `rejected` - Rejected * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'suspended')
  static const OfferStatusEnum suspended = _$suspended;
  /// * `draft` - Draft * `pending_review` - Pending review * `active` - Active * `paused` - Paused * `suspended` - Suspended * `rejected` - Rejected * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'rejected')
  static const OfferStatusEnum rejected = _$rejected;
  /// * `draft` - Draft * `pending_review` - Pending review * `active` - Active * `paused` - Paused * `suspended` - Suspended * `rejected` - Rejected * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'archived')
  static const OfferStatusEnum archived = _$archived;

  static Serializer<OfferStatusEnum> get serializer => _$offerStatusEnumSerializer;

  const OfferStatusEnum._(String name): super(name);

  static BuiltSet<OfferStatusEnum> get values => _$values;
  static OfferStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class OfferStatusEnumMixin = Object with _$OfferStatusEnumMixin;
