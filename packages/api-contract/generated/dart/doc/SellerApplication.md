# arayeshi_api.model.SellerApplication

## Load the model package
```dart
import 'package:arayeshi_api/api.dart';
```

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** |  |
**documents** | [**BuiltList&lt;SellerDocument&gt;**](SellerDocument.md) |  |
**createdAt** | [**DateTime**](DateTime.md) |  |
**updatedAt** | [**DateTime**](DateTime.md) |  |
**legalType** | [**LegalTypeEnum**](LegalTypeEnum.md) |  |
**displayName** | **String** |  |
**registrationCountry** | **String** |  |
**requestedScopes** | [**JsonObject**](.md) |  | [optional]
**status** | [**SellerApplicationStatusEnum**](SellerApplicationStatusEnum.md) |  |
**riskFlags** | [**JsonObject**](.md) |  |
**checklist** | [**JsonObject**](.md) |  |
**contractVersion** | **String** |  |
**contractHash** | **String** |  |
**contractAcceptedAt** | [**DateTime**](DateTime.md) |  |
**submittedAt** | [**DateTime**](DateTime.md) |  |
**reviewedAt** | [**DateTime**](DateTime.md) |  |
**decisionReason** | **String** |  |
**correctiveAction** | **String** |  |
**revalidationDueAt** | [**DateTime**](DateTime.md) |  |
**lockVersion** | **int** |  |
**applicant** | **String** |  |
**reviewedBy** | **String** |  |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
