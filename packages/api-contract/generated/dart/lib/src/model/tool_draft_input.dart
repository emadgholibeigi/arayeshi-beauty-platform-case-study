//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/tool_name_enum.dart';
import 'package:built_collection/built_collection.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'tool_draft_input.g.dart';

/// ToolDraftInput
///
/// Properties:
/// * [conversationId]
/// * [toolName]
/// * [arguments]
@BuiltValue()
abstract class ToolDraftInput implements Built<ToolDraftInput, ToolDraftInputBuilder> {
  @BuiltValueField(wireName: r'conversation_id')
  String get conversationId;

  @BuiltValueField(wireName: r'tool_name')
  ToolNameEnum get toolName;
  // enum toolNameEnum {  draft_cart,  draft_sourcing,  draft_ticket,  order_status,  };

  @BuiltValueField(wireName: r'arguments')
  BuiltMap<String, JsonObject?> get arguments;

  ToolDraftInput._();

  factory ToolDraftInput([void updates(ToolDraftInputBuilder b)]) = _$ToolDraftInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ToolDraftInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ToolDraftInput> get serializer => _$ToolDraftInputSerializer();
}

class _$ToolDraftInputSerializer implements PrimitiveSerializer<ToolDraftInput> {
  @override
  final Iterable<Type> types = const [ToolDraftInput, _$ToolDraftInput];

  @override
  final String wireName = r'ToolDraftInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ToolDraftInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'conversation_id';
    yield serializers.serialize(
      object.conversationId,
      specifiedType: const FullType(String),
    );
    yield r'tool_name';
    yield serializers.serialize(
      object.toolName,
      specifiedType: const FullType(ToolNameEnum),
    );
    yield r'arguments';
    yield serializers.serialize(
      object.arguments,
      specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    ToolDraftInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ToolDraftInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'conversation_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.conversationId = valueDes;
          break;
        case r'tool_name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(ToolNameEnum),
          ) as ToolNameEnum;
          result.toolName = valueDes;
          break;
        case r'arguments':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>;
          result.arguments.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ToolDraftInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ToolDraftInputBuilder();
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
