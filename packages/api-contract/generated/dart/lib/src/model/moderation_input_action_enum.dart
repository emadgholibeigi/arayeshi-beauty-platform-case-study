//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'moderation_input_action_enum.g.dart';

class ModerationInputActionEnum extends EnumClass {

  /// * `publish` - publish * `reject` - reject * `hide` - hide * `restore` - restore
  @BuiltValueEnumConst(wireName: r'publish')
  static const ModerationInputActionEnum publish = _$publish;
  /// * `publish` - publish * `reject` - reject * `hide` - hide * `restore` - restore
  @BuiltValueEnumConst(wireName: r'reject')
  static const ModerationInputActionEnum reject = _$reject;
  /// * `publish` - publish * `reject` - reject * `hide` - hide * `restore` - restore
  @BuiltValueEnumConst(wireName: r'hide')
  static const ModerationInputActionEnum hide_ = _$hide_;
  /// * `publish` - publish * `reject` - reject * `hide` - hide * `restore` - restore
  @BuiltValueEnumConst(wireName: r'restore')
  static const ModerationInputActionEnum restore = _$restore;

  static Serializer<ModerationInputActionEnum> get serializer => _$moderationInputActionEnumSerializer;

  const ModerationInputActionEnum._(String name): super(name);

  static BuiltSet<ModerationInputActionEnum> get values => _$values;
  static ModerationInputActionEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class ModerationInputActionEnumMixin = Object with _$ModerationInputActionEnumMixin;
