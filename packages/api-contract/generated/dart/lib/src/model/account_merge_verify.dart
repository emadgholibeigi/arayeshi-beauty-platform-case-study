//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'account_merge_verify.g.dart';

/// AccountMergeVerify
///
/// Properties:
/// * [mergeId]
/// * [challengeId]
/// * [code]
@BuiltValue()
abstract class AccountMergeVerify implements Built<AccountMergeVerify, AccountMergeVerifyBuilder> {
  @BuiltValueField(wireName: r'merge_id')
  String get mergeId;

  @BuiltValueField(wireName: r'challenge_id')
  String get challengeId;

  @BuiltValueField(wireName: r'code')
  String get code;

  AccountMergeVerify._();

  factory AccountMergeVerify([void updates(AccountMergeVerifyBuilder b)]) = _$AccountMergeVerify;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(AccountMergeVerifyBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<AccountMergeVerify> get serializer => _$AccountMergeVerifySerializer();
}

class _$AccountMergeVerifySerializer implements PrimitiveSerializer<AccountMergeVerify> {
  @override
  final Iterable<Type> types = const [AccountMergeVerify, _$AccountMergeVerify];

  @override
  final String wireName = r'AccountMergeVerify';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    AccountMergeVerify object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'merge_id';
    yield serializers.serialize(
      object.mergeId,
      specifiedType: const FullType(String),
    );
    yield r'challenge_id';
    yield serializers.serialize(
      object.challengeId,
      specifiedType: const FullType(String),
    );
    yield r'code';
    yield serializers.serialize(
      object.code,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    AccountMergeVerify object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required AccountMergeVerifyBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'merge_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.mergeId = valueDes;
          break;
        case r'challenge_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.challengeId = valueDes;
          break;
        case r'code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.code = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  AccountMergeVerify deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = AccountMergeVerifyBuilder();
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
