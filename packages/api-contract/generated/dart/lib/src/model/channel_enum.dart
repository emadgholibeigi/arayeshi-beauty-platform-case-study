//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'channel_enum.g.dart';

class ChannelEnum extends EnumClass {

  /// * `email` - Email * `sms` - SMS * `push` - Push * `in_app` - In-app * `telegram` - Telegram
  @BuiltValueEnumConst(wireName: r'email')
  static const ChannelEnum email = _$email;
  /// * `email` - Email * `sms` - SMS * `push` - Push * `in_app` - In-app * `telegram` - Telegram
  @BuiltValueEnumConst(wireName: r'sms')
  static const ChannelEnum sms = _$sms;
  /// * `email` - Email * `sms` - SMS * `push` - Push * `in_app` - In-app * `telegram` - Telegram
  @BuiltValueEnumConst(wireName: r'push')
  static const ChannelEnum push = _$push;
  /// * `email` - Email * `sms` - SMS * `push` - Push * `in_app` - In-app * `telegram` - Telegram
  @BuiltValueEnumConst(wireName: r'in_app')
  static const ChannelEnum inApp = _$inApp;
  /// * `email` - Email * `sms` - SMS * `push` - Push * `in_app` - In-app * `telegram` - Telegram
  @BuiltValueEnumConst(wireName: r'telegram')
  static const ChannelEnum telegram = _$telegram;

  static Serializer<ChannelEnum> get serializer => _$channelEnumSerializer;

  const ChannelEnum._(String name): super(name);

  static BuiltSet<ChannelEnum> get values => _$values;
  static ChannelEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class ChannelEnumMixin = Object with _$ChannelEnumMixin;
