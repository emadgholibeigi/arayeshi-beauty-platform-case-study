# arayeshi_api.model.MediaAsset

## Load the model package
```dart
import 'package:arayeshi_api/api.dart';
```

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** |  |
**createdAt** | [**DateTime**](DateTime.md) |  |
**updatedAt** | [**DateTime**](DateTime.md) |  |
**entityType** | [**EntityTypeEnum**](EntityTypeEnum.md) |  |
**entityId** | **String** |  |
**kind** | **String** |  | [optional]
**originalUrl** | **String** |  |
**storageKey** | **String** |  | [optional]
**checksumSha256** | **String** |  |
**altFa** | **String** |  |
**altEn** | **String** |  | [optional]
**aspectRatio** | **String** |  | [optional]
**dominantColor** | **String** |  | [optional]
**position** | **int** |  | [optional]
**licenseCode** | **String** |  |
**licenseUrl** | [**AIProviderInputBaseUrl**](AIProviderInputBaseUrl.md) |  | [optional]
**attribution** | **String** |  | [optional]
**territories** | [**JsonObject**](.md) |  | [optional]
**rightsExpiresAt** | [**DateTime**](DateTime.md) |  | [optional]
**status** | [**MediaAssetStatusEnum**](MediaAssetStatusEnum.md) |  |
**rightsVerifiedAt** | [**DateTime**](DateTime.md) |  |
**source_** | **String** |  |
**rightsVerifiedBy** | **String** |  |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
