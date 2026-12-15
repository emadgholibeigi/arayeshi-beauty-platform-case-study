//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/date.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'package_line_input.g.dart';

/// PackageLineInput
///
/// Properties:
/// * [orderLineId]
/// * [quantity]
/// * [lotCode]
/// * [serials]
/// * [expiryDate]
@BuiltValue()
abstract class PackageLineInput implements Built<PackageLineInput, PackageLineInputBuilder> {
  @BuiltValueField(wireName: r'order_line_id')
  String get orderLineId;

  @BuiltValueField(wireName: r'quantity')
  int get quantity;

  @BuiltValueField(wireName: r'lot_code')
  String? get lotCode;

  @BuiltValueField(wireName: r'serials')
  BuiltList<String>? get serials;

  @BuiltValueField(wireName: r'expiry_date')
  Date? get expiryDate;

  PackageLineInput._();

  factory PackageLineInput([void updates(PackageLineInputBuilder b)]) = _$PackageLineInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(PackageLineInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<PackageLineInput> get serializer => _$PackageLineInputSerializer();
}

class _$PackageLineInputSerializer implements PrimitiveSerializer<PackageLineInput> {
  @override
  final Iterable<Type> types = const [PackageLineInput, _$PackageLineInput];

  @override
  final String wireName = r'PackageLineInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    PackageLineInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'order_line_id';
    yield serializers.serialize(
      object.orderLineId,
      specifiedType: const FullType(String),
    );
    yield r'quantity';
    yield serializers.serialize(
      object.quantity,
      specifiedType: const FullType(int),
    );
    if (object.lotCode != null) {
      yield r'lot_code';
      yield serializers.serialize(
        object.lotCode,
        specifiedType: const FullType(String),
      );
    }
    if (object.serials != null) {
      yield r'serials';
      yield serializers.serialize(
        object.serials,
        specifiedType: const FullType(BuiltList, [FullType(String)]),
      );
    }
    if (object.expiryDate != null) {
      yield r'expiry_date';
      yield serializers.serialize(
        object.expiryDate,
        specifiedType: const FullType.nullable(Date),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    PackageLineInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required PackageLineInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'order_line_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.orderLineId = valueDes;
          break;
        case r'quantity':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.quantity = valueDes;
          break;
        case r'lot_code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.lotCode = valueDes;
          break;
        case r'serials':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BuiltList, [FullType(String)]),
          ) as BuiltList<String>?;
          if (valueDes == null) continue;
          result.serials.replace(valueDes);
          break;
        case r'expiry_date':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(Date),
          ) as Date?;
          if (valueDes == null) continue;
          result.expiryDate = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  PackageLineInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = PackageLineInputBuilder();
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
