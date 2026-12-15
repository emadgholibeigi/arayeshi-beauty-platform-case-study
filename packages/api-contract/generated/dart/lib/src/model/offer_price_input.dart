//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/currency_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'offer_price_input.g.dart';

/// OfferPriceInput
///
/// Properties:
/// * [listMinor]
/// * [saleMinor]
/// * [taxMinor]
/// * [currency]
/// * [startsAt]
/// * [endsAt]
/// * [sourceLabel]
/// * [observedAt]
@BuiltValue()
abstract class OfferPriceInput implements Built<OfferPriceInput, OfferPriceInputBuilder> {
  @BuiltValueField(wireName: r'list_minor')
  int get listMinor;

  @BuiltValueField(wireName: r'sale_minor')
  int get saleMinor;

  @BuiltValueField(wireName: r'tax_minor')
  int? get taxMinor;

  @BuiltValueField(wireName: r'currency')
  CurrencyEnum get currency;
  // enum currencyEnum {  IRR,  USD,  EUR,  AED,  };

  @BuiltValueField(wireName: r'starts_at')
  DateTime get startsAt;

  @BuiltValueField(wireName: r'ends_at')
  DateTime? get endsAt;

  @BuiltValueField(wireName: r'source_label')
  String get sourceLabel;

  @BuiltValueField(wireName: r'observed_at')
  DateTime get observedAt;

  OfferPriceInput._();

  factory OfferPriceInput([void updates(OfferPriceInputBuilder b)]) = _$OfferPriceInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(OfferPriceInputBuilder b) => b
      ..taxMinor = 0;

  @BuiltValueSerializer(custom: true)
  static Serializer<OfferPriceInput> get serializer => _$OfferPriceInputSerializer();
}

class _$OfferPriceInputSerializer implements PrimitiveSerializer<OfferPriceInput> {
  @override
  final Iterable<Type> types = const [OfferPriceInput, _$OfferPriceInput];

  @override
  final String wireName = r'OfferPriceInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    OfferPriceInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'list_minor';
    yield serializers.serialize(
      object.listMinor,
      specifiedType: const FullType(int),
    );
    yield r'sale_minor';
    yield serializers.serialize(
      object.saleMinor,
      specifiedType: const FullType(int),
    );
    if (object.taxMinor != null) {
      yield r'tax_minor';
      yield serializers.serialize(
        object.taxMinor,
        specifiedType: const FullType(int),
      );
    }
    yield r'currency';
    yield serializers.serialize(
      object.currency,
      specifiedType: const FullType(CurrencyEnum),
    );
    yield r'starts_at';
    yield serializers.serialize(
      object.startsAt,
      specifiedType: const FullType(DateTime),
    );
    if (object.endsAt != null) {
      yield r'ends_at';
      yield serializers.serialize(
        object.endsAt,
        specifiedType: const FullType.nullable(DateTime),
      );
    }
    yield r'source_label';
    yield serializers.serialize(
      object.sourceLabel,
      specifiedType: const FullType(String),
    );
    yield r'observed_at';
    yield serializers.serialize(
      object.observedAt,
      specifiedType: const FullType(DateTime),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    OfferPriceInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required OfferPriceInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'list_minor':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.listMinor = valueDes;
          break;
        case r'sale_minor':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.saleMinor = valueDes;
          break;
        case r'tax_minor':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(int),
          ) as int?;
          if (valueDes == null) continue;
          result.taxMinor = valueDes;
          break;
        case r'currency':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(CurrencyEnum),
          ) as CurrencyEnum;
          result.currency = valueDes;
          break;
        case r'starts_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.startsAt = valueDes;
          break;
        case r'ends_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.endsAt = valueDes;
          break;
        case r'source_label':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.sourceLabel = valueDes;
          break;
        case r'observed_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.observedAt = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  OfferPriceInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = OfferPriceInputBuilder();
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
