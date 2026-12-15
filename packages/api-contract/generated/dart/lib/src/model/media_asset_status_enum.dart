//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'media_asset_status_enum.g.dart';

class MediaAssetStatusEnum extends EnumClass {

  /// * `quarantined` - Quarantined * `approved` - Approved * `expired` - Expired * `takedown` - Takedown
  @BuiltValueEnumConst(wireName: r'quarantined')
  static const MediaAssetStatusEnum quarantined = _$quarantined;
  /// * `quarantined` - Quarantined * `approved` - Approved * `expired` - Expired * `takedown` - Takedown
  @BuiltValueEnumConst(wireName: r'approved')
  static const MediaAssetStatusEnum approved = _$approved;
  /// * `quarantined` - Quarantined * `approved` - Approved * `expired` - Expired * `takedown` - Takedown
  @BuiltValueEnumConst(wireName: r'expired')
  static const MediaAssetStatusEnum expired = _$expired;
  /// * `quarantined` - Quarantined * `approved` - Approved * `expired` - Expired * `takedown` - Takedown
  @BuiltValueEnumConst(wireName: r'takedown')
  static const MediaAssetStatusEnum takedown = _$takedown;

  static Serializer<MediaAssetStatusEnum> get serializer => _$mediaAssetStatusEnumSerializer;

  const MediaAssetStatusEnum._(String name): super(name);

  static BuiltSet<MediaAssetStatusEnum> get values => _$values;
  static MediaAssetStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class MediaAssetStatusEnumMixin = Object with _$MediaAssetStatusEnumMixin;
