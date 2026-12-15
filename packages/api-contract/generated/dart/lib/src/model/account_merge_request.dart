//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'account_merge_request.g.dart';

/// AccountMergeRequest
///
/// Properties:
/// * [identifier]
@BuiltValue()
abstract class AccountMergeRequest implements Built<AccountMergeRequest, AccountMergeRequestBuilder> {
  @BuiltValueField(wireName: r'identifier')
  String get identifier;

  AccountMergeRequest._();

  factory AccountMergeRequest([void updates(AccountMergeRequestBuilder b)]) = _$AccountMergeRequest;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(AccountMergeRequestBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<AccountMergeRequest> get serializer => _$AccountMergeRequestSerializer();
}

class _$AccountMergeRequestSerializer implements PrimitiveSerializer<AccountMergeRequest> {
  @override
  final Iterable<Type> types = const [AccountMergeRequest, _$AccountMergeRequest];

  @override
  final String wireName = r'AccountMergeRequest';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    AccountMergeRequest object, {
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
    AccountMergeRequest object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required AccountMergeRequestBuilder result,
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
  AccountMergeRequest deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = AccountMergeRequestBuilder();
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
