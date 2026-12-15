# arayeshi_api.model.AIProviderInput

## Load the model package
```dart
import 'package:arayeshi_api/api.dart';
```

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **String** |  |
**kind** | [**AIProviderInputKindEnum**](AIProviderInputKindEnum.md) |  |
**displayName** | **String** |  |
**baseUrl** | [**AIProviderInputBaseUrl**](AIProviderInputBaseUrl.md) |  | [optional]
**credentialReference** | **String** |  | [optional]
**enabled** | **bool** |  | [optional] [default to false]
**priority** | **int** |  | [optional] [default to 100]
**dataClassificationLimit** | [**DataClassificationLimitEnum**](DataClassificationLimitEnum.md) |  | [optional] [default to DataClassificationLimitEnum.public]
**settings** | [**BuiltMap&lt;String, JsonObject?&gt;**](JsonObject.md) |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
