//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'support_channel_enum.g.dart';

class SupportChannelEnum extends EnumClass {

  /// * `in_app` - in_app * `chat` - chat * `email` - email * `phone` - phone * `telegram` - telegram
  @BuiltValueEnumConst(wireName: r'in_app')
  static const SupportChannelEnum inApp = _$inApp;
  /// * `in_app` - in_app * `chat` - chat * `email` - email * `phone` - phone * `telegram` - telegram
  @BuiltValueEnumConst(wireName: r'chat')
  static const SupportChannelEnum chat = _$chat;
  /// * `in_app` - in_app * `chat` - chat * `email` - email * `phone` - phone * `telegram` - telegram
  @BuiltValueEnumConst(wireName: r'email')
  static const SupportChannelEnum email = _$email;
  /// * `in_app` - in_app * `chat` - chat * `email` - email * `phone` - phone * `telegram` - telegram
  @BuiltValueEnumConst(wireName: r'phone')
  static const SupportChannelEnum phone = _$phone;
  /// * `in_app` - in_app * `chat` - chat * `email` - email * `phone` - phone * `telegram` - telegram
  @BuiltValueEnumConst(wireName: r'telegram')
  static const SupportChannelEnum telegram = _$telegram;

  static Serializer<SupportChannelEnum> get serializer => _$supportChannelEnumSerializer;

  const SupportChannelEnum._(String name): super(name);

  static BuiltSet<SupportChannelEnum> get values => _$values;
  static SupportChannelEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class SupportChannelEnumMixin = Object with _$SupportChannelEnumMixin;
