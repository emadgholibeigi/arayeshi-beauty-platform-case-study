//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'follow_channel_enum.g.dart';

class FollowChannelEnum extends EnumClass {

  /// * `in_app` - In app * `email` - Email * `sms` - SMS * `push` - Push
  @BuiltValueEnumConst(wireName: r'in_app')
  static const FollowChannelEnum inApp = _$inApp;
  /// * `in_app` - In app * `email` - Email * `sms` - SMS * `push` - Push
  @BuiltValueEnumConst(wireName: r'email')
  static const FollowChannelEnum email = _$email;
  /// * `in_app` - In app * `email` - Email * `sms` - SMS * `push` - Push
  @BuiltValueEnumConst(wireName: r'sms')
  static const FollowChannelEnum sms = _$sms;
  /// * `in_app` - In app * `email` - Email * `sms` - SMS * `push` - Push
  @BuiltValueEnumConst(wireName: r'push')
  static const FollowChannelEnum push = _$push;

  static Serializer<FollowChannelEnum> get serializer => _$followChannelEnumSerializer;

  const FollowChannelEnum._(String name): super(name);

  static BuiltSet<FollowChannelEnum> get values => _$values;
  static FollowChannelEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class FollowChannelEnumMixin = Object with _$FollowChannelEnumMixin;
