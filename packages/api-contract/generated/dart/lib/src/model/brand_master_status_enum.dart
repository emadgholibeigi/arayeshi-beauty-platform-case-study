//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'brand_master_status_enum.g.dart';

class BrandMasterStatusEnum extends EnumClass {

  /// * `candidate` - Candidate * `active` - Active * `inactive` - Inactive * `merged` - Merged * `rejected` - Rejected
  @BuiltValueEnumConst(wireName: r'candidate')
  static const BrandMasterStatusEnum candidate = _$candidate;
  /// * `candidate` - Candidate * `active` - Active * `inactive` - Inactive * `merged` - Merged * `rejected` - Rejected
  @BuiltValueEnumConst(wireName: r'active')
  static const BrandMasterStatusEnum active = _$active;
  /// * `candidate` - Candidate * `active` - Active * `inactive` - Inactive * `merged` - Merged * `rejected` - Rejected
  @BuiltValueEnumConst(wireName: r'inactive')
  static const BrandMasterStatusEnum inactive = _$inactive;
  /// * `candidate` - Candidate * `active` - Active * `inactive` - Inactive * `merged` - Merged * `rejected` - Rejected
  @BuiltValueEnumConst(wireName: r'merged')
  static const BrandMasterStatusEnum merged = _$merged;
  /// * `candidate` - Candidate * `active` - Active * `inactive` - Inactive * `merged` - Merged * `rejected` - Rejected
  @BuiltValueEnumConst(wireName: r'rejected')
  static const BrandMasterStatusEnum rejected = _$rejected;

  static Serializer<BrandMasterStatusEnum> get serializer => _$brandMasterStatusEnumSerializer;

  const BrandMasterStatusEnum._(String name): super(name);

  static BuiltSet<BrandMasterStatusEnum> get values => _$values;
  static BrandMasterStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class BrandMasterStatusEnumMixin = Object with _$BrandMasterStatusEnumMixin;
