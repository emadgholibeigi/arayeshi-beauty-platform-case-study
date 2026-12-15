//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'event_enum.g.dart';

class EventEnum extends EnumClass {

  /// * `view` - view * `search` - search * `click` - click * `wishlist` - wishlist * `cart_add` - cart_add * `purchase` - purchase * `rating` - rating * `return` - return * `hide` - hide * `not_interested` - not_interested
  @BuiltValueEnumConst(wireName: r'view')
  static const EventEnum view = _$view;
  /// * `view` - view * `search` - search * `click` - click * `wishlist` - wishlist * `cart_add` - cart_add * `purchase` - purchase * `rating` - rating * `return` - return * `hide` - hide * `not_interested` - not_interested
  @BuiltValueEnumConst(wireName: r'search')
  static const EventEnum search = _$search;
  /// * `view` - view * `search` - search * `click` - click * `wishlist` - wishlist * `cart_add` - cart_add * `purchase` - purchase * `rating` - rating * `return` - return * `hide` - hide * `not_interested` - not_interested
  @BuiltValueEnumConst(wireName: r'click')
  static const EventEnum click = _$click;
  /// * `view` - view * `search` - search * `click` - click * `wishlist` - wishlist * `cart_add` - cart_add * `purchase` - purchase * `rating` - rating * `return` - return * `hide` - hide * `not_interested` - not_interested
  @BuiltValueEnumConst(wireName: r'wishlist')
  static const EventEnum wishlist = _$wishlist;
  /// * `view` - view * `search` - search * `click` - click * `wishlist` - wishlist * `cart_add` - cart_add * `purchase` - purchase * `rating` - rating * `return` - return * `hide` - hide * `not_interested` - not_interested
  @BuiltValueEnumConst(wireName: r'cart_add')
  static const EventEnum cartAdd = _$cartAdd;
  /// * `view` - view * `search` - search * `click` - click * `wishlist` - wishlist * `cart_add` - cart_add * `purchase` - purchase * `rating` - rating * `return` - return * `hide` - hide * `not_interested` - not_interested
  @BuiltValueEnumConst(wireName: r'purchase')
  static const EventEnum purchase = _$purchase;
  /// * `view` - view * `search` - search * `click` - click * `wishlist` - wishlist * `cart_add` - cart_add * `purchase` - purchase * `rating` - rating * `return` - return * `hide` - hide * `not_interested` - not_interested
  @BuiltValueEnumConst(wireName: r'rating')
  static const EventEnum rating = _$rating;
  /// * `view` - view * `search` - search * `click` - click * `wishlist` - wishlist * `cart_add` - cart_add * `purchase` - purchase * `rating` - rating * `return` - return * `hide` - hide * `not_interested` - not_interested
  @BuiltValueEnumConst(wireName: r'return')
  static const EventEnum return_ = _$return_;
  /// * `view` - view * `search` - search * `click` - click * `wishlist` - wishlist * `cart_add` - cart_add * `purchase` - purchase * `rating` - rating * `return` - return * `hide` - hide * `not_interested` - not_interested
  @BuiltValueEnumConst(wireName: r'hide')
  static const EventEnum hide_ = _$hide_;
  /// * `view` - view * `search` - search * `click` - click * `wishlist` - wishlist * `cart_add` - cart_add * `purchase` - purchase * `rating` - rating * `return` - return * `hide` - hide * `not_interested` - not_interested
  @BuiltValueEnumConst(wireName: r'not_interested')
  static const EventEnum notInterested = _$notInterested;

  static Serializer<EventEnum> get serializer => _$eventEnumSerializer;

  const EventEnum._(String name): super(name);

  static BuiltSet<EventEnum> get values => _$values;
  static EventEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class EventEnumMixin = Object with _$EventEnumMixin;
