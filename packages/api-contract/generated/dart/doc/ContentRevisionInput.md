# arayeshi_api.model.ContentRevisionInput

## Load the model package
```dart
import 'package:arayeshi_api/api.dart';
```

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**entry** | **String** |  |
**title** | **String** |  |
**excerpt** | **String** |  |
**body** | [**BuiltList&lt;BuiltMap&lt;String, JsonObject?&gt;&gt;**](BuiltMap.md) |  |
**seoTitle** | **String** |  |
**seoDescription** | **String** |  |
**canonicalPath** | **String** |  |
**schemaType** | **String** |  | [optional] [default to 'Article']
**sourceLabel** | **String** |  |
**sourceUrl** | [**AuthenticityEvidenceSourceUrl**](AuthenticityEvidenceSourceUrl.md) |  | [optional]
**relatedEntities** | [**BuiltList&lt;BuiltMap&lt;String, JsonObject?&gt;&gt;**](BuiltMap.md) |  | [optional]
**knowledgeEligible** | **bool** |  | [optional] [default to true]
**changeSummary** | **String** |  |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
