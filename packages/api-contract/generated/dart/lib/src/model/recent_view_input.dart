//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'recent_view_input.g.dart';

/// RecentViewInput
///
/// Properties:
/// * [product]
@BuiltValue()
abstract class RecentViewInput implements Built<RecentViewInput, RecentViewInputBuilder> {
  @BuiltValueField(wireName: r'product')
  String get product;

  RecentViewInput._();

  factory RecentViewInput([void updates(RecentViewInputBuilder b)]) = _$RecentViewInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(RecentViewInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<RecentViewInput> get serializer => _$RecentViewInputSerializer();
}

class _$RecentViewInputSerializer implements PrimitiveSerializer<RecentViewInput> {
  @override
  final Iterable<Type> types = const [RecentViewInput, _$RecentViewInput];

  @override
  final String wireName = r'RecentViewInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    RecentViewInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'product';
    yield serializers.serialize(
      object.product,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    RecentViewInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required RecentViewInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'product':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.product = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  RecentViewInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = RecentViewInputBuilder();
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
