# arayeshi_api.model.ContentRevision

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
**revisionNumber** | **int** |  |
**state** | [**ContentRevisionStateEnum**](ContentRevisionStateEnum.md) |  | [optional]
**title** | **String** |  |
**excerpt** | **String** |  |
**body** | [**JsonObject**](.md) |  | [optional]
**seoTitle** | **String** |  |
**seoDescription** | **String** |  |
**canonicalPath** | **String** |  |
**schemaType** | **String** |  | [optional]
**sourceLabel** | **String** |  |
**sourceUrl** | [**AuthenticityEvidenceSourceUrl**](AuthenticityEvidenceSourceUrl.md) |  | [optional]
**relatedEntities** | [**JsonObject**](.md) |  | [optional]
**contentHash** | **String** |  |
**changeSummary** | **String** |  |
**submittedAt** | [**DateTime**](DateTime.md) |  | [optional]
**reviewedAt** | [**DateTime**](DateTime.md) |  | [optional]
**reviewNote** | **String** |  | [optional]
**publishedAt** | [**DateTime**](DateTime.md) |  | [optional]
**knowledgeEligible** | **bool** |  | [optional]
**entry** | **String** |  |
**createdBy** | **String** |  |
**reviewedBy** | **String** |  | [optional]
**publishedBy** | **String** |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
