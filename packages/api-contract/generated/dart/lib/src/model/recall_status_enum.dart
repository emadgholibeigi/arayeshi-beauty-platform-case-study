//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'recall_status_enum.g.dart';

class RecallStatusEnum extends EnumClass {

  /// * `draft` - Draft * `active` - Active * `closed` - Closed
  @BuiltValueEnumConst(wireName: r'draft')
  static const RecallStatusEnum draft = _$draft;
  /// * `draft` - Draft * `active` - Active * `closed` - Closed
  @BuiltValueEnumConst(wireName: r'active')
  static const RecallStatusEnum active = _$active;
  /// * `draft` - Draft * `active` - Active * `closed` - Closed
  @BuiltValueEnumConst(wireName: r'closed')
  static const RecallStatusEnum closed = _$closed;

  static Serializer<RecallStatusEnum> get serializer => _$recallStatusEnumSerializer;

  const RecallStatusEnum._(String name): super(name);

  static BuiltSet<RecallStatusEnum> get values => _$values;
  static RecallStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class RecallStatusEnumMixin = Object with _$RecallStatusEnumMixin;
