//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'outlier_status_enum.g.dart';

class OutlierStatusEnum extends EnumClass {

  /// * `clear` - Clear * `review_required` - Review required * `approved` - Approved * `rejected` - Rejected
  @BuiltValueEnumConst(wireName: r'clear')
  static const OutlierStatusEnum clear = _$clear;
  /// * `clear` - Clear * `review_required` - Review required * `approved` - Approved * `rejected` - Rejected
  @BuiltValueEnumConst(wireName: r'review_required')
  static const OutlierStatusEnum reviewRequired = _$reviewRequired;
  /// * `clear` - Clear * `review_required` - Review required * `approved` - Approved * `rejected` - Rejected
  @BuiltValueEnumConst(wireName: r'approved')
  static const OutlierStatusEnum approved = _$approved;
  /// * `clear` - Clear * `review_required` - Review required * `approved` - Approved * `rejected` - Rejected
  @BuiltValueEnumConst(wireName: r'rejected')
  static const OutlierStatusEnum rejected = _$rejected;

  static Serializer<OutlierStatusEnum> get serializer => _$outlierStatusEnumSerializer;

  const OutlierStatusEnum._(String name): super(name);

  static BuiltSet<OutlierStatusEnum> get values => _$values;
  static OutlierStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class OutlierStatusEnumMixin = Object with _$OutlierStatusEnumMixin;
