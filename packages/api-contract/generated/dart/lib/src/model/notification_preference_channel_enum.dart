//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'notification_preference_channel_enum.g.dart';

class NotificationPreferenceChannelEnum extends EnumClass {

  /// * `email` - Email * `sms` - SMS * `push` - Push * `in_app` - In-app * `telegram` - Telegram
  @BuiltValueEnumConst(wireName: r'email')
  static const NotificationPreferenceChannelEnum email = _$email;
  /// * `email` - Email * `sms` - SMS * `push` - Push * `in_app` - In-app * `telegram` - Telegram
  @BuiltValueEnumConst(wireName: r'sms')
  static const NotificationPreferenceChannelEnum sms = _$sms;
  /// * `email` - Email * `sms` - SMS * `push` - Push * `in_app` - In-app * `telegram` - Telegram
  @BuiltValueEnumConst(wireName: r'push')
  static const NotificationPreferenceChannelEnum push = _$push;
  /// * `email` - Email * `sms` - SMS * `push` - Push * `in_app` - In-app * `telegram` - Telegram
  @BuiltValueEnumConst(wireName: r'in_app')
  static const NotificationPreferenceChannelEnum inApp = _$inApp;
  /// * `email` - Email * `sms` - SMS * `push` - Push * `in_app` - In-app * `telegram` - Telegram
  @BuiltValueEnumConst(wireName: r'telegram')
  static const NotificationPreferenceChannelEnum telegram = _$telegram;

  static Serializer<NotificationPreferenceChannelEnum> get serializer => _$notificationPreferenceChannelEnumSerializer;

  const NotificationPreferenceChannelEnum._(String name): super(name);

  static BuiltSet<NotificationPreferenceChannelEnum> get values => _$values;
  static NotificationPreferenceChannelEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class NotificationPreferenceChannelEnumMixin = Object with _$NotificationPreferenceChannelEnumMixin;
