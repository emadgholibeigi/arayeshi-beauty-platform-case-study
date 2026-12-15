//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'mode_enum.g.dart';

class ModeEnum extends EnumClass {

  /// * `dry_run` - Dry run * `apply` - Apply
  @BuiltValueEnumConst(wireName: r'dry_run')
  static const ModeEnum dryRun = _$dryRun;
  /// * `dry_run` - Dry run * `apply` - Apply
  @BuiltValueEnumConst(wireName: r'apply')
  static const ModeEnum apply = _$apply;

  static Serializer<ModeEnum> get serializer => _$modeEnumSerializer;

  const ModeEnum._(String name): super(name);

  static BuiltSet<ModeEnum> get values => _$values;
  static ModeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class ModeEnumMixin = Object with _$ModeEnumMixin;
