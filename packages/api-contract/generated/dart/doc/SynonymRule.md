# arayeshi_api.model.SynonymRule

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
**locale** | **String** |  | [optional] [default to 'fa-IR']
**canonical** | **String** |  |
**normalizedCanonical** | **String** |  |
**terms** | [**JsonObject**](.md) |  | [optional]
**normalizedTerms** | [**JsonObject**](.md) |  |
**kind** | [**SynonymRuleKindEnum**](SynonymRuleKindEnum.md) |  |
**status** | [**SynonymRuleStatusEnum**](SynonymRuleStatusEnum.md) |  | [optional]
**sourceLabel** | **String** |  |
**sourceUrl** | [**AuthenticityEvidenceSourceUrl**](AuthenticityEvidenceSourceUrl.md) |  | [optional]
**reviewedAt** | [**DateTime**](DateTime.md) |  |
**owner** | **String** |  |
**reviewedBy** | **String** |  |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
