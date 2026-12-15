//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'bundle_input.g.dart';

/// BundleInput
///
/// Properties:
/// * [bundleId]
/// * [offers] - Map each bundle SKU UUID to the exact selected offer UUID.
@BuiltValue()
abstract class BundleInput implements Built<BundleInput, BundleInputBuilder> {
  @BuiltValueField(wireName: r'bundle_id')
  String get bundleId;

  /// Map each bundle SKU UUID to the exact selected offer UUID.
  @BuiltValueField(wireName: r'offers')
  BuiltMap<String, String> get offers;

  BundleInput._();

  factory BundleInput([void updates(BundleInputBuilder b)]) = _$BundleInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(BundleInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<BundleInput> get serializer => _$BundleInputSerializer();
}

class _$BundleInputSerializer implements PrimitiveSerializer<BundleInput> {
  @override
  final Iterable<Type> types = const [BundleInput, _$BundleInput];

  @override
  final String wireName = r'BundleInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    BundleInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'bundle_id';
    yield serializers.serialize(
      object.bundleId,
      specifiedType: const FullType(String),
    );
    yield r'offers';
    yield serializers.serialize(
      object.offers,
      specifiedType: const FullType(BuiltMap, [FullType(String), FullType(String)]),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    BundleInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required BundleInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'bundle_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.bundleId = valueDes;
          break;
        case r'offers':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltMap, [FullType(String), FullType(String)]),
          ) as BuiltMap<String, String>;
          result.offers.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  BundleInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = BundleInputBuilder();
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
