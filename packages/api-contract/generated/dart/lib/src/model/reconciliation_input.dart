//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/date.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'reconciliation_input.g.dart';

/// ReconciliationInput
///
/// Properties:
/// * [statementDate]
/// * [rows]
@BuiltValue()
abstract class ReconciliationInput implements Built<ReconciliationInput, ReconciliationInputBuilder> {
  @BuiltValueField(wireName: r'statement_date')
  Date get statementDate;

  @BuiltValueField(wireName: r'rows')
  BuiltList<BuiltMap<String, JsonObject?>>? get rows;

  ReconciliationInput._();

  factory ReconciliationInput([void updates(ReconciliationInputBuilder b)]) = _$ReconciliationInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ReconciliationInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ReconciliationInput> get serializer => _$ReconciliationInputSerializer();
}

class _$ReconciliationInputSerializer implements PrimitiveSerializer<ReconciliationInput> {
  @override
  final Iterable<Type> types = const [ReconciliationInput, _$ReconciliationInput];

  @override
  final String wireName = r'ReconciliationInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ReconciliationInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'statement_date';
    yield serializers.serialize(
      object.statementDate,
      specifiedType: const FullType(Date),
    );
    if (object.rows != null) {
      yield r'rows';
      yield serializers.serialize(
        object.rows,
        specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    ReconciliationInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ReconciliationInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'statement_date':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(Date),
          ) as Date;
          result.statementDate = valueDes;
          break;
        case r'rows':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
          ) as BuiltList<BuiltMap<String, JsonObject?>>?;
          if (valueDes == null) continue;
          result.rows.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ReconciliationInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ReconciliationInputBuilder();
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
