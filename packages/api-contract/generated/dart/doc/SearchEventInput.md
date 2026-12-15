# arayeshi_api.model.SearchEventInput

## Load the model package
```dart
import 'package:arayeshi_api/api.dart';
```

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**eventType** | [**SearchEventInputEventTypeEnum**](SearchEventInputEventTypeEnum.md) |  |
**analyticsConsent** | **bool** |  |
**consentVersion** | **String** |  | [optional]
**sessionId** | **String** |  |
**query** | **String** |  | [optional]
**filters** | [**JsonObject**](.md) |  | [optional]
**resultCount** | **int** |  | [optional] [default to 0]
**resultEntityType** | **String** |  | [optional]
**resultEntityId** | **String** |  | [optional]
**position** | **int** |  | [optional]
**latencyMs** | **int** |  | [optional]
**backend** | **String** |  | [optional]
**metadata** | [**JsonObject**](.md) |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
