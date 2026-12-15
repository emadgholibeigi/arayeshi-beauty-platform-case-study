//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'webhook_status_enum.g.dart';

class WebhookStatusEnum extends EnumClass {

  /// * `captured` - captured * `failed` - failed * `cancelled` - cancelled * `authorized` - authorized * `pending` - pending * `unknown` - unknown
  @BuiltValueEnumConst(wireName: r'captured')
  static const WebhookStatusEnum captured = _$captured;
  /// * `captured` - captured * `failed` - failed * `cancelled` - cancelled * `authorized` - authorized * `pending` - pending * `unknown` - unknown
  @BuiltValueEnumConst(wireName: r'failed')
  static const WebhookStatusEnum failed = _$failed;
  /// * `captured` - captured * `failed` - failed * `cancelled` - cancelled * `authorized` - authorized * `pending` - pending * `unknown` - unknown
  @BuiltValueEnumConst(wireName: r'cancelled')
  static const WebhookStatusEnum cancelled = _$cancelled;
  /// * `captured` - captured * `failed` - failed * `cancelled` - cancelled * `authorized` - authorized * `pending` - pending * `unknown` - unknown
  @BuiltValueEnumConst(wireName: r'authorized')
  static const WebhookStatusEnum authorized = _$authorized;
  /// * `captured` - captured * `failed` - failed * `cancelled` - cancelled * `authorized` - authorized * `pending` - pending * `unknown` - unknown
  @BuiltValueEnumConst(wireName: r'pending')
  static const WebhookStatusEnum pending = _$pending;
  /// * `captured` - captured * `failed` - failed * `cancelled` - cancelled * `authorized` - authorized * `pending` - pending * `unknown` - unknown
  @BuiltValueEnumConst(wireName: r'unknown')
  static const WebhookStatusEnum unknown = _$unknown;

  static Serializer<WebhookStatusEnum> get serializer => _$webhookStatusEnumSerializer;

  const WebhookStatusEnum._(String name): super(name);

  static BuiltSet<WebhookStatusEnum> get values => _$values;
  static WebhookStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class WebhookStatusEnumMixin = Object with _$WebhookStatusEnumMixin;
