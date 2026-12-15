//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'consultation_input_channel_enum.g.dart';

class ConsultationInputChannelEnum extends EnumClass {

  /// * `chat` - chat * `voice` - voice * `video` - video
  @BuiltValueEnumConst(wireName: r'chat')
  static const ConsultationInputChannelEnum chat = _$chat;
  /// * `chat` - chat * `voice` - voice * `video` - video
  @BuiltValueEnumConst(wireName: r'voice')
  static const ConsultationInputChannelEnum voice = _$voice;
  /// * `chat` - chat * `voice` - voice * `video` - video
  @BuiltValueEnumConst(wireName: r'video')
  static const ConsultationInputChannelEnum video = _$video;

  static Serializer<ConsultationInputChannelEnum> get serializer => _$consultationInputChannelEnumSerializer;

  const ConsultationInputChannelEnum._(String name): super(name);

  static BuiltSet<ConsultationInputChannelEnum> get values => _$values;
  static ConsultationInputChannelEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class ConsultationInputChannelEnumMixin = Object with _$ConsultationInputChannelEnumMixin;
