//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/checkout_consent_output.dart';
import 'package:arayeshi_api/src/model/checkout_line_output.dart';
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/destination_output.dart';
import 'package:arayeshi_api/src/model/checkout_totals.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'checkout_output.g.dart';

/// CheckoutOutput
///
/// Properties:
/// * [id]
/// * [cartId]
/// * [status]
/// * [currency]
/// * [quoteVersion]
/// * [calculationVersion]
/// * [expiresAt]
/// * [changes]
/// * [changesAccepted]
/// * [shippingSelections]
/// * [totals]
/// * [lines]
/// * [consents]
/// * [destination]
@BuiltValue()
abstract class CheckoutOutput implements Built<CheckoutOutput, CheckoutOutputBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'cart_id')
  String get cartId;

  @BuiltValueField(wireName: r'status')
  String get status;

  @BuiltValueField(wireName: r'currency')
  String get currency;

  @BuiltValueField(wireName: r'quote_version')
  int get quoteVersion;

  @BuiltValueField(wireName: r'calculation_version')
  String get calculationVersion;

  @BuiltValueField(wireName: r'expires_at')
  DateTime get expiresAt;

  @BuiltValueField(wireName: r'changes')
  BuiltList<BuiltMap<String, JsonObject?>> get changes;

  @BuiltValueField(wireName: r'changes_accepted')
  bool get changesAccepted;

  @BuiltValueField(wireName: r'shipping_selections')
  BuiltMap<String, JsonObject?> get shippingSelections;

  @BuiltValueField(wireName: r'totals')
  CheckoutTotals get totals;

  @BuiltValueField(wireName: r'lines')
  BuiltList<CheckoutLineOutput> get lines;

  @BuiltValueField(wireName: r'consents')
  BuiltList<CheckoutConsentOutput> get consents;

  @BuiltValueField(wireName: r'destination')
  DestinationOutput? get destination;

  CheckoutOutput._();

  factory CheckoutOutput([void updates(CheckoutOutputBuilder b)]) = _$CheckoutOutput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(CheckoutOutputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<CheckoutOutput> get serializer => _$CheckoutOutputSerializer();
}

class _$CheckoutOutputSerializer implements PrimitiveSerializer<CheckoutOutput> {
  @override
  final Iterable<Type> types = const [CheckoutOutput, _$CheckoutOutput];

  @override
  final String wireName = r'CheckoutOutput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    CheckoutOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'id';
    yield serializers.serialize(
      object.id,
      specifiedType: const FullType(String),
    );
    yield r'cart_id';
    yield serializers.serialize(
      object.cartId,
      specifiedType: const FullType(String),
    );
    yield r'status';
    yield serializers.serialize(
      object.status,
      specifiedType: const FullType(String),
    );
    yield r'currency';
    yield serializers.serialize(
      object.currency,
      specifiedType: const FullType(String),
    );
    yield r'quote_version';
    yield serializers.serialize(
      object.quoteVersion,
      specifiedType: const FullType(int),
    );
    yield r'calculation_version';
    yield serializers.serialize(
      object.calculationVersion,
      specifiedType: const FullType(String),
    );
    yield r'expires_at';
    yield serializers.serialize(
      object.expiresAt,
      specifiedType: const FullType(DateTime),
    );
    yield r'changes';
    yield serializers.serialize(
      object.changes,
      specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
    );
    yield r'changes_accepted';
    yield serializers.serialize(
      object.changesAccepted,
      specifiedType: const FullType(bool),
    );
    yield r'shipping_selections';
    yield serializers.serialize(
      object.shippingSelections,
      specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
    );
    yield r'totals';
    yield serializers.serialize(
      object.totals,
      specifiedType: const FullType(CheckoutTotals),
    );
    yield r'lines';
    yield serializers.serialize(
      object.lines,
      specifiedType: const FullType(BuiltList, [FullType(CheckoutLineOutput)]),
    );
    yield r'consents';
    yield serializers.serialize(
      object.consents,
      specifiedType: const FullType(BuiltList, [FullType(CheckoutConsentOutput)]),
    );
    if (object.destination != null) {
      yield r'destination';
      yield serializers.serialize(
        object.destination,
        specifiedType: const FullType(DestinationOutput),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    CheckoutOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required CheckoutOutputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.id = valueDes;
          break;
        case r'cart_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.cartId = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.status = valueDes;
          break;
        case r'currency':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.currency = valueDes;
          break;
        case r'quote_version':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.quoteVersion = valueDes;
          break;
        case r'calculation_version':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.calculationVersion = valueDes;
          break;
        case r'expires_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.expiresAt = valueDes;
          break;
        case r'changes':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
          ) as BuiltList<BuiltMap<String, JsonObject?>>;
          result.changes.replace(valueDes);
          break;
        case r'changes_accepted':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(bool),
          ) as bool;
          result.changesAccepted = valueDes;
          break;
        case r'shipping_selections':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>;
          result.shippingSelections.replace(valueDes);
          break;
        case r'totals':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(CheckoutTotals),
          ) as CheckoutTotals;
          result.totals.replace(valueDes);
          break;
        case r'lines':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(CheckoutLineOutput)]),
          ) as BuiltList<CheckoutLineOutput>;
          result.lines.replace(valueDes);
          break;
        case r'consents':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(CheckoutConsentOutput)]),
          ) as BuiltList<CheckoutConsentOutput>;
          result.consents.replace(valueDes);
          break;
        case r'destination':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DestinationOutput),
          ) as DestinationOutput?;
          if (valueDes == null) continue;
          result.destination.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  CheckoutOutput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = CheckoutOutputBuilder();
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
