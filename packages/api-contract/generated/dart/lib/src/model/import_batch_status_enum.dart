//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'import_batch_status_enum.g.dart';

class ImportBatchStatusEnum extends EnumClass {

  /// * `validating` - Validating * `ready` - Ready * `applied` - Applied * `failed` - Failed
  @BuiltValueEnumConst(wireName: r'validating')
  static const ImportBatchStatusEnum validating = _$validating;
  /// * `validating` - Validating * `ready` - Ready * `applied` - Applied * `failed` - Failed
  @BuiltValueEnumConst(wireName: r'ready')
  static const ImportBatchStatusEnum ready = _$ready;
  /// * `validating` - Validating * `ready` - Ready * `applied` - Applied * `failed` - Failed
  @BuiltValueEnumConst(wireName: r'applied')
  static const ImportBatchStatusEnum applied = _$applied;
  /// * `validating` - Validating * `ready` - Ready * `applied` - Applied * `failed` - Failed
  @BuiltValueEnumConst(wireName: r'failed')
  static const ImportBatchStatusEnum failed = _$failed;

  static Serializer<ImportBatchStatusEnum> get serializer => _$importBatchStatusEnumSerializer;

  const ImportBatchStatusEnum._(String name): super(name);

  static BuiltSet<ImportBatchStatusEnum> get values => _$values;
  static ImportBatchStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class ImportBatchStatusEnumMixin = Object with _$ImportBatchStatusEnumMixin;
