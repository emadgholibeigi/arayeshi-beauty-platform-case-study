//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'destination_output.g.dart';

/// DestinationOutput
///
/// Properties:
/// * [countryCode]
/// * [regionCode]
/// * [city]
@BuiltValue()
abstract class DestinationOutput implements Built<DestinationOutput, DestinationOutputBuilder> {
  @BuiltValueField(wireName: r'country_code')
  String get countryCode;

  @BuiltValueField(wireName: r'region_code')
  String get regionCode;

  @BuiltValueField(wireName: r'city')
  String get city;

  DestinationOutput._();

  factory DestinationOutput([void updates(DestinationOutputBuilder b)]) = _$DestinationOutput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(DestinationOutputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<DestinationOutput> get serializer => _$DestinationOutputSerializer();
}

class _$DestinationOutputSerializer implements PrimitiveSerializer<DestinationOutput> {
  @override
  final Iterable<Type> types = const [DestinationOutput, _$DestinationOutput];

  @override
  final String wireName = r'DestinationOutput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    DestinationOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'country_code';
    yield serializers.serialize(
      object.countryCode,
      specifiedType: const FullType(String),
    );
    yield r'region_code';
    yield serializers.serialize(
      object.regionCode,
      specifiedType: const FullType(String),
    );
    yield r'city';
    yield serializers.serialize(
      object.city,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    DestinationOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required DestinationOutputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'country_code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.countryCode = valueDes;
          break;
        case r'region_code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.regionCode = valueDes;
          break;
        case r'city':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.city = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  DestinationOutput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = DestinationOutputBuilder();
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
