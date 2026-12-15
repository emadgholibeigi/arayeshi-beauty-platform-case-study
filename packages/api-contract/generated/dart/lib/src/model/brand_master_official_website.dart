//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'dart:core';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';
import 'package:one_of/one_of.dart';

part 'brand_master_official_website.g.dart';

/// BrandMasterOfficialWebsite
@BuiltValue()
abstract class BrandMasterOfficialWebsite implements Built<BrandMasterOfficialWebsite, BrandMasterOfficialWebsiteBuilder> {
  /// One Of [String]
  OneOf get oneOf;

  BrandMasterOfficialWebsite._();

  factory BrandMasterOfficialWebsite([void updates(BrandMasterOfficialWebsiteBuilder b)]) = _$BrandMasterOfficialWebsite;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(BrandMasterOfficialWebsiteBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<BrandMasterOfficialWebsite> get serializer => _$BrandMasterOfficialWebsiteSerializer();
}

class _$BrandMasterOfficialWebsiteSerializer implements PrimitiveSerializer<BrandMasterOfficialWebsite> {
  @override
  final Iterable<Type> types = const [BrandMasterOfficialWebsite, _$BrandMasterOfficialWebsite];

  @override
  final String wireName = r'BrandMasterOfficialWebsite';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    BrandMasterOfficialWebsite object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
  }

  @override
  Object serialize(
    Serializers serializers,
    BrandMasterOfficialWebsite object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final oneOf = object.oneOf;
    return serializers.serialize(oneOf.value, specifiedType: FullType(oneOf.valueType))!;
  }

  @override
  BrandMasterOfficialWebsite deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = BrandMasterOfficialWebsiteBuilder();
    Object? oneOfDataSrc;
    final targetType = const FullType(OneOf, [FullType(String), FullType(String), ]);
    oneOfDataSrc = serialized;
    result.oneOf = serializers.deserialize(oneOfDataSrc, specifiedType: targetType) as OneOf;
    return result.build();
  }
}
