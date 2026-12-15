//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'patched_cart_line_update.g.dart';

/// PatchedCartLineUpdate
///
/// Properties:
/// * [quantity]
@BuiltValue()
abstract class PatchedCartLineUpdate implements Built<PatchedCartLineUpdate, PatchedCartLineUpdateBuilder> {
  @BuiltValueField(wireName: r'quantity')
  int? get quantity;

  PatchedCartLineUpdate._();

  factory PatchedCartLineUpdate([void updates(PatchedCartLineUpdateBuilder b)]) = _$PatchedCartLineUpdate;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(PatchedCartLineUpdateBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<PatchedCartLineUpdate> get serializer => _$PatchedCartLineUpdateSerializer();
}

class _$PatchedCartLineUpdateSerializer implements PrimitiveSerializer<PatchedCartLineUpdate> {
  @override
  final Iterable<Type> types = const [PatchedCartLineUpdate, _$PatchedCartLineUpdate];

  @override
  final String wireName = r'PatchedCartLineUpdate';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    PatchedCartLineUpdate object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    if (object.quantity != null) {
      yield r'quantity';
      yield serializers.serialize(
        object.quantity,
        specifiedType: const FullType(int),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    PatchedCartLineUpdate object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required PatchedCartLineUpdateBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'quantity':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(int),
          ) as int?;
          if (valueDes == null) continue;
          result.quantity = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  PatchedCartLineUpdate deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = PatchedCartLineUpdateBuilder();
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
