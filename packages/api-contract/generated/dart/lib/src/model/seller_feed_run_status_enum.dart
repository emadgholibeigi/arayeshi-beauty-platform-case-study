//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'seller_feed_run_status_enum.g.dart';

class SellerFeedRunStatusEnum extends EnumClass {

  /// * `running` - Running * `succeeded` - Succeeded * `partial` - Partial * `failed` - Failed
  @BuiltValueEnumConst(wireName: r'running')
  static const SellerFeedRunStatusEnum running = _$running;
  /// * `running` - Running * `succeeded` - Succeeded * `partial` - Partial * `failed` - Failed
  @BuiltValueEnumConst(wireName: r'succeeded')
  static const SellerFeedRunStatusEnum succeeded = _$succeeded;
  /// * `running` - Running * `succeeded` - Succeeded * `partial` - Partial * `failed` - Failed
  @BuiltValueEnumConst(wireName: r'partial')
  static const SellerFeedRunStatusEnum partial = _$partial;
  /// * `running` - Running * `succeeded` - Succeeded * `partial` - Partial * `failed` - Failed
  @BuiltValueEnumConst(wireName: r'failed')
  static const SellerFeedRunStatusEnum failed = _$failed;

  static Serializer<SellerFeedRunStatusEnum> get serializer => _$sellerFeedRunStatusEnumSerializer;

  const SellerFeedRunStatusEnum._(String name): super(name);

  static BuiltSet<SellerFeedRunStatusEnum> get values => _$values;
  static SellerFeedRunStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class SellerFeedRunStatusEnumMixin = Object with _$SellerFeedRunStatusEnumMixin;
