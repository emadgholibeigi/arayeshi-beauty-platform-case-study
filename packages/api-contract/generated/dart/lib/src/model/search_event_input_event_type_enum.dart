//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'search_event_input_event_type_enum.g.dart';

class SearchEventInputEventTypeEnum extends EnumClass {

  /// * `search` - search * `zero_result` - zero_result * `suggestion` - suggestion * `filter` - filter * `click` - click * `compare` - compare * `wishlist` - wishlist
  @BuiltValueEnumConst(wireName: r'search')
  static const SearchEventInputEventTypeEnum search = _$search;
  /// * `search` - search * `zero_result` - zero_result * `suggestion` - suggestion * `filter` - filter * `click` - click * `compare` - compare * `wishlist` - wishlist
  @BuiltValueEnumConst(wireName: r'zero_result')
  static const SearchEventInputEventTypeEnum zeroResult = _$zeroResult;
  /// * `search` - search * `zero_result` - zero_result * `suggestion` - suggestion * `filter` - filter * `click` - click * `compare` - compare * `wishlist` - wishlist
  @BuiltValueEnumConst(wireName: r'suggestion')
  static const SearchEventInputEventTypeEnum suggestion = _$suggestion;
  /// * `search` - search * `zero_result` - zero_result * `suggestion` - suggestion * `filter` - filter * `click` - click * `compare` - compare * `wishlist` - wishlist
  @BuiltValueEnumConst(wireName: r'filter')
  static const SearchEventInputEventTypeEnum filter = _$filter;
  /// * `search` - search * `zero_result` - zero_result * `suggestion` - suggestion * `filter` - filter * `click` - click * `compare` - compare * `wishlist` - wishlist
  @BuiltValueEnumConst(wireName: r'click')
  static const SearchEventInputEventTypeEnum click = _$click;
  /// * `search` - search * `zero_result` - zero_result * `suggestion` - suggestion * `filter` - filter * `click` - click * `compare` - compare * `wishlist` - wishlist
  @BuiltValueEnumConst(wireName: r'compare')
  static const SearchEventInputEventTypeEnum compare = _$compare;
  /// * `search` - search * `zero_result` - zero_result * `suggestion` - suggestion * `filter` - filter * `click` - click * `compare` - compare * `wishlist` - wishlist
  @BuiltValueEnumConst(wireName: r'wishlist')
  static const SearchEventInputEventTypeEnum wishlist = _$wishlist;

  static Serializer<SearchEventInputEventTypeEnum> get serializer => _$searchEventInputEventTypeEnumSerializer;

  const SearchEventInputEventTypeEnum._(String name): super(name);

  static BuiltSet<SearchEventInputEventTypeEnum> get values => _$values;
  static SearchEventInputEventTypeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class SearchEventInputEventTypeEnumMixin = Object with _$SearchEventInputEventTypeEnumMixin;
