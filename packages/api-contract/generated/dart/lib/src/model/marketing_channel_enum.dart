//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'marketing_channel_enum.g.dart';

class MarketingChannelEnum extends EnumClass {

  /// * `in_app` - in_app * `push` - push * `email` - email * `sms` - sms
  @BuiltValueEnumConst(wireName: r'in_app')
  static const MarketingChannelEnum inApp = _$inApp;
  /// * `in_app` - in_app * `push` - push * `email` - email * `sms` - sms
  @BuiltValueEnumConst(wireName: r'push')
  static const MarketingChannelEnum push = _$push;
  /// * `in_app` - in_app * `push` - push * `email` - email * `sms` - sms
  @BuiltValueEnumConst(wireName: r'email')
  static const MarketingChannelEnum email = _$email;
  /// * `in_app` - in_app * `push` - push * `email` - email * `sms` - sms
  @BuiltValueEnumConst(wireName: r'sms')
  static const MarketingChannelEnum sms = _$sms;

  static Serializer<MarketingChannelEnum> get serializer => _$marketingChannelEnumSerializer;

  const MarketingChannelEnum._(String name): super(name);

  static BuiltSet<MarketingChannelEnum> get values => _$values;
  static MarketingChannelEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class MarketingChannelEnumMixin = Object with _$MarketingChannelEnumMixin;
