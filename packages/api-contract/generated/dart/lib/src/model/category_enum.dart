//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'category_enum.g.dart';

class CategoryEnum extends EnumClass {

  /// * `order` - order * `payment` - payment * `shipping` - shipping * `return` - return * `product` - product * `authenticity` - authenticity * `account` - account * `seller` - seller * `finance` - finance * `sourcing` - sourcing * `technical` - technical * `privacy` - privacy
  @BuiltValueEnumConst(wireName: r'order')
  static const CategoryEnum order = _$order;
  /// * `order` - order * `payment` - payment * `shipping` - shipping * `return` - return * `product` - product * `authenticity` - authenticity * `account` - account * `seller` - seller * `finance` - finance * `sourcing` - sourcing * `technical` - technical * `privacy` - privacy
  @BuiltValueEnumConst(wireName: r'payment')
  static const CategoryEnum payment = _$payment;
  /// * `order` - order * `payment` - payment * `shipping` - shipping * `return` - return * `product` - product * `authenticity` - authenticity * `account` - account * `seller` - seller * `finance` - finance * `sourcing` - sourcing * `technical` - technical * `privacy` - privacy
  @BuiltValueEnumConst(wireName: r'shipping')
  static const CategoryEnum shipping = _$shipping;
  /// * `order` - order * `payment` - payment * `shipping` - shipping * `return` - return * `product` - product * `authenticity` - authenticity * `account` - account * `seller` - seller * `finance` - finance * `sourcing` - sourcing * `technical` - technical * `privacy` - privacy
  @BuiltValueEnumConst(wireName: r'return')
  static const CategoryEnum return_ = _$return_;
  /// * `order` - order * `payment` - payment * `shipping` - shipping * `return` - return * `product` - product * `authenticity` - authenticity * `account` - account * `seller` - seller * `finance` - finance * `sourcing` - sourcing * `technical` - technical * `privacy` - privacy
  @BuiltValueEnumConst(wireName: r'product')
  static const CategoryEnum product = _$product;
  /// * `order` - order * `payment` - payment * `shipping` - shipping * `return` - return * `product` - product * `authenticity` - authenticity * `account` - account * `seller` - seller * `finance` - finance * `sourcing` - sourcing * `technical` - technical * `privacy` - privacy
  @BuiltValueEnumConst(wireName: r'authenticity')
  static const CategoryEnum authenticity = _$authenticity;
  /// * `order` - order * `payment` - payment * `shipping` - shipping * `return` - return * `product` - product * `authenticity` - authenticity * `account` - account * `seller` - seller * `finance` - finance * `sourcing` - sourcing * `technical` - technical * `privacy` - privacy
  @BuiltValueEnumConst(wireName: r'account')
  static const CategoryEnum account = _$account;
  /// * `order` - order * `payment` - payment * `shipping` - shipping * `return` - return * `product` - product * `authenticity` - authenticity * `account` - account * `seller` - seller * `finance` - finance * `sourcing` - sourcing * `technical` - technical * `privacy` - privacy
  @BuiltValueEnumConst(wireName: r'seller')
  static const CategoryEnum seller = _$seller;
  /// * `order` - order * `payment` - payment * `shipping` - shipping * `return` - return * `product` - product * `authenticity` - authenticity * `account` - account * `seller` - seller * `finance` - finance * `sourcing` - sourcing * `technical` - technical * `privacy` - privacy
  @BuiltValueEnumConst(wireName: r'finance')
  static const CategoryEnum finance = _$finance;
  /// * `order` - order * `payment` - payment * `shipping` - shipping * `return` - return * `product` - product * `authenticity` - authenticity * `account` - account * `seller` - seller * `finance` - finance * `sourcing` - sourcing * `technical` - technical * `privacy` - privacy
  @BuiltValueEnumConst(wireName: r'sourcing')
  static const CategoryEnum sourcing = _$sourcing;
  /// * `order` - order * `payment` - payment * `shipping` - shipping * `return` - return * `product` - product * `authenticity` - authenticity * `account` - account * `seller` - seller * `finance` - finance * `sourcing` - sourcing * `technical` - technical * `privacy` - privacy
  @BuiltValueEnumConst(wireName: r'technical')
  static const CategoryEnum technical = _$technical;
  /// * `order` - order * `payment` - payment * `shipping` - shipping * `return` - return * `product` - product * `authenticity` - authenticity * `account` - account * `seller` - seller * `finance` - finance * `sourcing` - sourcing * `technical` - technical * `privacy` - privacy
  @BuiltValueEnumConst(wireName: r'privacy')
  static const CategoryEnum privacy = _$privacy;

  static Serializer<CategoryEnum> get serializer => _$categoryEnumSerializer;

  const CategoryEnum._(String name): super(name);

  static BuiltSet<CategoryEnum> get values => _$values;
  static CategoryEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class CategoryEnumMixin = Object with _$CategoryEnumMixin;
