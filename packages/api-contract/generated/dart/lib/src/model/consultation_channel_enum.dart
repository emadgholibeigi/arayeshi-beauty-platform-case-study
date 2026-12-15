//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'consultation_channel_enum.g.dart';

class ConsultationChannelEnum extends EnumClass {

  /// * `chat` - chat * `voice` - voice * `video` - video
  @BuiltValueEnumConst(wireName: r'chat')
  static const ConsultationChannelEnum chat = _$chat;
  /// * `chat` - chat * `voice` - voice * `video` - video
  @BuiltValueEnumConst(wireName: r'voice')
  static const ConsultationChannelEnum voice = _$voice;
  /// * `chat` - chat * `voice` - voice * `video` - video
  @BuiltValueEnumConst(wireName: r'video')
  static const ConsultationChannelEnum video = _$video;

  static Serializer<ConsultationChannelEnum> get serializer => _$consultationChannelEnumSerializer;

  const ConsultationChannelEnum._(String name): super(name);

  static BuiltSet<ConsultationChannelEnum> get values => _$values;
  static ConsultationChannelEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class ConsultationChannelEnumMixin = Object with _$ConsultationChannelEnumMixin;
