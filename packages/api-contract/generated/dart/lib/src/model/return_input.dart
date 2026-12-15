//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/requested_resolution_enum.dart';
import 'package:arayeshi_api/src/model/return_item_input.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'return_input.g.dart';

/// ReturnInput
///
/// Properties:
/// * [orderPublicNumber]
/// * [reasonCode]
/// * [description]
/// * [requestedResolution]
/// * [items]
@BuiltValue()
abstract class ReturnInput implements Built<ReturnInput, ReturnInputBuilder> {
  @BuiltValueField(wireName: r'order_public_number')
  String get orderPublicNumber;

  @BuiltValueField(wireName: r'reason_code')
  String get reasonCode;

  @BuiltValueField(wireName: r'description')
  String get description;

  @BuiltValueField(wireName: r'requested_resolution')
  RequestedResolutionEnum? get requestedResolution;
  // enum requestedResolutionEnum {  source_refund,  wallet_credit,  replacement,  };

  @BuiltValueField(wireName: r'items')
  BuiltList<ReturnItemInput> get items;

  ReturnInput._();

  factory ReturnInput([void updates(ReturnInputBuilder b)]) = _$ReturnInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ReturnInputBuilder b) => b
      ..requestedResolution = RequestedResolutionEnum.sourceRefund;

  @BuiltValueSerializer(custom: true)
  static Serializer<ReturnInput> get serializer => _$ReturnInputSerializer();
}

class _$ReturnInputSerializer implements PrimitiveSerializer<ReturnInput> {
  @override
  final Iterable<Type> types = const [ReturnInput, _$ReturnInput];

  @override
  final String wireName = r'ReturnInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ReturnInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'order_public_number';
    yield serializers.serialize(
      object.orderPublicNumber,
      specifiedType: const FullType(String),
    );
    yield r'reason_code';
    yield serializers.serialize(
      object.reasonCode,
      specifiedType: const FullType(String),
    );
    yield r'description';
    yield serializers.serialize(
      object.description,
      specifiedType: const FullType(String),
    );
    if (object.requestedResolution != null) {
      yield r'requested_resolution';
      yield serializers.serialize(
        object.requestedResolution,
        specifiedType: const FullType(RequestedResolutionEnum),
      );
    }
    yield r'items';
    yield serializers.serialize(
      object.items,
      specifiedType: const FullType(BuiltList, [FullType(ReturnItemInput)]),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    ReturnInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ReturnInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'order_public_number':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.orderPublicNumber = valueDes;
          break;
        case r'reason_code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.reasonCode = valueDes;
          break;
        case r'description':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.description = valueDes;
          break;
        case r'requested_resolution':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(RequestedResolutionEnum),
          ) as RequestedResolutionEnum?;
          if (valueDes == null) continue;
          result.requestedResolution = valueDes;
          break;
        case r'items':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(ReturnItemInput)]),
          ) as BuiltList<ReturnItemInput>;
          result.items.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ReturnInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ReturnInputBuilder();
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
