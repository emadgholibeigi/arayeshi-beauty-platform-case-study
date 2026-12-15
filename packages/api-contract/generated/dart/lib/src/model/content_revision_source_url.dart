//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'dart:core';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';
import 'package:one_of/one_of.dart';

part 'content_revision_source_url.g.dart';

/// ContentRevisionSourceUrl
@BuiltValue()
abstract class ContentRevisionSourceUrl implements Built<ContentRevisionSourceUrl, ContentRevisionSourceUrlBuilder> {
  /// One Of [String]
  OneOf get oneOf;

  ContentRevisionSourceUrl._();

  factory ContentRevisionSourceUrl([void updates(ContentRevisionSourceUrlBuilder b)]) = _$ContentRevisionSourceUrl;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ContentRevisionSourceUrlBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ContentRevisionSourceUrl> get serializer => _$ContentRevisionSourceUrlSerializer();
}

class _$ContentRevisionSourceUrlSerializer implements PrimitiveSerializer<ContentRevisionSourceUrl> {
  @override
  final Iterable<Type> types = const [ContentRevisionSourceUrl, _$ContentRevisionSourceUrl];

  @override
  final String wireName = r'ContentRevisionSourceUrl';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ContentRevisionSourceUrl object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
  }

  @override
  Object serialize(
    Serializers serializers,
    ContentRevisionSourceUrl object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final oneOf = object.oneOf;
    return serializers.serialize(oneOf.value, specifiedType: FullType(oneOf.valueType))!;
  }

  @override
  ContentRevisionSourceUrl deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ContentRevisionSourceUrlBuilder();
    Object? oneOfDataSrc;
    final targetType = const FullType(OneOf, [FullType(String), FullType(String), ]);
    oneOfDataSrc = serialized;
    result.oneOf = serializers.deserialize(oneOfDataSrc, specifiedType: targetType) as OneOf;
    return result.build();
  }
}
