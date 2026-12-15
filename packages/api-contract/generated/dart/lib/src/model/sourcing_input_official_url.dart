//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'dart:core';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';
import 'package:one_of/one_of.dart';

part 'sourcing_input_official_url.g.dart';

/// SourcingInputOfficialUrl
@BuiltValue()
abstract class SourcingInputOfficialUrl implements Built<SourcingInputOfficialUrl, SourcingInputOfficialUrlBuilder> {
  /// One Of [String]
  OneOf get oneOf;

  SourcingInputOfficialUrl._();

  factory SourcingInputOfficialUrl([void updates(SourcingInputOfficialUrlBuilder b)]) = _$SourcingInputOfficialUrl;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SourcingInputOfficialUrlBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<SourcingInputOfficialUrl> get serializer => _$SourcingInputOfficialUrlSerializer();
}

class _$SourcingInputOfficialUrlSerializer implements PrimitiveSerializer<SourcingInputOfficialUrl> {
  @override
  final Iterable<Type> types = const [SourcingInputOfficialUrl, _$SourcingInputOfficialUrl];

  @override
  final String wireName = r'SourcingInputOfficialUrl';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    SourcingInputOfficialUrl object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
  }

  @override
  Object serialize(
    Serializers serializers,
    SourcingInputOfficialUrl object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final oneOf = object.oneOf;
    return serializers.serialize(oneOf.value, specifiedType: FullType(oneOf.valueType))!;
  }

  @override
  SourcingInputOfficialUrl deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SourcingInputOfficialUrlBuilder();
    Object? oneOfDataSrc;
    final targetType = const FullType(OneOf, [FullType(String), FullType(String), ]);
    oneOfDataSrc = serialized;
    result.oneOf = serializers.deserialize(oneOfDataSrc, specifiedType: targetType) as OneOf;
    return result.build();
  }
}
