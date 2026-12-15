# arayeshi_api.model.ModelSource

## Load the model package
```dart
import 'package:arayeshi_api/api.dart';
```

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** |  |
**code** | **String** |  |
**name** | **String** |  |
**kind** | [**SourceKindEnum**](SourceKindEnum.md) |  |
**publisher** | **String** |  |
**baseUrl** | **String** |  |
**termsUrl** | [**AIProviderInputBaseUrl**](AIProviderInputBaseUrl.md) |  | [optional]
**licenseCode** | **String** |  |
**licenseUrl** | [**AIProviderInputBaseUrl**](AIProviderInputBaseUrl.md) |  | [optional]
**usageScope** | [**JsonObject**](.md) |  | [optional]
**markets** | [**JsonObject**](.md) |  | [optional]
**locales** | [**JsonObject**](.md) |  | [optional]
**redistributionAllowed** | **bool** |  | [optional]
**attributionRequired** | **bool** |  | [optional]
**automatedAccessAllowed** | **bool** |  | [optional]
**status** | [**SourceStatusEnum**](SourceStatusEnum.md) |  | [optional]
**legalNotes** | **String** |  | [optional]
**reviewedAt** | [**DateTime**](DateTime.md) |  | [optional]
**nextReviewAt** | [**DateTime**](DateTime.md) |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
