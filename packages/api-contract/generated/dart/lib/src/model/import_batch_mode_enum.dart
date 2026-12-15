//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'import_batch_mode_enum.g.dart';

class ImportBatchModeEnum extends EnumClass {

  /// * `dry_run` - Dry run * `apply` - Apply
  @BuiltValueEnumConst(wireName: r'dry_run')
  static const ImportBatchModeEnum dryRun = _$dryRun;
  /// * `dry_run` - Dry run * `apply` - Apply
  @BuiltValueEnumConst(wireName: r'apply')
  static const ImportBatchModeEnum apply = _$apply;

  static Serializer<ImportBatchModeEnum> get serializer => _$importBatchModeEnumSerializer;

  const ImportBatchModeEnum._(String name): super(name);

  static BuiltSet<ImportBatchModeEnum> get values => _$values;
  static ImportBatchModeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class ImportBatchModeEnumMixin = Object with _$ImportBatchModeEnumMixin;
