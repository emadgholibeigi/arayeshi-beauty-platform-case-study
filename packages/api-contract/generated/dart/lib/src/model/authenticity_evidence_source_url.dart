//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'dart:core';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';
import 'package:one_of/one_of.dart';

part 'authenticity_evidence_source_url.g.dart';

/// AuthenticityEvidenceSourceUrl
@BuiltValue()
abstract class AuthenticityEvidenceSourceUrl implements Built<AuthenticityEvidenceSourceUrl, AuthenticityEvidenceSourceUrlBuilder> {
  /// One Of [String]
  OneOf get oneOf;

  AuthenticityEvidenceSourceUrl._();

  factory AuthenticityEvidenceSourceUrl([void updates(AuthenticityEvidenceSourceUrlBuilder b)]) = _$AuthenticityEvidenceSourceUrl;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(AuthenticityEvidenceSourceUrlBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<AuthenticityEvidenceSourceUrl> get serializer => _$AuthenticityEvidenceSourceUrlSerializer();
}

class _$AuthenticityEvidenceSourceUrlSerializer implements PrimitiveSerializer<AuthenticityEvidenceSourceUrl> {
  @override
  final Iterable<Type> types = const [AuthenticityEvidenceSourceUrl, _$AuthenticityEvidenceSourceUrl];

  @override
  final String wireName = r'AuthenticityEvidenceSourceUrl';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    AuthenticityEvidenceSourceUrl object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
  }

  @override
  Object serialize(
    Serializers serializers,
    AuthenticityEvidenceSourceUrl object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final oneOf = object.oneOf;
    return serializers.serialize(oneOf.value, specifiedType: FullType(oneOf.valueType))!;
  }

  @override
  AuthenticityEvidenceSourceUrl deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = AuthenticityEvidenceSourceUrlBuilder();
    Object? oneOfDataSrc;
    final targetType = const FullType(OneOf, [FullType(String), FullType(String), ]);
    oneOfDataSrc = serialized;
    result.oneOf = serializers.deserialize(oneOfDataSrc, specifiedType: targetType) as OneOf;
    return result.build();
  }
}
