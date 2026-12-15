//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'search_index_run_status_enum.g.dart';

class SearchIndexRunStatusEnum extends EnumClass {

  /// * `running` - Running * `ready` - Ready * `failed` - Failed * `superseded` - Superseded
  @BuiltValueEnumConst(wireName: r'running')
  static const SearchIndexRunStatusEnum running = _$running;
  /// * `running` - Running * `ready` - Ready * `failed` - Failed * `superseded` - Superseded
  @BuiltValueEnumConst(wireName: r'ready')
  static const SearchIndexRunStatusEnum ready = _$ready;
  /// * `running` - Running * `ready` - Ready * `failed` - Failed * `superseded` - Superseded
  @BuiltValueEnumConst(wireName: r'failed')
  static const SearchIndexRunStatusEnum failed = _$failed;
  /// * `running` - Running * `ready` - Ready * `failed` - Failed * `superseded` - Superseded
  @BuiltValueEnumConst(wireName: r'superseded')
  static const SearchIndexRunStatusEnum superseded = _$superseded;

  static Serializer<SearchIndexRunStatusEnum> get serializer => _$searchIndexRunStatusEnumSerializer;

  const SearchIndexRunStatusEnum._(String name): super(name);

  static BuiltSet<SearchIndexRunStatusEnum> get values => _$values;
  static SearchIndexRunStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class SearchIndexRunStatusEnumMixin = Object with _$SearchIndexRunStatusEnumMixin;
