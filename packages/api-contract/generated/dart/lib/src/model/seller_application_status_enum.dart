//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'seller_application_status_enum.g.dart';

class SellerApplicationStatusEnum extends EnumClass {

  /// * `draft` - Draft * `submitted` - Submitted * `needs_info` - Needs information * `under_review` - Under review * `approved` - Approved * `rejected` - Rejected * `suspended` - Suspended * `terminated` - Terminated * `revalidation_due` - Revalidation due
  @BuiltValueEnumConst(wireName: r'draft')
  static const SellerApplicationStatusEnum draft = _$draft;
  /// * `draft` - Draft * `submitted` - Submitted * `needs_info` - Needs information * `under_review` - Under review * `approved` - Approved * `rejected` - Rejected * `suspended` - Suspended * `terminated` - Terminated * `revalidation_due` - Revalidation due
  @BuiltValueEnumConst(wireName: r'submitted')
  static const SellerApplicationStatusEnum submitted = _$submitted;
  /// * `draft` - Draft * `submitted` - Submitted * `needs_info` - Needs information * `under_review` - Under review * `approved` - Approved * `rejected` - Rejected * `suspended` - Suspended * `terminated` - Terminated * `revalidation_due` - Revalidation due
  @BuiltValueEnumConst(wireName: r'needs_info')
  static const SellerApplicationStatusEnum needsInfo = _$needsInfo;
  /// * `draft` - Draft * `submitted` - Submitted * `needs_info` - Needs information * `under_review` - Under review * `approved` - Approved * `rejected` - Rejected * `suspended` - Suspended * `terminated` - Terminated * `revalidation_due` - Revalidation due
  @BuiltValueEnumConst(wireName: r'under_review')
  static const SellerApplicationStatusEnum underReview = _$underReview;
  /// * `draft` - Draft * `submitted` - Submitted * `needs_info` - Needs information * `under_review` - Under review * `approved` - Approved * `rejected` - Rejected * `suspended` - Suspended * `terminated` - Terminated * `revalidation_due` - Revalidation due
  @BuiltValueEnumConst(wireName: r'approved')
  static const SellerApplicationStatusEnum approved = _$approved;
  /// * `draft` - Draft * `submitted` - Submitted * `needs_info` - Needs information * `under_review` - Under review * `approved` - Approved * `rejected` - Rejected * `suspended` - Suspended * `terminated` - Terminated * `revalidation_due` - Revalidation due
  @BuiltValueEnumConst(wireName: r'rejected')
  static const SellerApplicationStatusEnum rejected = _$rejected;
  /// * `draft` - Draft * `submitted` - Submitted * `needs_info` - Needs information * `under_review` - Under review * `approved` - Approved * `rejected` - Rejected * `suspended` - Suspended * `terminated` - Terminated * `revalidation_due` - Revalidation due
  @BuiltValueEnumConst(wireName: r'suspended')
  static const SellerApplicationStatusEnum suspended = _$suspended;
  /// * `draft` - Draft * `submitted` - Submitted * `needs_info` - Needs information * `under_review` - Under review * `approved` - Approved * `rejected` - Rejected * `suspended` - Suspended * `terminated` - Terminated * `revalidation_due` - Revalidation due
  @BuiltValueEnumConst(wireName: r'terminated')
  static const SellerApplicationStatusEnum terminated = _$terminated;
  /// * `draft` - Draft * `submitted` - Submitted * `needs_info` - Needs information * `under_review` - Under review * `approved` - Approved * `rejected` - Rejected * `suspended` - Suspended * `terminated` - Terminated * `revalidation_due` - Revalidation due
  @BuiltValueEnumConst(wireName: r'revalidation_due')
  static const SellerApplicationStatusEnum revalidationDue = _$revalidationDue;

  static Serializer<SellerApplicationStatusEnum> get serializer => _$sellerApplicationStatusEnumSerializer;

  const SellerApplicationStatusEnum._(String name): super(name);

  static BuiltSet<SellerApplicationStatusEnum> get values => _$values;
  static SellerApplicationStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class SellerApplicationStatusEnumMixin = Object with _$SellerApplicationStatusEnumMixin;
