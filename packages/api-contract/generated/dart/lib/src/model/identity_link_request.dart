//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'identity_link_request.g.dart';

/// IdentityLinkRequest
///
/// Properties:
/// * [identifier]
@BuiltValue()
abstract class IdentityLinkRequest implements Built<IdentityLinkRequest, IdentityLinkRequestBuilder> {
  @BuiltValueField(wireName: r'identifier')
  String get identifier;

  IdentityLinkRequest._();

  factory IdentityLinkRequest([void updates(IdentityLinkRequestBuilder b)]) = _$IdentityLinkRequest;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(IdentityLinkRequestBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<IdentityLinkRequest> get serializer => _$IdentityLinkRequestSerializer();
}

class _$IdentityLinkRequestSerializer implements PrimitiveSerializer<IdentityLinkRequest> {
  @override
  final Iterable<Type> types = const [IdentityLinkRequest, _$IdentityLinkRequest];

  @override
  final String wireName = r'IdentityLinkRequest';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    IdentityLinkRequest object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'identifier';
    yield serializers.serialize(
      object.identifier,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    IdentityLinkRequest object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required IdentityLinkRequestBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'identifier':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.identifier = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  IdentityLinkRequest deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = IdentityLinkRequestBuilder();
    final serializedList = (serialized as Iterable<Object?>).toList();
    final unhandled = <Object?>[];
    _deserializeProperties(
      serializers,
      serialized,
      specifiedType: specifiedType,
      serializedList: serializedList,
      unhandled: unhandled,
      result: result,
    );
    return result.build();
  }
}
