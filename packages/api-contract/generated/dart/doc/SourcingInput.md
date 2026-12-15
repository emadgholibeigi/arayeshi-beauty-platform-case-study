# arayeshi_api.model.SourcingInput

## Load the model package
```dart
import 'package:arayeshi_api/api.dart';
```

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**requestType** | [**SourcingInputRequestTypeEnum**](SourcingInputRequestTypeEnum.md) |  |
**name** | **String** |  |
**latinName** | **String** |  | [optional]
**brandName** | **String** |  | [optional]
**officialUrl** | [**SourcingInputOfficialUrl**](SourcingInputOfficialUrl.md) |  | [optional]
**barcode** | **String** |  | [optional]
**market** | **String** |  |
**visibility** | [**SourcingInputVisibilityEnum**](SourcingInputVisibilityEnum.md) |  | [optional] [default to SourcingInputVisibilityEnum.private]
**details** | [**BuiltMap&lt;String, JsonObject?&gt;**](JsonObject.md) |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
