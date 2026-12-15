//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'kind_enum.g.dart';

class KindEnum extends EnumClass {

  /// * `official_brand` - Official brand * `regulator` - Regulator * `official_distributor` - Official distributor * `packaging` - Packaging * `licensed_provider` - Licensed provider * `open_data` - Open data * `expert` - Expert * `demo` - Synthetic demo
  @BuiltValueEnumConst(wireName: r'official_brand')
  static const KindEnum officialBrand = _$officialBrand;
  /// * `official_brand` - Official brand * `regulator` - Regulator * `official_distributor` - Official distributor * `packaging` - Packaging * `licensed_provider` - Licensed provider * `open_data` - Open data * `expert` - Expert * `demo` - Synthetic demo
  @BuiltValueEnumConst(wireName: r'regulator')
  static const KindEnum regulator = _$regulator;
  /// * `official_brand` - Official brand * `regulator` - Regulator * `official_distributor` - Official distributor * `packaging` - Packaging * `licensed_provider` - Licensed provider * `open_data` - Open data * `expert` - Expert * `demo` - Synthetic demo
  @BuiltValueEnumConst(wireName: r'official_distributor')
  static const KindEnum officialDistributor = _$officialDistributor;
  /// * `official_brand` - Official brand * `regulator` - Regulator * `official_distributor` - Official distributor * `packaging` - Packaging * `licensed_provider` - Licensed provider * `open_data` - Open data * `expert` - Expert * `demo` - Synthetic demo
  @BuiltValueEnumConst(wireName: r'packaging')
  static const KindEnum packaging = _$packaging;
  /// * `official_brand` - Official brand * `regulator` - Regulator * `official_distributor` - Official distributor * `packaging` - Packaging * `licensed_provider` - Licensed provider * `open_data` - Open data * `expert` - Expert * `demo` - Synthetic demo
  @BuiltValueEnumConst(wireName: r'licensed_provider')
  static const KindEnum licensedProvider = _$licensedProvider;
  /// * `official_brand` - Official brand * `regulator` - Regulator * `official_distributor` - Official distributor * `packaging` - Packaging * `licensed_provider` - Licensed provider * `open_data` - Open data * `expert` - Expert * `demo` - Synthetic demo
  @BuiltValueEnumConst(wireName: r'open_data')
  static const KindEnum openData = _$openData;
  /// * `official_brand` - Official brand * `regulator` - Regulator * `official_distributor` - Official distributor * `packaging` - Packaging * `licensed_provider` - Licensed provider * `open_data` - Open data * `expert` - Expert * `demo` - Synthetic demo
  @BuiltValueEnumConst(wireName: r'expert')
  static const KindEnum expert = _$expert;
  /// * `official_brand` - Official brand * `regulator` - Regulator * `official_distributor` - Official distributor * `packaging` - Packaging * `licensed_provider` - Licensed provider * `open_data` - Open data * `expert` - Expert * `demo` - Synthetic demo
  @BuiltValueEnumConst(wireName: r'demo')
  static const KindEnum demo = _$demo;

  static Serializer<KindEnum> get serializer => _$kindEnumSerializer;

  const KindEnum._(String name): super(name);

  static BuiltSet<KindEnum> get values => _$values;
  static KindEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class KindEnumMixin = Object with _$KindEnumMixin;
