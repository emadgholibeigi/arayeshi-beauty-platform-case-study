//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'upload_status_enum.g.dart';

class UploadStatusEnum extends EnumClass {

  /// * `quarantined` - Quarantined * `scanning` - Scanning * `clean` - Clean * `rejected` - Rejected * `expired` - Expired
  @BuiltValueEnumConst(wireName: r'quarantined')
  static const UploadStatusEnum quarantined = _$quarantined;
  /// * `quarantined` - Quarantined * `scanning` - Scanning * `clean` - Clean * `rejected` - Rejected * `expired` - Expired
  @BuiltValueEnumConst(wireName: r'scanning')
  static const UploadStatusEnum scanning = _$scanning;
  /// * `quarantined` - Quarantined * `scanning` - Scanning * `clean` - Clean * `rejected` - Rejected * `expired` - Expired
  @BuiltValueEnumConst(wireName: r'clean')
  static const UploadStatusEnum clean = _$clean;
  /// * `quarantined` - Quarantined * `scanning` - Scanning * `clean` - Clean * `rejected` - Rejected * `expired` - Expired
  @BuiltValueEnumConst(wireName: r'rejected')
  static const UploadStatusEnum rejected = _$rejected;
  /// * `quarantined` - Quarantined * `scanning` - Scanning * `clean` - Clean * `rejected` - Rejected * `expired` - Expired
  @BuiltValueEnumConst(wireName: r'expired')
  static const UploadStatusEnum expired = _$expired;

  static Serializer<UploadStatusEnum> get serializer => _$uploadStatusEnumSerializer;

  const UploadStatusEnum._(String name): super(name);

  static BuiltSet<UploadStatusEnum> get values => _$values;
  static UploadStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class UploadStatusEnumMixin = Object with _$UploadStatusEnumMixin;
