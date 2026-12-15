//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'event_type_enum.g.dart';

class EventTypeEnum extends EnumClass {

  /// * `search` - search * `zero_result` - zero_result * `suggestion` - suggestion * `filter` - filter * `click` - click * `compare` - compare * `wishlist` - wishlist
  @BuiltValueEnumConst(wireName: r'search')
  static const EventTypeEnum search = _$search;
  /// * `search` - search * `zero_result` - zero_result * `suggestion` - suggestion * `filter` - filter * `click` - click * `compare` - compare * `wishlist` - wishlist
  @BuiltValueEnumConst(wireName: r'zero_result')
  static const EventTypeEnum zeroResult = _$zeroResult;
  /// * `search` - search * `zero_result` - zero_result * `suggestion` - suggestion * `filter` - filter * `click` - click * `compare` - compare * `wishlist` - wishlist
  @BuiltValueEnumConst(wireName: r'suggestion')
  static const EventTypeEnum suggestion = _$suggestion;
  /// * `search` - search * `zero_result` - zero_result * `suggestion` - suggestion * `filter` - filter * `click` - click * `compare` - compare * `wishlist` - wishlist
  @BuiltValueEnumConst(wireName: r'filter')
  static const EventTypeEnum filter = _$filter;
  /// * `search` - search * `zero_result` - zero_result * `suggestion` - suggestion * `filter` - filter * `click` - click * `compare` - compare * `wishlist` - wishlist
  @BuiltValueEnumConst(wireName: r'click')
  static const EventTypeEnum click = _$click;
  /// * `search` - search * `zero_result` - zero_result * `suggestion` - suggestion * `filter` - filter * `click` - click * `compare` - compare * `wishlist` - wishlist
  @BuiltValueEnumConst(wireName: r'compare')
  static const EventTypeEnum compare = _$compare;
  /// * `search` - search * `zero_result` - zero_result * `suggestion` - suggestion * `filter` - filter * `click` - click * `compare` - compare * `wishlist` - wishlist
  @BuiltValueEnumConst(wireName: r'wishlist')
  static const EventTypeEnum wishlist = _$wishlist;

  static Serializer<EventTypeEnum> get serializer => _$eventTypeEnumSerializer;

  const EventTypeEnum._(String name): super(name);

  static BuiltSet<EventTypeEnum> get values => _$values;
  static EventTypeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class EventTypeEnumMixin = Object with _$EventTypeEnumMixin;
