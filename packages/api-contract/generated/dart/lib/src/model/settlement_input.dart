//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'settlement_input.g.dart';

/// SettlementInput
///
/// Properties:
/// * [statementId]
@BuiltValue()
abstract class SettlementInput implements Built<SettlementInput, SettlementInputBuilder> {
  @BuiltValueField(wireName: r'statement_id')
  String get statementId;

  SettlementInput._();

  factory SettlementInput([void updates(SettlementInputBuilder b)]) = _$SettlementInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SettlementInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<SettlementInput> get serializer => _$SettlementInputSerializer();
}

class _$SettlementInputSerializer implements PrimitiveSerializer<SettlementInput> {
  @override
  final Iterable<Type> types = const [SettlementInput, _$SettlementInput];

  @override
  final String wireName = r'SettlementInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    SettlementInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'statement_id';
    yield serializers.serialize(
      object.statementId,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    SettlementInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required SettlementInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'statement_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.statementId = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  SettlementInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SettlementInputBuilder();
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
