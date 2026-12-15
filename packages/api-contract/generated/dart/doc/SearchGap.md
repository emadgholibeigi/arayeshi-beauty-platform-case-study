# arayeshi_api.model.SearchGap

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
**locale** | **String** |  | [default to 'fa-IR']
**queryFingerprint** | **String** |  |
**normalizedQuery** | **String** |  |
**sampleRedacted** | **String** |  |
**occurrences** | **int** |  |
**gapType** | [**GapTypeEnum**](GapTypeEnum.md) |  | [optional]
**status** | [**SearchGapStatusEnum**](SearchGapStatusEnum.md) |  | [optional]
**severity** | **String** |  | [optional]
**dueAt** | [**DateTime**](DateTime.md) |  |
**lastSeenAt** | [**DateTime**](DateTime.md) |  |
**resolution** | **String** |  | [optional]
**linkedEntityType** | **String** |  | [optional]
**linkedEntityId** | **String** |  | [optional]
**owner** | **String** |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
