# arayeshi_api.model.Revision

## Load the model package
```dart
import 'package:arayeshi_api/api.dart';
```

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** |  |
**entityType** | [**EntityTypeEnum**](EntityTypeEnum.md) |  |
**entityId** | **String** |  |
**revisionNumber** | **int** |  |
**basedOn** | **String** |  | [optional]
**state** | [**RevisionStateEnum**](RevisionStateEnum.md) |  | [optional]
**data** | [**JsonObject**](.md) |  | [optional]
**changeSummary** | **String** |  |
**contentHash** | **String** |  |
**validationReport** | [**JsonObject**](.md) |  | [optional]
**completenessScore** | **double** |  | [optional]
**conflictStatus** | **String** |  | [optional]
**author** | **String** |  |
**submittedAt** | [**DateTime**](DateTime.md) |  | [optional]
**reviewer** | **String** |  |
**reviewedAt** | [**DateTime**](DateTime.md) |  | [optional]
**reviewNote** | **String** |  | [optional]
**scheduledAt** | [**DateTime**](DateTime.md) |  | [optional]
**publisher** | **String** |  |
**publishedAt** | [**DateTime**](DateTime.md) |  | [optional]
**lockVersion** | **int** |  | [optional]
**evidence** | [**BuiltList&lt;BuiltMap&lt;String, JsonObject?&gt;&gt;**](BuiltMap.md) |  |
**createdAt** | [**DateTime**](DateTime.md) |  |
**updatedAt** | [**DateTime**](DateTime.md) |  |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
