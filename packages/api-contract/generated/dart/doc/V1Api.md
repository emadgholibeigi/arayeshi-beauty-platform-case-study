# arayeshi_api.api.V1Api

## Load the API package
```dart
import 'package:arayeshi_api/api.dart';
```

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**catalogBrandList**](V1Api.md#catalogbrandlist) | **GET** /api/v1/catalog/brands/ |
[**catalogBrandRetrieve**](V1Api.md#catalogbrandretrieve) | **GET** /api/v1/catalog/brands/{slug}/ |
[**catalogProductList**](V1Api.md#catalogproductlist) | **GET** /api/v1/catalog/products/ |
[**catalogProductRetrieve**](V1Api.md#catalogproductretrieve) | **GET** /api/v1/catalog/products/{slug}/ |
[**commerceCustomerOrderList**](V1Api.md#commercecustomerorderlist) | **GET** /api/v1/commerce/orders/ |
[**commerceCustomerOrderRetrieve**](V1Api.md#commercecustomerorderretrieve) | **GET** /api/v1/commerce/orders/{public_number}/ |
[**consoleUsersList**](V1Api.md#consoleuserslist) | **GET** /api/v1/console-api/users/ |
[**consoleUsersRetrieve**](V1Api.md#consoleusersretrieve) | **GET** /api/v1/console-api/users/{user_id}/ |
[**consoleUsersUpdate**](V1Api.md#consoleusersupdate) | **PATCH** /api/v1/console-api/users/{user_id}/ |
[**engagementQuestionsCreate**](V1Api.md#engagementquestionscreate) | **POST** /api/v1/engagement/products/{product_slug}/questions/ |
[**engagementQuestionsList**](V1Api.md#engagementquestionslist) | **GET** /api/v1/engagement/products/{product_slug}/questions/ |
[**engagementRemindersCreate**](V1Api.md#engagementreminderscreate) | **POST** /api/v1/engagement/care/reminders/ |
[**engagementRemindersList**](V1Api.md#engagementreminderslist) | **GET** /api/v1/engagement/care/reminders/ |
[**engagementReviewsCreate**](V1Api.md#engagementreviewscreate) | **POST** /api/v1/engagement/products/{product_slug}/reviews/ |
[**engagementReviewsList**](V1Api.md#engagementreviewslist) | **GET** /api/v1/engagement/products/{product_slug}/reviews/ |
[**operationsConsultationsChange**](V1Api.md#operationsconsultationschange) | **POST** /api/v1/operations/consultations/{public_number}/ |
[**operationsConsultationsCreate**](V1Api.md#operationsconsultationscreate) | **POST** /api/v1/operations/consultations/ |
[**operationsConsultationsList**](V1Api.md#operationsconsultationslist) | **GET** /api/v1/operations/consultations/ |
[**operationsOrderFulfillmentRetrieve**](V1Api.md#operationsorderfulfillmentretrieve) | **GET** /api/v1/operations/orders/{public_number}/fulfillment/ |
[**operationsRefundRequest**](V1Api.md#operationsrefundrequest) | **POST** /api/v1/operations/console/returns/{return_id}/refunds/ |
[**operationsReturnsCreate**](V1Api.md#operationsreturnscreate) | **POST** /api/v1/operations/returns/ |
[**operationsReturnsList**](V1Api.md#operationsreturnslist) | **GET** /api/v1/operations/returns/ |
[**operationsReturnsRetrieve**](V1Api.md#operationsreturnsretrieve) | **GET** /api/v1/operations/returns/{public_number}/ |
[**operationsSourcingSuggestions**](V1Api.md#operationssourcingsuggestions) | **GET** /api/v1/operations/sourcing/suggestions/ |
[**operationsTicketMessageCreate**](V1Api.md#operationsticketmessagecreate) | **POST** /api/v1/operations/support/tickets/{public_number}/ |
[**operationsTicketsCreate**](V1Api.md#operationsticketscreate) | **POST** /api/v1/operations/support/tickets/ |
[**operationsTicketsList**](V1Api.md#operationsticketslist) | **GET** /api/v1/operations/support/tickets/ |
[**operationsTicketsRetrieve**](V1Api.md#operationsticketsretrieve) | **GET** /api/v1/operations/support/tickets/{public_number}/ |
[**v1AssistantConversationsCreate**](V1Api.md#v1assistantconversationscreate) | **POST** /api/v1/assistant/conversations/ |
[**v1AssistantConversationsMessagesCreate**](V1Api.md#v1assistantconversationsmessagescreate) | **POST** /api/v1/assistant/conversations/{conversation_id}/messages/ |
[**v1AssistantConversationsStreamRetrieve**](V1Api.md#v1assistantconversationsstreamretrieve) | **GET** /api/v1/assistant/conversations/{conversation_id}/stream/ |
[**v1AssistantRealtimeSessionsCreate**](V1Api.md#v1assistantrealtimesessionscreate) | **POST** /api/v1/assistant/realtime/sessions/ |
[**v1AuthAccountMergeRequestCreate**](V1Api.md#v1authaccountmergerequestcreate) | **POST** /api/v1/auth/account-merge/request/ |
[**v1AuthAccountMergeVerifyCreate**](V1Api.md#v1authaccountmergeverifycreate) | **POST** /api/v1/auth/account-merge/verify/ |
[**v1AuthLogoutCreate**](V1Api.md#v1authlogoutcreate) | **POST** /api/v1/auth/logout/ |
[**v1AuthMfaTotpEnrollCreate**](V1Api.md#v1authmfatotpenrollcreate) | **POST** /api/v1/auth/mfa/totp/enroll/ |
[**v1AuthMfaVerifyCreate**](V1Api.md#v1authmfaverifycreate) | **POST** /api/v1/auth/mfa/verify/ |
[**v1AuthOtpRequestCreate**](V1Api.md#v1authotprequestcreate) | **POST** /api/v1/auth/otp/request/ |
[**v1AuthOtpVerifyCreate**](V1Api.md#v1authotpverifycreate) | **POST** /api/v1/auth/otp/verify/ |
[**v1AuthRefreshCreate**](V1Api.md#v1authrefreshcreate) | **POST** /api/v1/auth/refresh/ |
[**v1CatalogCategoriesList**](V1Api.md#v1catalogcategorieslist) | **GET** /api/v1/catalog/categories/ |
[**v1CatalogCategoriesRetrieve**](V1Api.md#v1catalogcategoriesretrieve) | **GET** /api/v1/catalog/categories/{slug}/ |
[**v1CatalogProductsAudioRetrieve**](V1Api.md#v1catalogproductsaudioretrieve) | **GET** /api/v1/catalog/products/{slug}/audio/ |
[**v1CatalogProductsOffersRetrieve**](V1Api.md#v1catalogproductsoffersretrieve) | **GET** /api/v1/catalog/products/{slug}/offers/ |
[**v1CatalogProposalsCreate**](V1Api.md#v1catalogproposalscreate) | **POST** /api/v1/catalog/proposals/ |
[**v1CatalogSkusRetrieve**](V1Api.md#v1catalogskusretrieve) | **GET** /api/v1/catalog/skus/{sku_id}/ |
[**v1CommerceCartBundlesCreate**](V1Api.md#v1commercecartbundlescreate) | **POST** /api/v1/commerce/cart/bundles/ |
[**v1CommerceCartCreate**](V1Api.md#v1commercecartcreate) | **POST** /api/v1/commerce/cart/ |
[**v1CommerceCartLinesCreate**](V1Api.md#v1commercecartlinescreate) | **POST** /api/v1/commerce/cart/lines/ |
[**v1CommerceCartLinesDestroy**](V1Api.md#v1commercecartlinesdestroy) | **DELETE** /api/v1/commerce/cart/lines/{line_id}/ |
[**v1CommerceCartLinesPartialUpdate**](V1Api.md#v1commercecartlinespartialupdate) | **PATCH** /api/v1/commerce/cart/lines/{line_id}/ |
[**v1CommerceCartMergeCreate**](V1Api.md#v1commercecartmergecreate) | **POST** /api/v1/commerce/cart/merge/ |
[**v1CommerceCartRetrieve**](V1Api.md#v1commercecartretrieve) | **GET** /api/v1/commerce/cart/ |
[**v1CommerceCartSavedItemsCreate**](V1Api.md#v1commercecartsaveditemscreate) | **POST** /api/v1/commerce/cart/saved-items/ |
[**v1CommerceCartSavedItemsDestroy**](V1Api.md#v1commercecartsaveditemsdestroy) | **DELETE** /api/v1/commerce/cart/saved-items/{item_id}/ |
[**v1CommerceCartSavedItemsRetrieve**](V1Api.md#v1commercecartsaveditemsretrieve) | **GET** /api/v1/commerce/cart/saved-items/ |
[**v1CommerceCartShippingOptionsCreate**](V1Api.md#v1commercecartshippingoptionscreate) | **POST** /api/v1/commerce/cart/shipping-options/ |
[**v1CommerceCheckoutDocumentsRetrieve**](V1Api.md#v1commercecheckoutdocumentsretrieve) | **GET** /api/v1/commerce/checkout-documents/ |
[**v1CommerceCheckoutsCodCreate**](V1Api.md#v1commercecheckoutscodcreate) | **POST** /api/v1/commerce/checkouts/{checkout_id}/cod/ |
[**v1CommerceCheckoutsConfirmCreate**](V1Api.md#v1commercecheckoutsconfirmcreate) | **POST** /api/v1/commerce/checkouts/{checkout_id}/confirm/ |
[**v1CommerceCheckoutsCreate**](V1Api.md#v1commercecheckoutscreate) | **POST** /api/v1/commerce/checkouts/ |
[**v1CommerceCheckoutsPaymentOptionsRetrieve**](V1Api.md#v1commercecheckoutspaymentoptionsretrieve) | **GET** /api/v1/commerce/checkouts/{checkout_id}/payment-options/ |
[**v1CommerceCheckoutsPaymentsCreate**](V1Api.md#v1commercecheckoutspaymentscreate) | **POST** /api/v1/commerce/checkouts/{checkout_id}/payments/ |
[**v1CommerceCheckoutsRetrieve**](V1Api.md#v1commercecheckoutsretrieve) | **GET** /api/v1/commerce/checkouts/{checkout_id}/ |
[**v1CommerceConsoleDashboardRetrieve**](V1Api.md#v1commerceconsoledashboardretrieve) | **GET** /api/v1/commerce/console/dashboard/ |
[**v1CommerceConsoleInstallmentsApplicationsDecisionCreate**](V1Api.md#v1commerceconsoleinstallmentsapplicationsdecisioncreate) | **POST** /api/v1/commerce/console/installments/applications/{application_id}/decision/ |
[**v1CommerceConsoleOperationsRetrieve**](V1Api.md#v1commerceconsoleoperationsretrieve) | **GET** /api/v1/commerce/console/operations/ |
[**v1CommerceConsolePaymentProvidersCreate**](V1Api.md#v1commerceconsolepaymentproviderscreate) | **POST** /api/v1/commerce/console/payment-providers/ |
[**v1CommerceConsolePaymentProvidersRetrieve**](V1Api.md#v1commerceconsolepaymentprovidersretrieve) | **GET** /api/v1/commerce/console/payment-providers/ |
[**v1CommerceConsoleReconciliationCreate**](V1Api.md#v1commerceconsolereconciliationcreate) | **POST** /api/v1/commerce/console/reconciliation/ |
[**v1CommerceConsoleShippingTariffsRetrieve**](V1Api.md#v1commerceconsoleshippingtariffsretrieve) | **GET** /api/v1/commerce/console/shipping-tariffs/ |
[**v1CommerceInstallmentsApplicationsCreate**](V1Api.md#v1commerceinstallmentsapplicationscreate) | **POST** /api/v1/commerce/installments/applications/ |
[**v1CommerceInstallmentsApplicationsRetrieve**](V1Api.md#v1commerceinstallmentsapplicationsretrieve) | **GET** /api/v1/commerce/installments/applications/ |
[**v1CommerceInstallmentsQuotesCreate**](V1Api.md#v1commerceinstallmentsquotescreate) | **POST** /api/v1/commerce/installments/quotes/ |
[**v1CommerceOptionsRetrieve**](V1Api.md#v1commerceoptionsretrieve) | **GET** /api/v1/commerce/options/ |
[**v1CommercePaymentsRetrieve**](V1Api.md#v1commercepaymentsretrieve) | **GET** /api/v1/commerce/payments/{payment_id}/ |
[**v1CommercePaymentsSandboxCompleteCreate**](V1Api.md#v1commercepaymentssandboxcompletecreate) | **POST** /api/v1/commerce/payments/sandbox/complete/ |
[**v1CommercePaymentsWebhooksCreate**](V1Api.md#v1commercepaymentswebhookscreate) | **POST** /api/v1/commerce/payments/webhooks/{provider}/ |
[**v1CommercePaymentsZarinpalCallbackRetrieve**](V1Api.md#v1commercepaymentszarinpalcallbackretrieve) | **GET** /api/v1/commerce/payments/zarinpal/callback/ |
[**v1CommercePromotionsValidateCreate**](V1Api.md#v1commercepromotionsvalidatecreate) | **POST** /api/v1/commerce/promotions/validate/ |
[**v1CommerceSellerOrdersRetrieve**](V1Api.md#v1commercesellerordersretrieve) | **GET** /api/v1/commerce/seller/orders/ |
[**v1CommerceWaitlistCreate**](V1Api.md#v1commercewaitlistcreate) | **POST** /api/v1/commerce/waitlist/ |
[**v1CommerceWaitlistRetrieve**](V1Api.md#v1commercewaitlistretrieve) | **GET** /api/v1/commerce/waitlist/ |
[**v1ComparisonsSharedRetrieve**](V1Api.md#v1comparisonssharedretrieve) | **GET** /api/v1/comparisons/shared/{token}/ |
[**v1ConsoleApiAccessCheckCreate**](V1Api.md#v1consoleapiaccesscheckcreate) | **POST** /api/v1/console-api/access/check/ |
[**v1ConsoleApiAuditRetrieve**](V1Api.md#v1consoleapiauditretrieve) | **GET** /api/v1/console-api/audit/ |
[**v1ConsoleApiRoleAssignmentsCreate**](V1Api.md#v1consoleapiroleassignmentscreate) | **POST** /api/v1/console-api/role-assignments/ |
[**v1ConsoleApiRoleAssignmentsDestroy**](V1Api.md#v1consoleapiroleassignmentsdestroy) | **DELETE** /api/v1/console-api/role-assignments/{assignment_id}/ |
[**v1ConsoleApiRoleAssignmentsRetrieve**](V1Api.md#v1consoleapiroleassignmentsretrieve) | **GET** /api/v1/console-api/role-assignments/ |
[**v1ConsoleApiRolesRetrieve**](V1Api.md#v1consoleapirolesretrieve) | **GET** /api/v1/console-api/roles/ |
[**v1ConsoleCatalogAttributesCreate**](V1Api.md#v1consolecatalogattributescreate) | **POST** /api/v1/console/catalog/attributes/ |
[**v1ConsoleCatalogAttributesList**](V1Api.md#v1consolecatalogattributeslist) | **GET** /api/v1/console/catalog/attributes/ |
[**v1ConsoleCatalogDashboardRetrieve**](V1Api.md#v1consolecatalogdashboardretrieve) | **GET** /api/v1/console/catalog/dashboard/ |
[**v1ConsoleCatalogDuplicatesMergeCreate**](V1Api.md#v1consolecatalogduplicatesmergecreate) | **POST** /api/v1/console/catalog/duplicates/{duplicate_id}/merge/ |
[**v1ConsoleCatalogImportsApplyCreate**](V1Api.md#v1consolecatalogimportsapplycreate) | **POST** /api/v1/console/catalog/imports/{batch_id}/apply/ |
[**v1ConsoleCatalogImportsCreate**](V1Api.md#v1consolecatalogimportscreate) | **POST** /api/v1/console/catalog/imports/ |
[**v1ConsoleCatalogImportsList**](V1Api.md#v1consolecatalogimportslist) | **GET** /api/v1/console/catalog/imports/ |
[**v1ConsoleCatalogMasterCreate**](V1Api.md#v1consolecatalogmastercreate) | **POST** /api/v1/console/catalog/master/{entity_type}/ |
[**v1ConsoleCatalogMediaApproveCreate**](V1Api.md#v1consolecatalogmediaapprovecreate) | **POST** /api/v1/console/catalog/media/{asset_id}/approve/ |
[**v1ConsoleCatalogMediaCreate**](V1Api.md#v1consolecatalogmediacreate) | **POST** /api/v1/console/catalog/media/ |
[**v1ConsoleCatalogMediaList**](V1Api.md#v1consolecatalogmedialist) | **GET** /api/v1/console/catalog/media/ |
[**v1ConsoleCatalogQueueRetrieve**](V1Api.md#v1consolecatalogqueueretrieve) | **GET** /api/v1/console/catalog/queue/ |
[**v1ConsoleCatalogRecallsActivateCreate**](V1Api.md#v1consolecatalogrecallsactivatecreate) | **POST** /api/v1/console/catalog/recalls/{recall_id}/activate/ |
[**v1ConsoleCatalogRecallsCreate**](V1Api.md#v1consolecatalogrecallscreate) | **POST** /api/v1/console/catalog/recalls/ |
[**v1ConsoleCatalogRecallsList**](V1Api.md#v1consolecatalogrecallslist) | **GET** /api/v1/console/catalog/recalls/ |
[**v1ConsoleCatalogRevisionsCreate**](V1Api.md#v1consolecatalogrevisionscreate) | **POST** /api/v1/console/catalog/revisions/ |
[**v1ConsoleCatalogRevisionsList**](V1Api.md#v1consolecatalogrevisionslist) | **GET** /api/v1/console/catalog/revisions/ |
[**v1ConsoleCatalogRevisionsPublishCreate**](V1Api.md#v1consolecatalogrevisionspublishcreate) | **POST** /api/v1/console/catalog/revisions/{revision_id}/publish/ |
[**v1ConsoleCatalogRevisionsRetrieve**](V1Api.md#v1consolecatalogrevisionsretrieve) | **GET** /api/v1/console/catalog/revisions/{revision_id}/ |
[**v1ConsoleCatalogRevisionsReviewCreate**](V1Api.md#v1consolecatalogrevisionsreviewcreate) | **POST** /api/v1/console/catalog/revisions/{revision_id}/review/ |
[**v1ConsoleCatalogRevisionsSubmitCreate**](V1Api.md#v1consolecatalogrevisionssubmitcreate) | **POST** /api/v1/console/catalog/revisions/{revision_id}/submit/ |
[**v1ConsoleCatalogRollbackCreate**](V1Api.md#v1consolecatalogrollbackcreate) | **POST** /api/v1/console/catalog/{entity_type}/{entity_id}/rollback/ |
[**v1ConsoleCatalogSourcesCreate**](V1Api.md#v1consolecatalogsourcescreate) | **POST** /api/v1/console/catalog/sources/ |
[**v1ConsoleCatalogSourcesList**](V1Api.md#v1consolecatalogsourceslist) | **GET** /api/v1/console/catalog/sources/ |
[**v1ConsoleCatalogSourcesSuspendCreate**](V1Api.md#v1consolecatalogsourcessuspendcreate) | **POST** /api/v1/console/catalog/sources/{source_id}/suspend/ |
[**v1ConsoleCatalogTaxonomyCreate**](V1Api.md#v1consolecatalogtaxonomycreate) | **POST** /api/v1/console/catalog/taxonomy/ |
[**v1ConsoleCatalogTaxonomyList**](V1Api.md#v1consolecatalogtaxonomylist) | **GET** /api/v1/console/catalog/taxonomy/ |
[**v1ConsoleDiscoveryContentCreate**](V1Api.md#v1consolediscoverycontentcreate) | **POST** /api/v1/console/discovery/content/ |
[**v1ConsoleDiscoveryContentList**](V1Api.md#v1consolediscoverycontentlist) | **GET** /api/v1/console/discovery/content/ |
[**v1ConsoleDiscoveryContentRevisionsCreate**](V1Api.md#v1consolediscoverycontentrevisionscreate) | **POST** /api/v1/console/discovery/content/revisions/ |
[**v1ConsoleDiscoveryContentRevisionsList**](V1Api.md#v1consolediscoverycontentrevisionslist) | **GET** /api/v1/console/discovery/content/revisions/ |
[**v1ConsoleDiscoveryContentRevisionsPublishCreate**](V1Api.md#v1consolediscoverycontentrevisionspublishcreate) | **POST** /api/v1/console/discovery/content/revisions/{revision_id}/publish/ |
[**v1ConsoleDiscoveryContentRevisionsReviewCreate**](V1Api.md#v1consolediscoverycontentrevisionsreviewcreate) | **POST** /api/v1/console/discovery/content/revisions/{revision_id}/review/ |
[**v1ConsoleDiscoveryContentRevisionsSubmitCreate**](V1Api.md#v1consolediscoverycontentrevisionssubmitcreate) | **POST** /api/v1/console/discovery/content/revisions/{revision_id}/submit/ |
[**v1ConsoleDiscoveryDashboardRetrieve**](V1Api.md#v1consolediscoverydashboardretrieve) | **GET** /api/v1/console/discovery/dashboard/ |
[**v1ConsoleDiscoveryGapsList**](V1Api.md#v1consolediscoverygapslist) | **GET** /api/v1/console/discovery/gaps/ |
[**v1ConsoleDiscoveryGapsTriageCreate**](V1Api.md#v1consolediscoverygapstriagecreate) | **POST** /api/v1/console/discovery/gaps/{gap_id}/triage/ |
[**v1ConsoleDiscoveryGoldenEvaluateCreate**](V1Api.md#v1consolediscoverygoldenevaluatecreate) | **POST** /api/v1/console/discovery/golden/evaluate/ |
[**v1ConsoleDiscoveryGoldenList**](V1Api.md#v1consolediscoverygoldenlist) | **GET** /api/v1/console/discovery/golden/ |
[**v1ConsoleDiscoveryIndexesCreate**](V1Api.md#v1consolediscoveryindexescreate) | **POST** /api/v1/console/discovery/indexes/ |
[**v1ConsoleDiscoveryIndexesList**](V1Api.md#v1consolediscoveryindexeslist) | **GET** /api/v1/console/discovery/indexes/ |
[**v1ConsoleDiscoverySuggestionsCreate**](V1Api.md#v1consolediscoverysuggestionscreate) | **POST** /api/v1/console/discovery/suggestions/ |
[**v1ConsoleDiscoverySuggestionsList**](V1Api.md#v1consolediscoverysuggestionslist) | **GET** /api/v1/console/discovery/suggestions/ |
[**v1ConsoleDiscoverySynonymsActivateCreate**](V1Api.md#v1consolediscoverysynonymsactivatecreate) | **POST** /api/v1/console/discovery/synonyms/{rule_id}/activate/ |
[**v1ConsoleDiscoverySynonymsCreate**](V1Api.md#v1consolediscoverysynonymscreate) | **POST** /api/v1/console/discovery/synonyms/ |
[**v1ConsoleDiscoverySynonymsList**](V1Api.md#v1consolediscoverysynonymslist) | **GET** /api/v1/console/discovery/synonyms/ |
[**v1ConsoleMarketplaceAppealsDecisionCreate**](V1Api.md#v1consolemarketplaceappealsdecisioncreate) | **POST** /api/v1/console/marketplace/appeals/{appeal_id}/decision/ |
[**v1ConsoleMarketplaceAppealsRetrieve**](V1Api.md#v1consolemarketplaceappealsretrieve) | **GET** /api/v1/console/marketplace/appeals/ |
[**v1ConsoleMarketplaceApplicationsDecisionCreate**](V1Api.md#v1consolemarketplaceapplicationsdecisioncreate) | **POST** /api/v1/console/marketplace/applications/{application_id}/decision/ |
[**v1ConsoleMarketplaceApplicationsList**](V1Api.md#v1consolemarketplaceapplicationslist) | **GET** /api/v1/console/marketplace/applications/ |
[**v1ConsoleMarketplaceCatalogGapsDecisionCreate**](V1Api.md#v1consolemarketplacecataloggapsdecisioncreate) | **POST** /api/v1/console/marketplace/catalog-gaps/{gap_id}/decision/ |
[**v1ConsoleMarketplaceCatalogGapsList**](V1Api.md#v1consolemarketplacecataloggapslist) | **GET** /api/v1/console/marketplace/catalog-gaps/ |
[**v1ConsoleMarketplaceDashboardRetrieve**](V1Api.md#v1consolemarketplacedashboardretrieve) | **GET** /api/v1/console/marketplace/dashboard/ |
[**v1ConsoleMarketplaceDocumentsReviewCreate**](V1Api.md#v1consolemarketplacedocumentsreviewcreate) | **POST** /api/v1/console/marketplace/documents/{document_id}/review/ |
[**v1ConsoleMarketplaceEvidenceCreate**](V1Api.md#v1consolemarketplaceevidencecreate) | **POST** /api/v1/console/marketplace/evidence/ |
[**v1ConsoleMarketplaceEvidenceReviewCreate**](V1Api.md#v1consolemarketplaceevidencereviewcreate) | **POST** /api/v1/console/marketplace/evidence/{evidence_id}/review/ |
[**v1ConsoleMarketplaceOffersRetrieve**](V1Api.md#v1consolemarketplaceoffersretrieve) | **GET** /api/v1/console/marketplace/offers/ |
[**v1ConsoleMarketplaceOffersReviewCreate**](V1Api.md#v1consolemarketplaceoffersreviewcreate) | **POST** /api/v1/console/marketplace/offers/{offer_id}/review/ |
[**v1ConsoleMarketplacePricesReviewCreate**](V1Api.md#v1consolemarketplacepricesreviewcreate) | **POST** /api/v1/console/marketplace/prices/{price_id}/review/ |
[**v1ConsoleMarketplaceSellersCapabilitiesCreate**](V1Api.md#v1consolemarketplacesellerscapabilitiescreate) | **POST** /api/v1/console/marketplace/sellers/{seller_id}/capabilities/ |
[**v1ConsoleMarketplaceSellersList**](V1Api.md#v1consolemarketplacesellerslist) | **GET** /api/v1/console/marketplace/sellers/ |
[**v1ConsoleMarketplaceSellersRevalidateCreate**](V1Api.md#v1consolemarketplacesellersrevalidatecreate) | **POST** /api/v1/console/marketplace/sellers/{seller_id}/revalidate/ |
[**v1ConsoleMarketplaceSellersSuspendCreate**](V1Api.md#v1consolemarketplacesellerssuspendcreate) | **POST** /api/v1/console/marketplace/sellers/{seller_id}/suspend/ |
[**v1ContentList**](V1Api.md#v1contentlist) | **GET** /api/v1/content/ |
[**v1ContentRetrieve**](V1Api.md#v1contentretrieve) | **GET** /api/v1/content/{slug}/ |
[**v1DiscoveryAutocompleteList**](V1Api.md#v1discoveryautocompletelist) | **GET** /api/v1/discovery/autocomplete/ |
[**v1DiscoveryBarcodeRetrieve**](V1Api.md#v1discoverybarcoderetrieve) | **GET** /api/v1/discovery/barcode/{code}/ |
[**v1DiscoveryCompareCreate**](V1Api.md#v1discoverycomparecreate) | **POST** /api/v1/discovery/compare/ |
[**v1DiscoveryEventsCreate**](V1Api.md#v1discoveryeventscreate) | **POST** /api/v1/discovery/events/ |
[**v1DiscoveryIdentifyCreate**](V1Api.md#v1discoveryidentifycreate) | **POST** /api/v1/discovery/identify/ |
[**v1DiscoveryIdentifyImageCreate**](V1Api.md#v1discoveryidentifyimagecreate) | **POST** /api/v1/discovery/identify/image/ |
[**v1DiscoverySearchRetrieve**](V1Api.md#v1discoverysearchretrieve) | **GET** /api/v1/discovery/search/ |
[**v1EngagementCareExperiencesCreate**](V1Api.md#v1engagementcareexperiencescreate) | **POST** /api/v1/engagement/care/experiences/ |
[**v1EngagementCareRemindersStopCreate**](V1Api.md#v1engagementcareremindersstopcreate) | **POST** /api/v1/engagement/care/reminders/{reminder_id}/stop/ |
[**v1EngagementConsoleUgcModerateCreate**](V1Api.md#v1engagementconsoleugcmoderatecreate) | **POST** /api/v1/engagement/console/ugc/{review_id}/moderate/ |
[**v1EngagementConsoleUgcRetrieve**](V1Api.md#v1engagementconsoleugcretrieve) | **GET** /api/v1/engagement/console/ugc/ |
[**v1EngagementConsoleVocRetrieve**](V1Api.md#v1engagementconsolevocretrieve) | **GET** /api/v1/engagement/console/voc/ |
[**v1EngagementFeedbackCreate**](V1Api.md#v1engagementfeedbackcreate) | **POST** /api/v1/engagement/feedback/ |
[**v1EngagementProductsVisualOptionsRetrieve**](V1Api.md#v1engagementproductsvisualoptionsretrieve) | **GET** /api/v1/engagement/products/{product_slug}/visual-options/ |
[**v1EngagementQuestionsAnswersCreate**](V1Api.md#v1engagementquestionsanswerscreate) | **POST** /api/v1/engagement/questions/{question_id}/answers/ |
[**v1EngagementReviewsAppealCreate**](V1Api.md#v1engagementreviewsappealcreate) | **POST** /api/v1/engagement/reviews/{review_id}/appeal/ |
[**v1EngagementReviewsReportCreate**](V1Api.md#v1engagementreviewsreportcreate) | **POST** /api/v1/engagement/reviews/{review_id}/report/ |
[**v1EngagementReviewsResponsesCreate**](V1Api.md#v1engagementreviewsresponsescreate) | **POST** /api/v1/engagement/reviews/{review_id}/responses/ |
[**v1EngagementReviewsVoteCreate**](V1Api.md#v1engagementreviewsvotecreate) | **POST** /api/v1/engagement/reviews/{review_id}/vote/ |
[**v1EngagementVisualSessionsCreate**](V1Api.md#v1engagementvisualsessionscreate) | **POST** /api/v1/engagement/visual/sessions/ |
[**v1EngagementVisualSessionsDestroy**](V1Api.md#v1engagementvisualsessionsdestroy) | **DELETE** /api/v1/engagement/visual/sessions/{session_id}/ |
[**v1EngagementVisualSessionsMatchesCreate**](V1Api.md#v1engagementvisualsessionsmatchescreate) | **POST** /api/v1/engagement/visual/sessions/{session_id}/matches/ |
[**v1EngagementVisualSessionsSavedLooksCreate**](V1Api.md#v1engagementvisualsessionssavedlookscreate) | **POST** /api/v1/engagement/visual/sessions/{session_id}/saved-looks/ |
[**v1HealthLiveRetrieve**](V1Api.md#v1healthliveretrieve) | **GET** /api/v1/health/live/ |
[**v1HealthReadyRetrieve**](V1Api.md#v1healthreadyretrieve) | **GET** /api/v1/health/ready/ |
[**v1InstallmentsApplicationsCreate**](V1Api.md#v1installmentsapplicationscreate) | **POST** /api/v1/installments/applications/ |
[**v1InstallmentsApplicationsRetrieve**](V1Api.md#v1installmentsapplicationsretrieve) | **GET** /api/v1/installments/applications/ |
[**v1InstallmentsQuotesCreate**](V1Api.md#v1installmentsquotescreate) | **POST** /api/v1/installments/quotes/ |
[**v1MarketplaceSellersRetrieve**](V1Api.md#v1marketplacesellersretrieve) | **GET** /api/v1/marketplace/sellers/{slug}/ |
[**v1MeAddressesCreate**](V1Api.md#v1meaddressescreate) | **POST** /api/v1/me/addresses/ |
[**v1MeAddressesDestroy**](V1Api.md#v1meaddressesdestroy) | **DELETE** /api/v1/me/addresses/{address_id}/ |
[**v1MeAddressesPartialUpdate**](V1Api.md#v1meaddressespartialupdate) | **PATCH** /api/v1/me/addresses/{address_id}/ |
[**v1MeAddressesRetrieve**](V1Api.md#v1meaddressesretrieve) | **GET** /api/v1/me/addresses/ |
[**v1MeBeautyProfileDestroy**](V1Api.md#v1mebeautyprofiledestroy) | **DELETE** /api/v1/me/beauty-profile/ |
[**v1MeBeautyProfileRetrieve**](V1Api.md#v1mebeautyprofileretrieve) | **GET** /api/v1/me/beauty-profile/ |
[**v1MeBeautyProfileUpdate**](V1Api.md#v1mebeautyprofileupdate) | **PUT** /api/v1/me/beauty-profile/ |
[**v1MeComparisonsCreate**](V1Api.md#v1mecomparisonscreate) | **POST** /api/v1/me/comparisons/ |
[**v1MeComparisonsList**](V1Api.md#v1mecomparisonslist) | **GET** /api/v1/me/comparisons/ |
[**v1MeConsentDocumentsRetrieve**](V1Api.md#v1meconsentdocumentsretrieve) | **GET** /api/v1/me/consent-documents/ |
[**v1MeConsentsGrantCreate**](V1Api.md#v1meconsentsgrantcreate) | **POST** /api/v1/me/consents/grant/ |
[**v1MeConsentsWithdrawCreate**](V1Api.md#v1meconsentswithdrawcreate) | **POST** /api/v1/me/consents/withdraw/ |
[**v1MeFollowsCreate**](V1Api.md#v1mefollowscreate) | **POST** /api/v1/me/follows/ |
[**v1MeFollowsDestroy**](V1Api.md#v1mefollowsdestroy) | **DELETE** /api/v1/me/follows/{item_id}/ |
[**v1MeFollowsList**](V1Api.md#v1mefollowslist) | **GET** /api/v1/me/follows/ |
[**v1MeIdentitiesCreate**](V1Api.md#v1meidentitiescreate) | **POST** /api/v1/me/identities/ |
[**v1MeIdentitiesRetrieve**](V1Api.md#v1meidentitiesretrieve) | **GET** /api/v1/me/identities/ |
[**v1MeIdentitiesVerifyCreate**](V1Api.md#v1meidentitiesverifycreate) | **POST** /api/v1/me/identities/verify/ |
[**v1MeInstallmentsCreate**](V1Api.md#v1meinstallmentscreate) | **POST** /api/v1/me/installments/ |
[**v1MeInstallmentsRetrieve**](V1Api.md#v1meinstallmentsretrieve) | **GET** /api/v1/me/installments/ |
[**v1MeLoyaltyRetrieve**](V1Api.md#v1meloyaltyretrieve) | **GET** /api/v1/me/loyalty/ |
[**v1MePartialUpdate**](V1Api.md#v1mepartialupdate) | **PATCH** /api/v1/me/ |
[**v1MePreferencesNotificationsRetrieve**](V1Api.md#v1mepreferencesnotificationsretrieve) | **GET** /api/v1/me/preferences/notifications/ |
[**v1MePreferencesNotificationsUpdate**](V1Api.md#v1mepreferencesnotificationsupdate) | **PUT** /api/v1/me/preferences/notifications/ |
[**v1MeRecentViewsCreate**](V1Api.md#v1merecentviewscreate) | **POST** /api/v1/me/recent-views/ |
[**v1MeRecentViewsDestroy**](V1Api.md#v1merecentviewsdestroy) | **DELETE** /api/v1/me/recent-views/ |
[**v1MeRecentViewsRetrieve**](V1Api.md#v1merecentviewsretrieve) | **GET** /api/v1/me/recent-views/ |
[**v1MeRetrieve**](V1Api.md#v1meretrieve) | **GET** /api/v1/me/ |
[**v1MeSavedSearchesCreate**](V1Api.md#v1mesavedsearchescreate) | **POST** /api/v1/me/saved-searches/ |
[**v1MeSavedSearchesDestroy**](V1Api.md#v1mesavedsearchesdestroy) | **DELETE** /api/v1/me/saved-searches/{item_id}/ |
[**v1MeSavedSearchesList**](V1Api.md#v1mesavedsearcheslist) | **GET** /api/v1/me/saved-searches/ |
[**v1MeSavedSearchesPartialUpdate**](V1Api.md#v1mesavedsearchespartialupdate) | **PATCH** /api/v1/me/saved-searches/{item_id}/ |
[**v1MeSessionsList**](V1Api.md#v1mesessionslist) | **GET** /api/v1/me/sessions/ |
[**v1MeSessionsRevoke**](V1Api.md#v1mesessionsrevoke) | **DELETE** /api/v1/me/sessions/{session_id}/ |
[**v1MeSessionsRevokeAll**](V1Api.md#v1mesessionsrevokeall) | **DELETE** /api/v1/me/sessions/ |
[**v1MeSubscriptionsCreate**](V1Api.md#v1mesubscriptionscreate) | **POST** /api/v1/me/subscriptions/ |
[**v1MeSubscriptionsRetrieve**](V1Api.md#v1mesubscriptionsretrieve) | **GET** /api/v1/me/subscriptions/ |
[**v1MeWishlistsCreate**](V1Api.md#v1mewishlistscreate) | **POST** /api/v1/me/wishlists/ |
[**v1MeWishlistsDestroy**](V1Api.md#v1mewishlistsdestroy) | **DELETE** /api/v1/me/wishlists/{wishlist_id}/ |
[**v1MeWishlistsItemsCreate**](V1Api.md#v1mewishlistsitemscreate) | **POST** /api/v1/me/wishlists/{wishlist_id}/items/ |
[**v1MeWishlistsItemsDestroy**](V1Api.md#v1mewishlistsitemsdestroy) | **DELETE** /api/v1/me/wishlists/{wishlist_id}/items/{item_id}/ |
[**v1MeWishlistsList**](V1Api.md#v1mewishlistslist) | **GET** /api/v1/me/wishlists/ |
[**v1MeWishlistsPartialUpdate**](V1Api.md#v1mewishlistspartialupdate) | **PATCH** /api/v1/me/wishlists/{wishlist_id}/ |
[**v1MeWishlistsRetrieve**](V1Api.md#v1mewishlistsretrieve) | **GET** /api/v1/me/wishlists/{wishlist_id}/ |
[**v1OperationsAnalyticsEventsCreate**](V1Api.md#v1operationsanalyticseventscreate) | **POST** /api/v1/operations/analytics/events/ |
[**v1OperationsAssistantAskCreate**](V1Api.md#v1operationsassistantaskcreate) | **POST** /api/v1/operations/assistant/ask/ |
[**v1OperationsAssistantConversationsDestroy**](V1Api.md#v1operationsassistantconversationsdestroy) | **DELETE** /api/v1/operations/assistant/conversations/{conversation_id}/ |
[**v1OperationsAssistantLiveFactsRetrieve**](V1Api.md#v1operationsassistantlivefactsretrieve) | **GET** /api/v1/operations/assistant/live-facts/{sku_id}/ |
[**v1OperationsAssistantToolsConfirmCreate**](V1Api.md#v1operationsassistanttoolsconfirmcreate) | **POST** /api/v1/operations/assistant/tools/{tool_id}/confirm/ |
[**v1OperationsAssistantToolsCreate**](V1Api.md#v1operationsassistanttoolscreate) | **POST** /api/v1/operations/assistant/tools/ |
[**v1OperationsCarriersEventsCreate**](V1Api.md#v1operationscarrierseventscreate) | **POST** /api/v1/operations/carriers/{carrier_code}/events/ |
[**v1OperationsConsoleAssistantEvaluateCreate**](V1Api.md#v1operationsconsoleassistantevaluatecreate) | **POST** /api/v1/operations/console/assistant/evaluate/ |
[**v1OperationsConsoleAssistantProvidersCreate**](V1Api.md#v1operationsconsoleassistantproviderscreate) | **POST** /api/v1/operations/console/assistant/providers/ |
[**v1OperationsConsoleAssistantProvidersRetrieve**](V1Api.md#v1operationsconsoleassistantprovidersretrieve) | **GET** /api/v1/operations/console/assistant/providers/ |
[**v1OperationsConsoleAssistantResearchCreate**](V1Api.md#v1operationsconsoleassistantresearchcreate) | **POST** /api/v1/operations/console/assistant/research/ |
[**v1OperationsConsoleAssistantResearchRetrieve**](V1Api.md#v1operationsconsoleassistantresearchretrieve) | **GET** /api/v1/operations/console/assistant/research/ |
[**v1OperationsConsoleDashboardRetrieve**](V1Api.md#v1operationsconsoledashboardretrieve) | **GET** /api/v1/operations/console/dashboard/ |
[**v1OperationsConsoleExportsApproveCreate**](V1Api.md#v1operationsconsoleexportsapprovecreate) | **POST** /api/v1/operations/console/exports/{export_id}/approve/ |
[**v1OperationsConsoleExportsCreate**](V1Api.md#v1operationsconsoleexportscreate) | **POST** /api/v1/operations/console/exports/ |
[**v1OperationsConsoleFeatureFlagsCreate**](V1Api.md#v1operationsconsolefeatureflagscreate) | **POST** /api/v1/operations/console/feature-flags/{key}/ |
[**v1OperationsConsoleFeatureFlagsRollbackCreate**](V1Api.md#v1operationsconsolefeatureflagsrollbackcreate) | **POST** /api/v1/operations/console/feature-flags/{key}/rollback/ |
[**v1OperationsConsoleImpersonationCreate**](V1Api.md#v1operationsconsoleimpersonationcreate) | **POST** /api/v1/operations/console/impersonation/ |
[**v1OperationsConsoleProductNarrationsAudioCreate**](V1Api.md#v1operationsconsoleproductnarrationsaudiocreate) | **POST** /api/v1/operations/console/product-narrations/{narration_id}/audio/ |
[**v1OperationsConsoleProductNarrationsCreate**](V1Api.md#v1operationsconsoleproductnarrationscreate) | **POST** /api/v1/operations/console/product-narrations/ |
[**v1OperationsConsoleProductNarrationsScriptsCreate**](V1Api.md#v1operationsconsoleproductnarrationsscriptscreate) | **POST** /api/v1/operations/console/product-narrations/{narration_id}/scripts/ |
[**v1OperationsConsoleQueuesRetrieve**](V1Api.md#v1operationsconsolequeuesretrieve) | **GET** /api/v1/operations/console/queues/{domain}/ |
[**v1OperationsConsoleRefundsApproveCreate**](V1Api.md#v1operationsconsolerefundsapprovecreate) | **POST** /api/v1/operations/console/refunds/{refund_id}/approve/ |
[**v1OperationsConsoleRefundsCompleteCreate**](V1Api.md#v1operationsconsolerefundscompletecreate) | **POST** /api/v1/operations/console/refunds/{refund_id}/complete/ |
[**v1OperationsConsoleReturnDisputesResolveCreate**](V1Api.md#v1operationsconsolereturndisputesresolvecreate) | **POST** /api/v1/operations/console/return-disputes/{dispute_id}/resolve/ |
[**v1OperationsConsoleReturnsInspectCreate**](V1Api.md#v1operationsconsolereturnsinspectcreate) | **POST** /api/v1/operations/console/returns/{return_id}/inspect/ |
[**v1OperationsConsoleSettlementsApproveCreate**](V1Api.md#v1operationsconsolesettlementsapprovecreate) | **POST** /api/v1/operations/console/settlements/{settlement_id}/approve/ |
[**v1OperationsConsoleSettlementsCreate**](V1Api.md#v1operationsconsolesettlementscreate) | **POST** /api/v1/operations/console/settlements/ |
[**v1OperationsConsoleSettlementsPayCreate**](V1Api.md#v1operationsconsolesettlementspaycreate) | **POST** /api/v1/operations/console/settlements/{settlement_id}/pay/ |
[**v1OperationsConsoleSourcingTransitionCreate**](V1Api.md#v1operationsconsolesourcingtransitioncreate) | **POST** /api/v1/operations/console/sourcing/{request_id}/transition/ |
[**v1OperationsConsoleSupportTicketsTransitionCreate**](V1Api.md#v1operationsconsolesupportticketstransitioncreate) | **POST** /api/v1/operations/console/support/tickets/{ticket_id}/transition/ |
[**v1OperationsLoyaltyRetrieve**](V1Api.md#v1operationsloyaltyretrieve) | **GET** /api/v1/operations/loyalty/ |
[**v1OperationsMarketingPreferencesCreate**](V1Api.md#v1operationsmarketingpreferencescreate) | **POST** /api/v1/operations/marketing/preferences/ |
[**v1OperationsMarketingPreferencesRetrieve**](V1Api.md#v1operationsmarketingpreferencesretrieve) | **GET** /api/v1/operations/marketing/preferences/ |
[**v1OperationsReturnsDisputesCreate**](V1Api.md#v1operationsreturnsdisputescreate) | **POST** /api/v1/operations/returns/{public_number}/disputes/ |
[**v1OperationsRiskAppealsCreate**](V1Api.md#v1operationsriskappealscreate) | **POST** /api/v1/operations/risk/{public_number}/appeals/ |
[**v1OperationsSellerOrdersPackagesCreate**](V1Api.md#v1operationssellerorderspackagescreate) | **POST** /api/v1/operations/seller/orders/{seller_order_id}/packages/ |
[**v1OperationsSellerPackagesShipmentsCreate**](V1Api.md#v1operationssellerpackagesshipmentscreate) | **POST** /api/v1/operations/seller/packages/{package_id}/shipments/ |
[**v1OperationsSourcingCreate**](V1Api.md#v1operationssourcingcreate) | **POST** /api/v1/operations/sourcing/ |
[**v1OperationsSourcingRetrieve**](V1Api.md#v1operationssourcingretrieve) | **GET** /api/v1/operations/sourcing/ |
[**v1OperationsSupportKnowledgeRetrieve**](V1Api.md#v1operationssupportknowledgeretrieve) | **GET** /api/v1/operations/support/knowledge/ |
[**v1OperationsWalletRetrieve**](V1Api.md#v1operationswalletretrieve) | **GET** /api/v1/operations/wallet/ |
[**v1PrivacyDeleteCreate**](V1Api.md#v1privacydeletecreate) | **POST** /api/v1/privacy/delete/ |
[**v1PrivacyExportCreate**](V1Api.md#v1privacyexportcreate) | **POST** /api/v1/privacy/export/ |
[**v1PrivacyRequestsRetrieve**](V1Api.md#v1privacyrequestsretrieve) | **GET** /api/v1/privacy/requests/ |
[**v1RecommendationsEventsCreate**](V1Api.md#v1recommendationseventscreate) | **POST** /api/v1/recommendations/events/ |
[**v1RecommendationsFeedRetrieve**](V1Api.md#v1recommendationsfeedretrieve) | **GET** /api/v1/recommendations/feed/ |
[**v1SellerAppealsCreate**](V1Api.md#v1sellerappealscreate) | **POST** /api/v1/seller/appeals/ |
[**v1SellerAppealsRetrieve**](V1Api.md#v1sellerappealsretrieve) | **GET** /api/v1/seller/appeals/ |
[**v1SellerApplicationsAppealCreate**](V1Api.md#v1sellerapplicationsappealcreate) | **POST** /api/v1/seller/applications/{application_id}/appeal/ |
[**v1SellerApplicationsCreate**](V1Api.md#v1sellerapplicationscreate) | **POST** /api/v1/seller/applications/ |
[**v1SellerApplicationsDocumentsCreate**](V1Api.md#v1sellerapplicationsdocumentscreate) | **POST** /api/v1/seller/applications/{application_id}/documents/ |
[**v1SellerApplicationsList**](V1Api.md#v1sellerapplicationslist) | **GET** /api/v1/seller/applications/ |
[**v1SellerApplicationsRetrieve**](V1Api.md#v1sellerapplicationsretrieve) | **GET** /api/v1/seller/applications/{application_id}/ |
[**v1SellerApplicationsSubmitCreate**](V1Api.md#v1sellerapplicationssubmitcreate) | **POST** /api/v1/seller/applications/{application_id}/submit/ |
[**v1SellerCatalogChangeRequestsCreate**](V1Api.md#v1sellercatalogchangerequestscreate) | **POST** /api/v1/seller/catalog/change-requests/ |
[**v1SellerCatalogChangeRequestsList**](V1Api.md#v1sellercatalogchangerequestslist) | **GET** /api/v1/seller/catalog/change-requests/ |
[**v1SellerCatalogSearchRetrieve**](V1Api.md#v1sellercatalogsearchretrieve) | **GET** /api/v1/seller/catalog/search/ |
[**v1SellerDashboardRetrieve**](V1Api.md#v1sellerdashboardretrieve) | **GET** /api/v1/seller/dashboard/ |
[**v1SellerFeedsCreate**](V1Api.md#v1sellerfeedscreate) | **POST** /api/v1/seller/feeds/ |
[**v1SellerFeedsList**](V1Api.md#v1sellerfeedslist) | **GET** /api/v1/seller/feeds/ |
[**v1SellerFeedsRunsCreate**](V1Api.md#v1sellerfeedsrunscreate) | **POST** /api/v1/seller/feeds/{feed_id}/runs/ |
[**v1SellerInventoryAdjustmentsCreate**](V1Api.md#v1sellerinventoryadjustmentscreate) | **POST** /api/v1/seller/inventory/adjustments/ |
[**v1SellerInventoryCreate**](V1Api.md#v1sellerinventorycreate) | **POST** /api/v1/seller/inventory/ |
[**v1SellerInventoryLedgerList**](V1Api.md#v1sellerinventoryledgerlist) | **GET** /api/v1/seller/inventory/ledger/ |
[**v1SellerInventoryList**](V1Api.md#v1sellerinventorylist) | **GET** /api/v1/seller/inventory/ |
[**v1SellerMembersCreate**](V1Api.md#v1sellermemberscreate) | **POST** /api/v1/seller/members/ |
[**v1SellerMembersDestroy**](V1Api.md#v1sellermembersdestroy) | **DELETE** /api/v1/seller/members/ |
[**v1SellerMembersList**](V1Api.md#v1sellermemberslist) | **GET** /api/v1/seller/members/ |
[**v1SellerOffersCreate**](V1Api.md#v1sellerofferscreate) | **POST** /api/v1/seller/offers/ |
[**v1SellerOffersList**](V1Api.md#v1sellerofferslist) | **GET** /api/v1/seller/offers/ |
[**v1SellerOffersPricesCreate**](V1Api.md#v1sellerofferspricescreate) | **POST** /api/v1/seller/offers/{offer_id}/prices/ |
[**v1SellerOffersPricesList**](V1Api.md#v1sellerofferspriceslist) | **GET** /api/v1/seller/offers/{offer_id}/prices/ |
[**v1SellerWarehousesCreate**](V1Api.md#v1sellerwarehousescreate) | **POST** /api/v1/seller/warehouses/ |
[**v1SellerWarehousesList**](V1Api.md#v1sellerwarehouseslist) | **GET** /api/v1/seller/warehouses/ |
[**v1SellerWorkspacesRetrieve**](V1Api.md#v1sellerworkspacesretrieve) | **GET** /api/v1/seller/workspaces/ |
[**v1UploadsCreate**](V1Api.md#v1uploadscreate) | **POST** /api/v1/uploads/ |
[**v1UploadsList**](V1Api.md#v1uploadslist) | **GET** /api/v1/uploads/ |
[**v1UploadsRetrieve**](V1Api.md#v1uploadsretrieve) | **GET** /api/v1/uploads/{upload_id}/ |
[**v1WishlistsSharedRetrieve**](V1Api.md#v1wishlistssharedretrieve) | **GET** /api/v1/wishlists/shared/{token}/ |


# **catalogBrandList**
> PublicList catalogBrandList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.catalogBrandList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->catalogBrandList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**PublicList**](PublicList.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **catalogBrandRetrieve**
> PublicDocument catalogBrandRetrieve(slug)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String slug = slug_example; // String |

try {
    final response = api.catalogBrandRetrieve(slug);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->catalogBrandRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **slug** | **String**|  |

### Return type

[**PublicDocument**](PublicDocument.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **catalogProductList**
> PublicList catalogProductList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.catalogProductList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->catalogProductList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**PublicList**](PublicList.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **catalogProductRetrieve**
> PublicDocument catalogProductRetrieve(slug)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String slug = slug_example; // String |

try {
    final response = api.catalogProductRetrieve(slug);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->catalogProductRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **slug** | **String**|  |

### Return type

[**PublicDocument**](PublicDocument.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **commerceCustomerOrderList**
> OrderListOutput commerceCustomerOrderList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.commerceCustomerOrderList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->commerceCustomerOrderList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**OrderListOutput**](OrderListOutput.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **commerceCustomerOrderRetrieve**
> OrderOutput commerceCustomerOrderRetrieve(publicNumber, xCartToken)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String publicNumber = publicNumber_example; // String |
final String xCartToken = xCartToken_example; // String | Opaque guest-cart capability returned only when a guest cart is created.

try {
    final response = api.commerceCustomerOrderRetrieve(publicNumber, xCartToken);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->commerceCustomerOrderRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **publicNumber** | **String**|  |
 **xCartToken** | **String**| Opaque guest-cart capability returned only when a guest cart is created. | [optional]

### Return type

[**OrderOutput**](OrderOutput.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **consoleUsersList**
> consoleUsersList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.consoleUsersList();
} on DioException catch (e) {
    print('Exception when calling V1Api->consoleUsersList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **consoleUsersRetrieve**
> consoleUsersRetrieve(userId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String userId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    api.consoleUsersRetrieve(userId);
} on DioException catch (e) {
    print('Exception when calling V1Api->consoleUsersRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **userId** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **consoleUsersUpdate**
> consoleUsersUpdate(userId, patchedConsoleUserUpdate)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String userId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final PatchedConsoleUserUpdate patchedConsoleUserUpdate = ; // PatchedConsoleUserUpdate |

try {
    api.consoleUsersUpdate(userId, patchedConsoleUserUpdate);
} on DioException catch (e) {
    print('Exception when calling V1Api->consoleUsersUpdate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **userId** | **String**|  |
 **patchedConsoleUserUpdate** | [**PatchedConsoleUserUpdate**](PatchedConsoleUserUpdate.md)|  | [optional]

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **engagementQuestionsCreate**
> engagementQuestionsCreate(productSlug, questionInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String productSlug = productSlug_example; // String |
final QuestionInput questionInput = ; // QuestionInput |

try {
    api.engagementQuestionsCreate(productSlug, questionInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->engagementQuestionsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **productSlug** | **String**|  |
 **questionInput** | [**QuestionInput**](QuestionInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **engagementQuestionsList**
> engagementQuestionsList(productSlug)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String productSlug = productSlug_example; // String |

try {
    api.engagementQuestionsList(productSlug);
} on DioException catch (e) {
    print('Exception when calling V1Api->engagementQuestionsList: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **productSlug** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **engagementRemindersCreate**
> engagementRemindersCreate(careReminderInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final CareReminderInput careReminderInput = ; // CareReminderInput |

try {
    api.engagementRemindersCreate(careReminderInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->engagementRemindersCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **careReminderInput** | [**CareReminderInput**](CareReminderInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **engagementRemindersList**
> engagementRemindersList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.engagementRemindersList();
} on DioException catch (e) {
    print('Exception when calling V1Api->engagementRemindersList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **engagementReviewsCreate**
> engagementReviewsCreate(productSlug, productReviewInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String productSlug = productSlug_example; // String |
final ProductReviewInput productReviewInput = ; // ProductReviewInput |

try {
    api.engagementReviewsCreate(productSlug, productReviewInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->engagementReviewsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **productSlug** | **String**|  |
 **productReviewInput** | [**ProductReviewInput**](ProductReviewInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **engagementReviewsList**
> engagementReviewsList(productSlug)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String productSlug = productSlug_example; // String |

try {
    api.engagementReviewsList(productSlug);
} on DioException catch (e) {
    print('Exception when calling V1Api->engagementReviewsList: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **productSlug** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **operationsConsultationsChange**
> operationsConsultationsChange(publicNumber, consultationChangeInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String publicNumber = publicNumber_example; // String |
final ConsultationChangeInput consultationChangeInput = ; // ConsultationChangeInput |

try {
    api.operationsConsultationsChange(publicNumber, consultationChangeInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->operationsConsultationsChange: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **publicNumber** | **String**|  |
 **consultationChangeInput** | [**ConsultationChangeInput**](ConsultationChangeInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **operationsConsultationsCreate**
> operationsConsultationsCreate(consultationInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final ConsultationInput consultationInput = ; // ConsultationInput |

try {
    api.operationsConsultationsCreate(consultationInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->operationsConsultationsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **consultationInput** | [**ConsultationInput**](ConsultationInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **operationsConsultationsList**
> operationsConsultationsList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.operationsConsultationsList();
} on DioException catch (e) {
    print('Exception when calling V1Api->operationsConsultationsList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **operationsOrderFulfillmentRetrieve**
> operationsOrderFulfillmentRetrieve(publicNumber)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String publicNumber = publicNumber_example; // String |

try {
    api.operationsOrderFulfillmentRetrieve(publicNumber);
} on DioException catch (e) {
    print('Exception when calling V1Api->operationsOrderFulfillmentRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **publicNumber** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **operationsRefundRequest**
> operationsRefundRequest(idempotencyKey, returnId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String idempotencyKey = idempotencyKey_example; // String |
final String returnId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    api.operationsRefundRequest(idempotencyKey, returnId);
} on DioException catch (e) {
    print('Exception when calling V1Api->operationsRefundRequest: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **idempotencyKey** | **String**|  |
 **returnId** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **operationsReturnsCreate**
> operationsReturnsCreate(returnInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final ReturnInput returnInput = ; // ReturnInput |

try {
    api.operationsReturnsCreate(returnInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->operationsReturnsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **returnInput** | [**ReturnInput**](ReturnInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **operationsReturnsList**
> operationsReturnsList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.operationsReturnsList();
} on DioException catch (e) {
    print('Exception when calling V1Api->operationsReturnsList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **operationsReturnsRetrieve**
> operationsReturnsRetrieve(publicNumber)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String publicNumber = publicNumber_example; // String |

try {
    api.operationsReturnsRetrieve(publicNumber);
} on DioException catch (e) {
    print('Exception when calling V1Api->operationsReturnsRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **publicNumber** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **operationsSourcingSuggestions**
> operationsSourcingSuggestions()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.operationsSourcingSuggestions();
} on DioException catch (e) {
    print('Exception when calling V1Api->operationsSourcingSuggestions: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **operationsTicketMessageCreate**
> operationsTicketMessageCreate(publicNumber, ticketMessageInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String publicNumber = publicNumber_example; // String |
final TicketMessageInput ticketMessageInput = ; // TicketMessageInput |

try {
    api.operationsTicketMessageCreate(publicNumber, ticketMessageInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->operationsTicketMessageCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **publicNumber** | **String**|  |
 **ticketMessageInput** | [**TicketMessageInput**](TicketMessageInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **operationsTicketsCreate**
> operationsTicketsCreate(ticketInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final TicketInput ticketInput = ; // TicketInput |

try {
    api.operationsTicketsCreate(ticketInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->operationsTicketsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ticketInput** | [**TicketInput**](TicketInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **operationsTicketsList**
> operationsTicketsList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.operationsTicketsList();
} on DioException catch (e) {
    print('Exception when calling V1Api->operationsTicketsList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **operationsTicketsRetrieve**
> operationsTicketsRetrieve(publicNumber)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String publicNumber = publicNumber_example; // String |

try {
    api.operationsTicketsRetrieve(publicNumber);
} on DioException catch (e) {
    print('Exception when calling V1Api->operationsTicketsRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **publicNumber** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1AssistantConversationsCreate**
> v1AssistantConversationsCreate(xAssistantSession, assistantInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String xAssistantSession = xAssistantSession_example; // String |
final AssistantInput assistantInput = ; // AssistantInput |

try {
    api.v1AssistantConversationsCreate(xAssistantSession, assistantInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1AssistantConversationsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **xAssistantSession** | **String**|  |
 **assistantInput** | [**AssistantInput**](AssistantInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1AssistantConversationsMessagesCreate**
> v1AssistantConversationsMessagesCreate(xAssistantSession, conversationId, assistantInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String xAssistantSession = xAssistantSession_example; // String |
final String conversationId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final AssistantInput assistantInput = ; // AssistantInput |

try {
    api.v1AssistantConversationsMessagesCreate(xAssistantSession, conversationId, assistantInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1AssistantConversationsMessagesCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **xAssistantSession** | **String**|  |
 **conversationId** | **String**|  |
 **assistantInput** | [**AssistantInput**](AssistantInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1AssistantConversationsStreamRetrieve**
> String v1AssistantConversationsStreamRetrieve(xAssistantSession, conversationId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String xAssistantSession = xAssistantSession_example; // String |
final String conversationId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    final response = api.v1AssistantConversationsStreamRetrieve(xAssistantSession, conversationId);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1AssistantConversationsStreamRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **xAssistantSession** | **String**|  |
 **conversationId** | **String**|  |

### Return type

**String**

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1AssistantRealtimeSessionsCreate**
> v1AssistantRealtimeSessionsCreate(realtimeSessionInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final RealtimeSessionInput realtimeSessionInput = ; // RealtimeSessionInput |

try {
    api.v1AssistantRealtimeSessionsCreate(realtimeSessionInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1AssistantRealtimeSessionsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **realtimeSessionInput** | [**RealtimeSessionInput**](RealtimeSessionInput.md)|  | [optional]

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1AuthAccountMergeRequestCreate**
> AccountMergeRequest v1AuthAccountMergeRequestCreate(accountMergeRequest)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final AccountMergeRequest accountMergeRequest = ; // AccountMergeRequest |

try {
    final response = api.v1AuthAccountMergeRequestCreate(accountMergeRequest);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1AuthAccountMergeRequestCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **accountMergeRequest** | [**AccountMergeRequest**](AccountMergeRequest.md)|  |

### Return type

[**AccountMergeRequest**](AccountMergeRequest.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1AuthAccountMergeVerifyCreate**
> AccountMergeVerify v1AuthAccountMergeVerifyCreate(accountMergeVerify)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final AccountMergeVerify accountMergeVerify = ; // AccountMergeVerify |

try {
    final response = api.v1AuthAccountMergeVerifyCreate(accountMergeVerify);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1AuthAccountMergeVerifyCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **accountMergeVerify** | [**AccountMergeVerify**](AccountMergeVerify.md)|  |

### Return type

[**AccountMergeVerify**](AccountMergeVerify.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1AuthLogoutCreate**
> v1AuthLogoutCreate()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1AuthLogoutCreate();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1AuthLogoutCreate: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1AuthMfaTotpEnrollCreate**
> MfaEnroll v1AuthMfaTotpEnrollCreate(mfaEnroll)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final MfaEnroll mfaEnroll = ; // MfaEnroll |

try {
    final response = api.v1AuthMfaTotpEnrollCreate(mfaEnroll);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1AuthMfaTotpEnrollCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **mfaEnroll** | [**MfaEnroll**](MfaEnroll.md)|  |

### Return type

[**MfaEnroll**](MfaEnroll.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1AuthMfaVerifyCreate**
> MfaVerify v1AuthMfaVerifyCreate(mfaVerify)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final MfaVerify mfaVerify = ; // MfaVerify |

try {
    final response = api.v1AuthMfaVerifyCreate(mfaVerify);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1AuthMfaVerifyCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **mfaVerify** | [**MfaVerify**](MfaVerify.md)|  |

### Return type

[**MfaVerify**](MfaVerify.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1AuthOtpRequestCreate**
> OtpRequest v1AuthOtpRequestCreate(otpRequest)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final OtpRequest otpRequest = ; // OtpRequest |

try {
    final response = api.v1AuthOtpRequestCreate(otpRequest);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1AuthOtpRequestCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **otpRequest** | [**OtpRequest**](OtpRequest.md)|  |

### Return type

[**OtpRequest**](OtpRequest.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1AuthOtpVerifyCreate**
> OtpVerify v1AuthOtpVerifyCreate(otpVerify)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final OtpVerify otpVerify = ; // OtpVerify |

try {
    final response = api.v1AuthOtpVerifyCreate(otpVerify);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1AuthOtpVerifyCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **otpVerify** | [**OtpVerify**](OtpVerify.md)|  |

### Return type

[**OtpVerify**](OtpVerify.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1AuthRefreshCreate**
> Refresh v1AuthRefreshCreate(refresh)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final Refresh refresh = ; // Refresh |

try {
    final response = api.v1AuthRefreshCreate(refresh);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1AuthRefreshCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **refresh** | [**Refresh**](Refresh.md)|  | [optional]

### Return type

[**Refresh**](Refresh.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CatalogCategoriesList**
> BuiltList<Category> v1CatalogCategoriesList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1CatalogCategoriesList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CatalogCategoriesList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;Category&gt;**](Category.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CatalogCategoriesRetrieve**
> Category v1CatalogCategoriesRetrieve(slug)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String slug = slug_example; // String |

try {
    final response = api.v1CatalogCategoriesRetrieve(slug);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CatalogCategoriesRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **slug** | **String**|  |

### Return type

[**Category**](Category.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CatalogProductsAudioRetrieve**
> v1CatalogProductsAudioRetrieve(slug)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String slug = slug_example; // String |

try {
    api.v1CatalogProductsAudioRetrieve(slug);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CatalogProductsAudioRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **slug** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CatalogProductsOffersRetrieve**
> BuiltMap<String, JsonObject?> v1CatalogProductsOffersRetrieve(slug)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String slug = slug_example; // String |

try {
    final response = api.v1CatalogProductsOffersRetrieve(slug);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CatalogProductsOffersRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **slug** | **String**|  |

### Return type

[**BuiltMap&lt;String, JsonObject?&gt;**](JsonObject.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CatalogProposalsCreate**
> ProposalResult v1CatalogProposalsCreate(proposal)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final Proposal proposal = ; // Proposal |

try {
    final response = api.v1CatalogProposalsCreate(proposal);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CatalogProposalsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **proposal** | [**Proposal**](Proposal.md)|  |

### Return type

[**ProposalResult**](ProposalResult.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CatalogSkusRetrieve**
> PublicDocument v1CatalogSkusRetrieve(skuId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String skuId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    final response = api.v1CatalogSkusRetrieve(skuId);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CatalogSkusRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **skuId** | **String**|  |

### Return type

[**PublicDocument**](PublicDocument.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceCartBundlesCreate**
> CartOutput v1CommerceCartBundlesCreate(bundleInput, xCartToken)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final BundleInput bundleInput = ; // BundleInput |
final String xCartToken = xCartToken_example; // String | Opaque guest-cart capability returned only when a guest cart is created.

try {
    final response = api.v1CommerceCartBundlesCreate(bundleInput, xCartToken);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceCartBundlesCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **bundleInput** | [**BundleInput**](BundleInput.md)|  |
 **xCartToken** | **String**| Opaque guest-cart capability returned only when a guest cart is created. | [optional]

### Return type

[**CartOutput**](CartOutput.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceCartCreate**
> CartOutput v1CommerceCartCreate(cartCreate)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final CartCreate cartCreate = ; // CartCreate |

try {
    final response = api.v1CommerceCartCreate(cartCreate);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceCartCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cartCreate** | [**CartCreate**](CartCreate.md)|  | [optional]

### Return type

[**CartOutput**](CartOutput.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceCartLinesCreate**
> CartOutput v1CommerceCartLinesCreate(cartLineInput, xCartToken)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final CartLineInput cartLineInput = ; // CartLineInput |
final String xCartToken = xCartToken_example; // String | Opaque guest-cart capability returned only when a guest cart is created.

try {
    final response = api.v1CommerceCartLinesCreate(cartLineInput, xCartToken);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceCartLinesCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cartLineInput** | [**CartLineInput**](CartLineInput.md)|  |
 **xCartToken** | **String**| Opaque guest-cart capability returned only when a guest cart is created. | [optional]

### Return type

[**CartOutput**](CartOutput.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceCartLinesDestroy**
> v1CommerceCartLinesDestroy(lineId, xCartToken)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String lineId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final String xCartToken = xCartToken_example; // String | Opaque guest-cart capability returned only when a guest cart is created.

try {
    api.v1CommerceCartLinesDestroy(lineId, xCartToken);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceCartLinesDestroy: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **lineId** | **String**|  |
 **xCartToken** | **String**| Opaque guest-cart capability returned only when a guest cart is created. | [optional]

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceCartLinesPartialUpdate**
> CartOutput v1CommerceCartLinesPartialUpdate(lineId, xCartToken, patchedCartLineUpdate)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String lineId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final String xCartToken = xCartToken_example; // String | Opaque guest-cart capability returned only when a guest cart is created.
final PatchedCartLineUpdate patchedCartLineUpdate = ; // PatchedCartLineUpdate |

try {
    final response = api.v1CommerceCartLinesPartialUpdate(lineId, xCartToken, patchedCartLineUpdate);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceCartLinesPartialUpdate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **lineId** | **String**|  |
 **xCartToken** | **String**| Opaque guest-cart capability returned only when a guest cart is created. | [optional]
 **patchedCartLineUpdate** | [**PatchedCartLineUpdate**](PatchedCartLineUpdate.md)|  | [optional]

### Return type

[**CartOutput**](CartOutput.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceCartMergeCreate**
> CartOutput v1CommerceCartMergeCreate(cartMerge)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final CartMerge cartMerge = ; // CartMerge |

try {
    final response = api.v1CommerceCartMergeCreate(cartMerge);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceCartMergeCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cartMerge** | [**CartMerge**](CartMerge.md)|  |

### Return type

[**CartOutput**](CartOutput.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceCartRetrieve**
> CartOutput v1CommerceCartRetrieve(xCartToken)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String xCartToken = xCartToken_example; // String | Opaque guest-cart capability returned only when a guest cart is created.

try {
    final response = api.v1CommerceCartRetrieve(xCartToken);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceCartRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **xCartToken** | **String**| Opaque guest-cart capability returned only when a guest cart is created. | [optional]

### Return type

[**CartOutput**](CartOutput.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceCartSavedItemsCreate**
> v1CommerceCartSavedItemsCreate(savedForLaterInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final SavedForLaterInput savedForLaterInput = ; // SavedForLaterInput |

try {
    api.v1CommerceCartSavedItemsCreate(savedForLaterInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceCartSavedItemsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **savedForLaterInput** | [**SavedForLaterInput**](SavedForLaterInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceCartSavedItemsDestroy**
> v1CommerceCartSavedItemsDestroy(itemId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String itemId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    api.v1CommerceCartSavedItemsDestroy(itemId);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceCartSavedItemsDestroy: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **itemId** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceCartSavedItemsRetrieve**
> v1CommerceCartSavedItemsRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1CommerceCartSavedItemsRetrieve();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceCartSavedItemsRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceCartShippingOptionsCreate**
> ShippingOptionsOutput v1CommerceCartShippingOptionsCreate(shippingOptionsInput, xCartToken)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final ShippingOptionsInput shippingOptionsInput = ; // ShippingOptionsInput |
final String xCartToken = xCartToken_example; // String | Opaque guest-cart capability returned only when a guest cart is created.

try {
    final response = api.v1CommerceCartShippingOptionsCreate(shippingOptionsInput, xCartToken);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceCartShippingOptionsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **shippingOptionsInput** | [**ShippingOptionsInput**](ShippingOptionsInput.md)|  |
 **xCartToken** | **String**| Opaque guest-cart capability returned only when a guest cart is created. | [optional]

### Return type

[**ShippingOptionsOutput**](ShippingOptionsOutput.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceCheckoutDocumentsRetrieve**
> CheckoutDocumentsOutput v1CommerceCheckoutDocumentsRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1CommerceCheckoutDocumentsRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceCheckoutDocumentsRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**CheckoutDocumentsOutput**](CheckoutDocumentsOutput.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceCheckoutsCodCreate**
> OrderOutput v1CommerceCheckoutsCodCreate(checkoutId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String checkoutId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    final response = api.v1CommerceCheckoutsCodCreate(checkoutId);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceCheckoutsCodCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **checkoutId** | **String**|  |

### Return type

[**OrderOutput**](OrderOutput.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceCheckoutsConfirmCreate**
> CheckoutOutput v1CommerceCheckoutsConfirmCreate(checkoutId, checkoutConfirm, xCartToken)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String checkoutId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final CheckoutConfirm checkoutConfirm = ; // CheckoutConfirm |
final String xCartToken = xCartToken_example; // String | Opaque guest-cart capability returned only when a guest cart is created.

try {
    final response = api.v1CommerceCheckoutsConfirmCreate(checkoutId, checkoutConfirm, xCartToken);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceCheckoutsConfirmCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **checkoutId** | **String**|  |
 **checkoutConfirm** | [**CheckoutConfirm**](CheckoutConfirm.md)|  |
 **xCartToken** | **String**| Opaque guest-cart capability returned only when a guest cart is created. | [optional]

### Return type

[**CheckoutOutput**](CheckoutOutput.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceCheckoutsCreate**
> CheckoutOutput v1CommerceCheckoutsCreate(idempotencyKey, checkoutInput, xCartToken)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String idempotencyKey = idempotencyKey_example; // String | Unique operation key bound to the canonical request payload.
final CheckoutInput checkoutInput = ; // CheckoutInput |
final String xCartToken = xCartToken_example; // String | Opaque guest-cart capability returned only when a guest cart is created.

try {
    final response = api.v1CommerceCheckoutsCreate(idempotencyKey, checkoutInput, xCartToken);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceCheckoutsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **idempotencyKey** | **String**| Unique operation key bound to the canonical request payload. |
 **checkoutInput** | [**CheckoutInput**](CheckoutInput.md)|  |
 **xCartToken** | **String**| Opaque guest-cart capability returned only when a guest cart is created. | [optional]

### Return type

[**CheckoutOutput**](CheckoutOutput.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceCheckoutsPaymentOptionsRetrieve**
> v1CommerceCheckoutsPaymentOptionsRetrieve(checkoutId, xCartToken)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String checkoutId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final String xCartToken = xCartToken_example; // String | Opaque guest-cart capability returned only when a guest cart is created.

try {
    api.v1CommerceCheckoutsPaymentOptionsRetrieve(checkoutId, xCartToken);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceCheckoutsPaymentOptionsRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **checkoutId** | **String**|  |
 **xCartToken** | **String**| Opaque guest-cart capability returned only when a guest cart is created. | [optional]

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceCheckoutsPaymentsCreate**
> PaymentOutput v1CommerceCheckoutsPaymentsCreate(idempotencyKey, checkoutId, xCartToken, paymentIntentInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String idempotencyKey = idempotencyKey_example; // String | Unique operation key bound to the canonical request payload.
final String checkoutId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final String xCartToken = xCartToken_example; // String | Opaque guest-cart capability returned only when a guest cart is created.
final PaymentIntentInput paymentIntentInput = ; // PaymentIntentInput |

try {
    final response = api.v1CommerceCheckoutsPaymentsCreate(idempotencyKey, checkoutId, xCartToken, paymentIntentInput);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceCheckoutsPaymentsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **idempotencyKey** | **String**| Unique operation key bound to the canonical request payload. |
 **checkoutId** | **String**|  |
 **xCartToken** | **String**| Opaque guest-cart capability returned only when a guest cart is created. | [optional]
 **paymentIntentInput** | [**PaymentIntentInput**](PaymentIntentInput.md)|  | [optional]

### Return type

[**PaymentOutput**](PaymentOutput.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceCheckoutsRetrieve**
> CheckoutOutput v1CommerceCheckoutsRetrieve(checkoutId, xCartToken)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String checkoutId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final String xCartToken = xCartToken_example; // String | Opaque guest-cart capability returned only when a guest cart is created.

try {
    final response = api.v1CommerceCheckoutsRetrieve(checkoutId, xCartToken);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceCheckoutsRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **checkoutId** | **String**|  |
 **xCartToken** | **String**| Opaque guest-cart capability returned only when a guest cart is created. | [optional]

### Return type

[**CheckoutOutput**](CheckoutOutput.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceConsoleDashboardRetrieve**
> CommerceDashboardOutput v1CommerceConsoleDashboardRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1CommerceConsoleDashboardRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceConsoleDashboardRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**CommerceDashboardOutput**](CommerceDashboardOutput.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceConsoleInstallmentsApplicationsDecisionCreate**
> v1CommerceConsoleInstallmentsApplicationsDecisionCreate(applicationId, installmentDecisionInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String applicationId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final InstallmentDecisionInput installmentDecisionInput = ; // InstallmentDecisionInput |

try {
    api.v1CommerceConsoleInstallmentsApplicationsDecisionCreate(applicationId, installmentDecisionInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceConsoleInstallmentsApplicationsDecisionCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **applicationId** | **String**|  |
 **installmentDecisionInput** | [**InstallmentDecisionInput**](InstallmentDecisionInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceConsoleOperationsRetrieve**
> BuiltMap<String, JsonObject?> v1CommerceConsoleOperationsRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1CommerceConsoleOperationsRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceConsoleOperationsRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltMap&lt;String, JsonObject?&gt;**](JsonObject.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceConsolePaymentProvidersCreate**
> v1CommerceConsolePaymentProvidersCreate(paymentProviderConfigInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final PaymentProviderConfigInput paymentProviderConfigInput = ; // PaymentProviderConfigInput |

try {
    api.v1CommerceConsolePaymentProvidersCreate(paymentProviderConfigInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceConsolePaymentProvidersCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **paymentProviderConfigInput** | [**PaymentProviderConfigInput**](PaymentProviderConfigInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceConsolePaymentProvidersRetrieve**
> v1CommerceConsolePaymentProvidersRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1CommerceConsolePaymentProvidersRetrieve();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceConsolePaymentProvidersRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceConsoleReconciliationCreate**
> ReconciliationOutput v1CommerceConsoleReconciliationCreate(reconciliationInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final ReconciliationInput reconciliationInput = ; // ReconciliationInput |

try {
    final response = api.v1CommerceConsoleReconciliationCreate(reconciliationInput);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceConsoleReconciliationCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **reconciliationInput** | [**ReconciliationInput**](ReconciliationInput.md)|  |

### Return type

[**ReconciliationOutput**](ReconciliationOutput.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceConsoleShippingTariffsRetrieve**
> v1CommerceConsoleShippingTariffsRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1CommerceConsoleShippingTariffsRetrieve();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceConsoleShippingTariffsRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceInstallmentsApplicationsCreate**
> v1CommerceInstallmentsApplicationsCreate(creditApplicationInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final CreditApplicationInput creditApplicationInput = ; // CreditApplicationInput |

try {
    api.v1CommerceInstallmentsApplicationsCreate(creditApplicationInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceInstallmentsApplicationsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **creditApplicationInput** | [**CreditApplicationInput**](CreditApplicationInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceInstallmentsApplicationsRetrieve**
> v1CommerceInstallmentsApplicationsRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1CommerceInstallmentsApplicationsRetrieve();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceInstallmentsApplicationsRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceInstallmentsQuotesCreate**
> v1CommerceInstallmentsQuotesCreate(installmentQuoteInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final InstallmentQuoteInput installmentQuoteInput = ; // InstallmentQuoteInput |

try {
    api.v1CommerceInstallmentsQuotesCreate(installmentQuoteInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceInstallmentsQuotesCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **installmentQuoteInput** | [**InstallmentQuoteInput**](InstallmentQuoteInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceOptionsRetrieve**
> CommerceOptionsOutput v1CommerceOptionsRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1CommerceOptionsRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceOptionsRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**CommerceOptionsOutput**](CommerceOptionsOutput.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommercePaymentsRetrieve**
> PaymentOutput v1CommercePaymentsRetrieve(paymentId, xCartToken)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String paymentId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final String xCartToken = xCartToken_example; // String | Opaque guest-cart capability returned only when a guest cart is created.

try {
    final response = api.v1CommercePaymentsRetrieve(paymentId, xCartToken);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommercePaymentsRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **paymentId** | **String**|  |
 **xCartToken** | **String**| Opaque guest-cart capability returned only when a guest cart is created. | [optional]

### Return type

[**PaymentOutput**](PaymentOutput.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommercePaymentsSandboxCompleteCreate**
> PaymentOutput v1CommercePaymentsSandboxCompleteCreate(sandboxPayment)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final SandboxPayment sandboxPayment = ; // SandboxPayment |

try {
    final response = api.v1CommercePaymentsSandboxCompleteCreate(sandboxPayment);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommercePaymentsSandboxCompleteCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **sandboxPayment** | [**SandboxPayment**](SandboxPayment.md)|  |

### Return type

[**PaymentOutput**](PaymentOutput.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommercePaymentsWebhooksCreate**
> WebhookOutput v1CommercePaymentsWebhooksCreate(xPaymentSignature, provider, webhook)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String xPaymentSignature = xPaymentSignature_example; // String | Provider signature over the canonical webhook payload.
final String provider = provider_example; // String |
final Webhook webhook = ; // Webhook |

try {
    final response = api.v1CommercePaymentsWebhooksCreate(xPaymentSignature, provider, webhook);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommercePaymentsWebhooksCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **xPaymentSignature** | **String**| Provider signature over the canonical webhook payload. |
 **provider** | **String**|  |
 **webhook** | [**Webhook**](Webhook.md)|  |

### Return type

[**WebhookOutput**](WebhookOutput.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommercePaymentsZarinpalCallbackRetrieve**
> PaymentOutput v1CommercePaymentsZarinpalCallbackRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1CommercePaymentsZarinpalCallbackRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommercePaymentsZarinpalCallbackRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**PaymentOutput**](PaymentOutput.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommercePromotionsValidateCreate**
> v1CommercePromotionsValidateCreate(promotionValidationInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final PromotionValidationInput promotionValidationInput = ; // PromotionValidationInput |

try {
    api.v1CommercePromotionsValidateCreate(promotionValidationInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommercePromotionsValidateCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **promotionValidationInput** | [**PromotionValidationInput**](PromotionValidationInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceSellerOrdersRetrieve**
> OrderListOutput v1CommerceSellerOrdersRetrieve(xSellerID)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String xSellerID = xSellerID_example; // String | Requested seller workspace; membership is always resolved server-side.

try {
    final response = api.v1CommerceSellerOrdersRetrieve(xSellerID);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceSellerOrdersRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **xSellerID** | **String**| Requested seller workspace; membership is always resolved server-side. | [optional]

### Return type

[**OrderListOutput**](OrderListOutput.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceWaitlistCreate**
> WaitlistOutput v1CommerceWaitlistCreate(waitlistInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final WaitlistInput waitlistInput = ; // WaitlistInput |

try {
    final response = api.v1CommerceWaitlistCreate(waitlistInput);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceWaitlistCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **waitlistInput** | [**WaitlistInput**](WaitlistInput.md)|  |

### Return type

[**WaitlistOutput**](WaitlistOutput.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1CommerceWaitlistRetrieve**
> WaitlistListOutput v1CommerceWaitlistRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1CommerceWaitlistRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1CommerceWaitlistRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**WaitlistListOutput**](WaitlistListOutput.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ComparisonsSharedRetrieve**
> CompareResult v1ComparisonsSharedRetrieve(token)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String token = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    final response = api.v1ComparisonsSharedRetrieve(token);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ComparisonsSharedRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **token** | **String**|  |

### Return type

[**CompareResult**](CompareResult.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleApiAccessCheckCreate**
> v1ConsoleApiAccessCheckCreate()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1ConsoleApiAccessCheckCreate();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleApiAccessCheckCreate: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleApiAuditRetrieve**
> v1ConsoleApiAuditRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1ConsoleApiAuditRetrieve();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleApiAuditRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleApiRoleAssignmentsCreate**
> RoleAssignment v1ConsoleApiRoleAssignmentsCreate(roleAssignment)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final RoleAssignment roleAssignment = ; // RoleAssignment |

try {
    final response = api.v1ConsoleApiRoleAssignmentsCreate(roleAssignment);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleApiRoleAssignmentsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **roleAssignment** | [**RoleAssignment**](RoleAssignment.md)|  |

### Return type

[**RoleAssignment**](RoleAssignment.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleApiRoleAssignmentsDestroy**
> v1ConsoleApiRoleAssignmentsDestroy(assignmentId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String assignmentId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    api.v1ConsoleApiRoleAssignmentsDestroy(assignmentId);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleApiRoleAssignmentsDestroy: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **assignmentId** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleApiRoleAssignmentsRetrieve**
> RoleAssignment v1ConsoleApiRoleAssignmentsRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleApiRoleAssignmentsRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleApiRoleAssignmentsRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**RoleAssignment**](RoleAssignment.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleApiRolesRetrieve**
> v1ConsoleApiRolesRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1ConsoleApiRolesRetrieve();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleApiRolesRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogAttributesCreate**
> AttributeDefinition v1ConsoleCatalogAttributesCreate(attributeDefinition)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final AttributeDefinition attributeDefinition = ; // AttributeDefinition |

try {
    final response = api.v1ConsoleCatalogAttributesCreate(attributeDefinition);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogAttributesCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **attributeDefinition** | [**AttributeDefinition**](AttributeDefinition.md)|  |

### Return type

[**AttributeDefinition**](AttributeDefinition.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogAttributesList**
> BuiltList<AttributeDefinition> v1ConsoleCatalogAttributesList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleCatalogAttributesList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogAttributesList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;AttributeDefinition&gt;**](AttributeDefinition.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogDashboardRetrieve**
> Dashboard v1ConsoleCatalogDashboardRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleCatalogDashboardRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogDashboardRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**Dashboard**](Dashboard.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogDuplicatesMergeCreate**
> MergeResult v1ConsoleCatalogDuplicatesMergeCreate(duplicateId, reason)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String duplicateId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final Reason reason = ; // Reason |

try {
    final response = api.v1ConsoleCatalogDuplicatesMergeCreate(duplicateId, reason);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogDuplicatesMergeCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **duplicateId** | **String**|  |
 **reason** | [**Reason**](Reason.md)|  |

### Return type

[**MergeResult**](MergeResult.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogImportsApplyCreate**
> ImportBatch v1ConsoleCatalogImportsApplyCreate(batchId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String batchId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    final response = api.v1ConsoleCatalogImportsApplyCreate(batchId);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogImportsApplyCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **batchId** | **String**|  |

### Return type

[**ImportBatch**](ImportBatch.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogImportsCreate**
> ImportBatch v1ConsoleCatalogImportsCreate(importStage)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final ImportStage importStage = ; // ImportStage |

try {
    final response = api.v1ConsoleCatalogImportsCreate(importStage);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogImportsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **importStage** | [**ImportStage**](ImportStage.md)|  |

### Return type

[**ImportBatch**](ImportBatch.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogImportsList**
> BuiltList<ImportBatch> v1ConsoleCatalogImportsList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleCatalogImportsList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogImportsList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;ImportBatch&gt;**](ImportBatch.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogMasterCreate**
> BrandMaster v1ConsoleCatalogMasterCreate(entityType, brandMaster)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String entityType = entityType_example; // String |
final BrandMaster brandMaster = ; // BrandMaster |

try {
    final response = api.v1ConsoleCatalogMasterCreate(entityType, brandMaster);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogMasterCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **entityType** | **String**|  |
 **brandMaster** | [**BrandMaster**](BrandMaster.md)|  |

### Return type

[**BrandMaster**](BrandMaster.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogMediaApproveCreate**
> MediaAsset v1ConsoleCatalogMediaApproveCreate(assetId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String assetId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    final response = api.v1ConsoleCatalogMediaApproveCreate(assetId);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogMediaApproveCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **assetId** | **String**|  |

### Return type

[**MediaAsset**](MediaAsset.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogMediaCreate**
> MediaAsset v1ConsoleCatalogMediaCreate(mediaAsset)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final MediaAsset mediaAsset = ; // MediaAsset |

try {
    final response = api.v1ConsoleCatalogMediaCreate(mediaAsset);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogMediaCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **mediaAsset** | [**MediaAsset**](MediaAsset.md)|  |

### Return type

[**MediaAsset**](MediaAsset.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogMediaList**
> BuiltList<MediaAsset> v1ConsoleCatalogMediaList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleCatalogMediaList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogMediaList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;MediaAsset&gt;**](MediaAsset.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogQueueRetrieve**
> Queue v1ConsoleCatalogQueueRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleCatalogQueueRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogQueueRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**Queue**](Queue.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogRecallsActivateCreate**
> Recall v1ConsoleCatalogRecallsActivateCreate(recallId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String recallId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    final response = api.v1ConsoleCatalogRecallsActivateCreate(recallId);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogRecallsActivateCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **recallId** | **String**|  |

### Return type

[**Recall**](Recall.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogRecallsCreate**
> Recall v1ConsoleCatalogRecallsCreate(recall)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final Recall recall = ; // Recall |

try {
    final response = api.v1ConsoleCatalogRecallsCreate(recall);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogRecallsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **recall** | [**Recall**](Recall.md)|  |

### Return type

[**Recall**](Recall.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogRecallsList**
> BuiltList<Recall> v1ConsoleCatalogRecallsList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleCatalogRecallsList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogRecallsList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;Recall&gt;**](Recall.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogRevisionsCreate**
> Revision v1ConsoleCatalogRevisionsCreate(revisionCreate)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final RevisionCreate revisionCreate = ; // RevisionCreate |

try {
    final response = api.v1ConsoleCatalogRevisionsCreate(revisionCreate);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogRevisionsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **revisionCreate** | [**RevisionCreate**](RevisionCreate.md)|  |

### Return type

[**Revision**](Revision.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogRevisionsList**
> BuiltList<Revision> v1ConsoleCatalogRevisionsList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleCatalogRevisionsList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogRevisionsList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;Revision&gt;**](Revision.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogRevisionsPublishCreate**
> Revision v1ConsoleCatalogRevisionsPublishCreate(revisionId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String revisionId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    final response = api.v1ConsoleCatalogRevisionsPublishCreate(revisionId);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogRevisionsPublishCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **revisionId** | **String**|  |

### Return type

[**Revision**](Revision.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogRevisionsRetrieve**
> Revision v1ConsoleCatalogRevisionsRetrieve(revisionId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String revisionId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    final response = api.v1ConsoleCatalogRevisionsRetrieve(revisionId);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogRevisionsRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **revisionId** | **String**|  |

### Return type

[**Revision**](Revision.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogRevisionsReviewCreate**
> Revision v1ConsoleCatalogRevisionsReviewCreate(revisionId, reviewAction)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String revisionId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final ReviewAction reviewAction = ; // ReviewAction |

try {
    final response = api.v1ConsoleCatalogRevisionsReviewCreate(revisionId, reviewAction);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogRevisionsReviewCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **revisionId** | **String**|  |
 **reviewAction** | [**ReviewAction**](ReviewAction.md)|  |

### Return type

[**Revision**](Revision.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogRevisionsSubmitCreate**
> Revision v1ConsoleCatalogRevisionsSubmitCreate(revisionId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String revisionId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    final response = api.v1ConsoleCatalogRevisionsSubmitCreate(revisionId);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogRevisionsSubmitCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **revisionId** | **String**|  |

### Return type

[**Revision**](Revision.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogRollbackCreate**
> Revision v1ConsoleCatalogRollbackCreate(entityId, entityType, reason)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String entityId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final String entityType = entityType_example; // String |
final Reason reason = ; // Reason |

try {
    final response = api.v1ConsoleCatalogRollbackCreate(entityId, entityType, reason);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogRollbackCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **entityId** | **String**|  |
 **entityType** | **String**|  |
 **reason** | [**Reason**](Reason.md)|  |

### Return type

[**Revision**](Revision.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogSourcesCreate**
> ModelSource v1ConsoleCatalogSourcesCreate(modelSource)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final ModelSource modelSource = ; // ModelSource |

try {
    final response = api.v1ConsoleCatalogSourcesCreate(modelSource);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogSourcesCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **modelSource** | [**ModelSource**](ModelSource.md)|  |

### Return type

[**ModelSource**](ModelSource.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogSourcesList**
> BuiltList<ModelSource> v1ConsoleCatalogSourcesList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleCatalogSourcesList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogSourcesList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;ModelSource&gt;**](ModelSource.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogSourcesSuspendCreate**
> SourceSuspensionResult v1ConsoleCatalogSourcesSuspendCreate(sourceId, reason)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String sourceId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final Reason reason = ; // Reason |

try {
    final response = api.v1ConsoleCatalogSourcesSuspendCreate(sourceId, reason);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogSourcesSuspendCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **sourceId** | **String**|  |
 **reason** | [**Reason**](Reason.md)|  |

### Return type

[**SourceSuspensionResult**](SourceSuspensionResult.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogTaxonomyCreate**
> Category v1ConsoleCatalogTaxonomyCreate(category)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final Category category = ; // Category |

try {
    final response = api.v1ConsoleCatalogTaxonomyCreate(category);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogTaxonomyCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **category** | [**Category**](Category.md)|  |

### Return type

[**Category**](Category.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleCatalogTaxonomyList**
> BuiltList<Category> v1ConsoleCatalogTaxonomyList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleCatalogTaxonomyList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleCatalogTaxonomyList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;Category&gt;**](Category.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleDiscoveryContentCreate**
> ContentEntry v1ConsoleDiscoveryContentCreate(contentEntry)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final ContentEntry contentEntry = ; // ContentEntry |

try {
    final response = api.v1ConsoleDiscoveryContentCreate(contentEntry);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleDiscoveryContentCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **contentEntry** | [**ContentEntry**](ContentEntry.md)|  |

### Return type

[**ContentEntry**](ContentEntry.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleDiscoveryContentList**
> BuiltList<ContentEntry> v1ConsoleDiscoveryContentList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleDiscoveryContentList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleDiscoveryContentList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;ContentEntry&gt;**](ContentEntry.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleDiscoveryContentRevisionsCreate**
> ContentRevision v1ConsoleDiscoveryContentRevisionsCreate(contentRevisionInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final ContentRevisionInput contentRevisionInput = ; // ContentRevisionInput |

try {
    final response = api.v1ConsoleDiscoveryContentRevisionsCreate(contentRevisionInput);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleDiscoveryContentRevisionsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **contentRevisionInput** | [**ContentRevisionInput**](ContentRevisionInput.md)|  |

### Return type

[**ContentRevision**](ContentRevision.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleDiscoveryContentRevisionsList**
> BuiltList<ContentRevision> v1ConsoleDiscoveryContentRevisionsList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleDiscoveryContentRevisionsList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleDiscoveryContentRevisionsList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;ContentRevision&gt;**](ContentRevision.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleDiscoveryContentRevisionsPublishCreate**
> ContentRevision v1ConsoleDiscoveryContentRevisionsPublishCreate(revisionId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String revisionId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    final response = api.v1ConsoleDiscoveryContentRevisionsPublishCreate(revisionId);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleDiscoveryContentRevisionsPublishCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **revisionId** | **String**|  |

### Return type

[**ContentRevision**](ContentRevision.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleDiscoveryContentRevisionsReviewCreate**
> ContentRevision v1ConsoleDiscoveryContentRevisionsReviewCreate(revisionId, reviewInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String revisionId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final ReviewInput reviewInput = ; // ReviewInput |

try {
    final response = api.v1ConsoleDiscoveryContentRevisionsReviewCreate(revisionId, reviewInput);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleDiscoveryContentRevisionsReviewCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **revisionId** | **String**|  |
 **reviewInput** | [**ReviewInput**](ReviewInput.md)|  |

### Return type

[**ContentRevision**](ContentRevision.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleDiscoveryContentRevisionsSubmitCreate**
> ContentRevision v1ConsoleDiscoveryContentRevisionsSubmitCreate(revisionId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String revisionId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    final response = api.v1ConsoleDiscoveryContentRevisionsSubmitCreate(revisionId);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleDiscoveryContentRevisionsSubmitCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **revisionId** | **String**|  |

### Return type

[**ContentRevision**](ContentRevision.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleDiscoveryDashboardRetrieve**
> v1ConsoleDiscoveryDashboardRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1ConsoleDiscoveryDashboardRetrieve();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleDiscoveryDashboardRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleDiscoveryGapsList**
> BuiltList<SearchGap> v1ConsoleDiscoveryGapsList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleDiscoveryGapsList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleDiscoveryGapsList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;SearchGap&gt;**](SearchGap.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleDiscoveryGapsTriageCreate**
> SearchGap v1ConsoleDiscoveryGapsTriageCreate(gapId, searchGapTriage)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String gapId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final SearchGapTriage searchGapTriage = ; // SearchGapTriage |

try {
    final response = api.v1ConsoleDiscoveryGapsTriageCreate(gapId, searchGapTriage);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleDiscoveryGapsTriageCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **gapId** | **String**|  |
 **searchGapTriage** | [**SearchGapTriage**](SearchGapTriage.md)|  |

### Return type

[**SearchGap**](SearchGap.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleDiscoveryGoldenEvaluateCreate**
> RelevanceResult v1ConsoleDiscoveryGoldenEvaluateCreate()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleDiscoveryGoldenEvaluateCreate();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleDiscoveryGoldenEvaluateCreate: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**RelevanceResult**](RelevanceResult.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleDiscoveryGoldenList**
> BuiltList<GoldenQuery> v1ConsoleDiscoveryGoldenList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleDiscoveryGoldenList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleDiscoveryGoldenList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;GoldenQuery&gt;**](GoldenQuery.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleDiscoveryIndexesCreate**
> SearchIndexRun v1ConsoleDiscoveryIndexesCreate()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleDiscoveryIndexesCreate();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleDiscoveryIndexesCreate: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**SearchIndexRun**](SearchIndexRun.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleDiscoveryIndexesList**
> BuiltList<SearchIndexRun> v1ConsoleDiscoveryIndexesList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleDiscoveryIndexesList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleDiscoveryIndexesList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;SearchIndexRun&gt;**](SearchIndexRun.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleDiscoverySuggestionsCreate**
> QuerySuggestion v1ConsoleDiscoverySuggestionsCreate(querySuggestion)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final QuerySuggestion querySuggestion = ; // QuerySuggestion |

try {
    final response = api.v1ConsoleDiscoverySuggestionsCreate(querySuggestion);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleDiscoverySuggestionsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **querySuggestion** | [**QuerySuggestion**](QuerySuggestion.md)|  |

### Return type

[**QuerySuggestion**](QuerySuggestion.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleDiscoverySuggestionsList**
> BuiltList<QuerySuggestion> v1ConsoleDiscoverySuggestionsList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleDiscoverySuggestionsList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleDiscoverySuggestionsList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;QuerySuggestion&gt;**](QuerySuggestion.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleDiscoverySynonymsActivateCreate**
> SynonymRule v1ConsoleDiscoverySynonymsActivateCreate(ruleId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String ruleId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    final response = api.v1ConsoleDiscoverySynonymsActivateCreate(ruleId);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleDiscoverySynonymsActivateCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ruleId** | **String**|  |

### Return type

[**SynonymRule**](SynonymRule.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleDiscoverySynonymsCreate**
> SynonymRule v1ConsoleDiscoverySynonymsCreate(synonymRule)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final SynonymRule synonymRule = ; // SynonymRule |

try {
    final response = api.v1ConsoleDiscoverySynonymsCreate(synonymRule);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleDiscoverySynonymsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **synonymRule** | [**SynonymRule**](SynonymRule.md)|  |

### Return type

[**SynonymRule**](SynonymRule.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleDiscoverySynonymsList**
> BuiltList<SynonymRule> v1ConsoleDiscoverySynonymsList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleDiscoverySynonymsList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleDiscoverySynonymsList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;SynonymRule&gt;**](SynonymRule.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleMarketplaceAppealsDecisionCreate**
> BuiltMap<String, JsonObject?> v1ConsoleMarketplaceAppealsDecisionCreate(appealId, appealDecision)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String appealId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final AppealDecision appealDecision = ; // AppealDecision |

try {
    final response = api.v1ConsoleMarketplaceAppealsDecisionCreate(appealId, appealDecision);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleMarketplaceAppealsDecisionCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **appealId** | **String**|  |
 **appealDecision** | [**AppealDecision**](AppealDecision.md)|  |

### Return type

[**BuiltMap&lt;String, JsonObject?&gt;**](JsonObject.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleMarketplaceAppealsRetrieve**
> BuiltMap<String, JsonObject?> v1ConsoleMarketplaceAppealsRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleMarketplaceAppealsRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleMarketplaceAppealsRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltMap&lt;String, JsonObject?&gt;**](JsonObject.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleMarketplaceApplicationsDecisionCreate**
> SellerApplication v1ConsoleMarketplaceApplicationsDecisionCreate(applicationId, applicationDecision)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String applicationId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final ApplicationDecision applicationDecision = ; // ApplicationDecision |

try {
    final response = api.v1ConsoleMarketplaceApplicationsDecisionCreate(applicationId, applicationDecision);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleMarketplaceApplicationsDecisionCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **applicationId** | **String**|  |
 **applicationDecision** | [**ApplicationDecision**](ApplicationDecision.md)|  |

### Return type

[**SellerApplication**](SellerApplication.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleMarketplaceApplicationsList**
> BuiltList<SellerApplication> v1ConsoleMarketplaceApplicationsList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleMarketplaceApplicationsList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleMarketplaceApplicationsList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;SellerApplication&gt;**](SellerApplication.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleMarketplaceCatalogGapsDecisionCreate**
> CatalogOfferGap v1ConsoleMarketplaceCatalogGapsDecisionCreate(gapId, gapDecision)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String gapId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final GapDecision gapDecision = ; // GapDecision |

try {
    final response = api.v1ConsoleMarketplaceCatalogGapsDecisionCreate(gapId, gapDecision);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleMarketplaceCatalogGapsDecisionCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **gapId** | **String**|  |
 **gapDecision** | [**GapDecision**](GapDecision.md)|  |

### Return type

[**CatalogOfferGap**](CatalogOfferGap.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleMarketplaceCatalogGapsList**
> BuiltList<CatalogOfferGap> v1ConsoleMarketplaceCatalogGapsList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleMarketplaceCatalogGapsList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleMarketplaceCatalogGapsList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;CatalogOfferGap&gt;**](CatalogOfferGap.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleMarketplaceDashboardRetrieve**
> BuiltMap<String, JsonObject?> v1ConsoleMarketplaceDashboardRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleMarketplaceDashboardRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleMarketplaceDashboardRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltMap&lt;String, JsonObject?&gt;**](JsonObject.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleMarketplaceDocumentsReviewCreate**
> SellerDocument v1ConsoleMarketplaceDocumentsReviewCreate(documentId, review)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String documentId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final Review review = ; // Review |

try {
    final response = api.v1ConsoleMarketplaceDocumentsReviewCreate(documentId, review);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleMarketplaceDocumentsReviewCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **documentId** | **String**|  |
 **review** | [**Review**](Review.md)|  |

### Return type

[**SellerDocument**](SellerDocument.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleMarketplaceEvidenceCreate**
> AuthenticityEvidence v1ConsoleMarketplaceEvidenceCreate(marketplaceEvidenceInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final MarketplaceEvidenceInput marketplaceEvidenceInput = ; // MarketplaceEvidenceInput |

try {
    final response = api.v1ConsoleMarketplaceEvidenceCreate(marketplaceEvidenceInput);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleMarketplaceEvidenceCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **marketplaceEvidenceInput** | [**MarketplaceEvidenceInput**](MarketplaceEvidenceInput.md)|  |

### Return type

[**AuthenticityEvidence**](AuthenticityEvidence.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleMarketplaceEvidenceReviewCreate**
> AuthenticityEvidence v1ConsoleMarketplaceEvidenceReviewCreate(evidenceId, review)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String evidenceId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final Review review = ; // Review |

try {
    final response = api.v1ConsoleMarketplaceEvidenceReviewCreate(evidenceId, review);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleMarketplaceEvidenceReviewCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **evidenceId** | **String**|  |
 **review** | [**Review**](Review.md)|  |

### Return type

[**AuthenticityEvidence**](AuthenticityEvidence.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleMarketplaceOffersRetrieve**
> BuiltMap<String, JsonObject?> v1ConsoleMarketplaceOffersRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleMarketplaceOffersRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleMarketplaceOffersRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltMap&lt;String, JsonObject?&gt;**](JsonObject.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleMarketplaceOffersReviewCreate**
> Offer v1ConsoleMarketplaceOffersReviewCreate(offerId, review)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String offerId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final Review review = ; // Review |

try {
    final response = api.v1ConsoleMarketplaceOffersReviewCreate(offerId, review);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleMarketplaceOffersReviewCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **offerId** | **String**|  |
 **review** | [**Review**](Review.md)|  |

### Return type

[**Offer**](Offer.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleMarketplacePricesReviewCreate**
> OfferPrice v1ConsoleMarketplacePricesReviewCreate(priceId, review)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String priceId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final Review review = ; // Review |

try {
    final response = api.v1ConsoleMarketplacePricesReviewCreate(priceId, review);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleMarketplacePricesReviewCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **priceId** | **String**|  |
 **review** | [**Review**](Review.md)|  |

### Return type

[**OfferPrice**](OfferPrice.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleMarketplaceSellersCapabilitiesCreate**
> SellerCapability v1ConsoleMarketplaceSellersCapabilitiesCreate(sellerId, capabilityInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String sellerId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final CapabilityInput capabilityInput = ; // CapabilityInput |

try {
    final response = api.v1ConsoleMarketplaceSellersCapabilitiesCreate(sellerId, capabilityInput);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleMarketplaceSellersCapabilitiesCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **sellerId** | **String**|  |
 **capabilityInput** | [**CapabilityInput**](CapabilityInput.md)|  |

### Return type

[**SellerCapability**](SellerCapability.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleMarketplaceSellersList**
> BuiltList<Seller> v1ConsoleMarketplaceSellersList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ConsoleMarketplaceSellersList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleMarketplaceSellersList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;Seller&gt;**](Seller.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleMarketplaceSellersRevalidateCreate**
> Seller v1ConsoleMarketplaceSellersRevalidateCreate(sellerId, revalidation)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String sellerId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final Revalidation revalidation = ; // Revalidation |

try {
    final response = api.v1ConsoleMarketplaceSellersRevalidateCreate(sellerId, revalidation);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleMarketplaceSellersRevalidateCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **sellerId** | **String**|  |
 **revalidation** | [**Revalidation**](Revalidation.md)|  |

### Return type

[**Seller**](Seller.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ConsoleMarketplaceSellersSuspendCreate**
> Seller v1ConsoleMarketplaceSellersSuspendCreate(sellerId, suspend)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String sellerId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final Suspend suspend = ; // Suspend |

try {
    final response = api.v1ConsoleMarketplaceSellersSuspendCreate(sellerId, suspend);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ConsoleMarketplaceSellersSuspendCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **sellerId** | **String**|  |
 **suspend** | [**Suspend**](Suspend.md)|  |

### Return type

[**Seller**](Seller.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ContentList**
> BuiltList<PublicContent> v1ContentList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1ContentList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ContentList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;PublicContent&gt;**](PublicContent.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ContentRetrieve**
> PublicContent v1ContentRetrieve(slug)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String slug = slug_example; // String |

try {
    final response = api.v1ContentRetrieve(slug);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1ContentRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **slug** | **String**|  |

### Return type

[**PublicContent**](PublicContent.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1DiscoveryAutocompleteList**
> BuiltList<AutocompleteItem> v1DiscoveryAutocompleteList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1DiscoveryAutocompleteList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1DiscoveryAutocompleteList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;AutocompleteItem&gt;**](AutocompleteItem.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1DiscoveryBarcodeRetrieve**
> IdentifyResult v1DiscoveryBarcodeRetrieve(code)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String code = code_example; // String |

try {
    final response = api.v1DiscoveryBarcodeRetrieve(code);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1DiscoveryBarcodeRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **code** | **String**|  |

### Return type

[**IdentifyResult**](IdentifyResult.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1DiscoveryCompareCreate**
> CompareResult v1DiscoveryCompareCreate(compareInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final CompareInput compareInput = ; // CompareInput |

try {
    final response = api.v1DiscoveryCompareCreate(compareInput);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1DiscoveryCompareCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **compareInput** | [**CompareInput**](CompareInput.md)|  |

### Return type

[**CompareResult**](CompareResult.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1DiscoveryEventsCreate**
> v1DiscoveryEventsCreate(searchEventInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final SearchEventInput searchEventInput = ; // SearchEventInput |

try {
    api.v1DiscoveryEventsCreate(searchEventInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1DiscoveryEventsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **searchEventInput** | [**SearchEventInput**](SearchEventInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1DiscoveryIdentifyCreate**
> IdentifyResult v1DiscoveryIdentifyCreate(identifyInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final IdentifyInput identifyInput = ; // IdentifyInput |

try {
    final response = api.v1DiscoveryIdentifyCreate(identifyInput);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1DiscoveryIdentifyCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **identifyInput** | [**IdentifyInput**](IdentifyInput.md)|  | [optional]

### Return type

[**IdentifyResult**](IdentifyResult.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1DiscoveryIdentifyImageCreate**
> IdentifyResult v1DiscoveryIdentifyImageCreate(image)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String image = image_example; // String |

try {
    final response = api.v1DiscoveryIdentifyImageCreate(image);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1DiscoveryIdentifyImageCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **image** | **String**|  |

### Return type

[**IdentifyResult**](IdentifyResult.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: multipart/form-data, application/x-www-form-urlencoded
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1DiscoverySearchRetrieve**
> SearchResult v1DiscoverySearchRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1DiscoverySearchRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1DiscoverySearchRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**SearchResult**](SearchResult.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1EngagementCareExperiencesCreate**
> v1EngagementCareExperiencesCreate(experienceInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final ExperienceInput experienceInput = ; // ExperienceInput |

try {
    api.v1EngagementCareExperiencesCreate(experienceInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1EngagementCareExperiencesCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **experienceInput** | [**ExperienceInput**](ExperienceInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1EngagementCareRemindersStopCreate**
> v1EngagementCareRemindersStopCreate(reminderId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String reminderId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    api.v1EngagementCareRemindersStopCreate(reminderId);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1EngagementCareRemindersStopCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **reminderId** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1EngagementConsoleUgcModerateCreate**
> v1EngagementConsoleUgcModerateCreate(reviewId, moderationInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String reviewId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final ModerationInput moderationInput = ; // ModerationInput |

try {
    api.v1EngagementConsoleUgcModerateCreate(reviewId, moderationInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1EngagementConsoleUgcModerateCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **reviewId** | **String**|  |
 **moderationInput** | [**ModerationInput**](ModerationInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1EngagementConsoleUgcRetrieve**
> v1EngagementConsoleUgcRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1EngagementConsoleUgcRetrieve();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1EngagementConsoleUgcRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1EngagementConsoleVocRetrieve**
> v1EngagementConsoleVocRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1EngagementConsoleVocRetrieve();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1EngagementConsoleVocRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1EngagementFeedbackCreate**
> v1EngagementFeedbackCreate(feedbackInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final FeedbackInput feedbackInput = ; // FeedbackInput |

try {
    api.v1EngagementFeedbackCreate(feedbackInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1EngagementFeedbackCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **feedbackInput** | [**FeedbackInput**](FeedbackInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1EngagementProductsVisualOptionsRetrieve**
> v1EngagementProductsVisualOptionsRetrieve(productSlug)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String productSlug = productSlug_example; // String |

try {
    api.v1EngagementProductsVisualOptionsRetrieve(productSlug);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1EngagementProductsVisualOptionsRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **productSlug** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1EngagementQuestionsAnswersCreate**
> v1EngagementQuestionsAnswersCreate(questionId, answerInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String questionId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final AnswerInput answerInput = ; // AnswerInput |

try {
    api.v1EngagementQuestionsAnswersCreate(questionId, answerInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1EngagementQuestionsAnswersCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **questionId** | **String**|  |
 **answerInput** | [**AnswerInput**](AnswerInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1EngagementReviewsAppealCreate**
> v1EngagementReviewsAppealCreate(reviewId, reviewAppealInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String reviewId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final ReviewAppealInput reviewAppealInput = ; // ReviewAppealInput |

try {
    api.v1EngagementReviewsAppealCreate(reviewId, reviewAppealInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1EngagementReviewsAppealCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **reviewId** | **String**|  |
 **reviewAppealInput** | [**ReviewAppealInput**](ReviewAppealInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1EngagementReviewsReportCreate**
> v1EngagementReviewsReportCreate(reviewId, reportInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String reviewId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final ReportInput reportInput = ; // ReportInput |

try {
    api.v1EngagementReviewsReportCreate(reviewId, reportInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1EngagementReviewsReportCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **reviewId** | **String**|  |
 **reportInput** | [**ReportInput**](ReportInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1EngagementReviewsResponsesCreate**
> v1EngagementReviewsResponsesCreate(reviewId, reviewResponseInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String reviewId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final ReviewResponseInput reviewResponseInput = ; // ReviewResponseInput |

try {
    api.v1EngagementReviewsResponsesCreate(reviewId, reviewResponseInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1EngagementReviewsResponsesCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **reviewId** | **String**|  |
 **reviewResponseInput** | [**ReviewResponseInput**](ReviewResponseInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1EngagementReviewsVoteCreate**
> v1EngagementReviewsVoteCreate(reviewId, voteInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String reviewId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final VoteInput voteInput = ; // VoteInput |

try {
    api.v1EngagementReviewsVoteCreate(reviewId, voteInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1EngagementReviewsVoteCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **reviewId** | **String**|  |
 **voteInput** | [**VoteInput**](VoteInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1EngagementVisualSessionsCreate**
> v1EngagementVisualSessionsCreate(visualSessionInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final VisualSessionInput visualSessionInput = ; // VisualSessionInput |

try {
    api.v1EngagementVisualSessionsCreate(visualSessionInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1EngagementVisualSessionsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **visualSessionInput** | [**VisualSessionInput**](VisualSessionInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1EngagementVisualSessionsDestroy**
> v1EngagementVisualSessionsDestroy(sessionId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String sessionId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    api.v1EngagementVisualSessionsDestroy(sessionId);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1EngagementVisualSessionsDestroy: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **sessionId** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1EngagementVisualSessionsMatchesCreate**
> v1EngagementVisualSessionsMatchesCreate(sessionId, visualMatchInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String sessionId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final VisualMatchInput visualMatchInput = ; // VisualMatchInput |

try {
    api.v1EngagementVisualSessionsMatchesCreate(sessionId, visualMatchInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1EngagementVisualSessionsMatchesCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **sessionId** | **String**|  |
 **visualMatchInput** | [**VisualMatchInput**](VisualMatchInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1EngagementVisualSessionsSavedLooksCreate**
> v1EngagementVisualSessionsSavedLooksCreate(sessionId, savedLookInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String sessionId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final SavedLookInput savedLookInput = ; // SavedLookInput |

try {
    api.v1EngagementVisualSessionsSavedLooksCreate(sessionId, savedLookInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1EngagementVisualSessionsSavedLooksCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **sessionId** | **String**|  |
 **savedLookInput** | [**SavedLookInput**](SavedLookInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1HealthLiveRetrieve**
> LiveHealth v1HealthLiveRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1HealthLiveRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1HealthLiveRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**LiveHealth**](LiveHealth.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1HealthReadyRetrieve**
> ReadyHealth v1HealthReadyRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1HealthReadyRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1HealthReadyRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**ReadyHealth**](ReadyHealth.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1InstallmentsApplicationsCreate**
> v1InstallmentsApplicationsCreate(creditApplicationInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final CreditApplicationInput creditApplicationInput = ; // CreditApplicationInput |

try {
    api.v1InstallmentsApplicationsCreate(creditApplicationInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1InstallmentsApplicationsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **creditApplicationInput** | [**CreditApplicationInput**](CreditApplicationInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1InstallmentsApplicationsRetrieve**
> v1InstallmentsApplicationsRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1InstallmentsApplicationsRetrieve();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1InstallmentsApplicationsRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1InstallmentsQuotesCreate**
> v1InstallmentsQuotesCreate(installmentQuoteInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final InstallmentQuoteInput installmentQuoteInput = ; // InstallmentQuoteInput |

try {
    api.v1InstallmentsQuotesCreate(installmentQuoteInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1InstallmentsQuotesCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **installmentQuoteInput** | [**InstallmentQuoteInput**](InstallmentQuoteInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MarketplaceSellersRetrieve**
> Seller v1MarketplaceSellersRetrieve(slug)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String slug = slug_example; // String |

try {
    final response = api.v1MarketplaceSellersRetrieve(slug);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MarketplaceSellersRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **slug** | **String**|  |

### Return type

[**Seller**](Seller.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeAddressesCreate**
> Address v1MeAddressesCreate(address)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final Address address = ; // Address |

try {
    final response = api.v1MeAddressesCreate(address);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeAddressesCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | [**Address**](Address.md)|  |

### Return type

[**Address**](Address.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeAddressesDestroy**
> v1MeAddressesDestroy(addressId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String addressId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    api.v1MeAddressesDestroy(addressId);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeAddressesDestroy: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **addressId** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeAddressesPartialUpdate**
> Address v1MeAddressesPartialUpdate(addressId, patchedAddress)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String addressId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final PatchedAddress patchedAddress = ; // PatchedAddress |

try {
    final response = api.v1MeAddressesPartialUpdate(addressId, patchedAddress);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeAddressesPartialUpdate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **addressId** | **String**|  |
 **patchedAddress** | [**PatchedAddress**](PatchedAddress.md)|  | [optional]

### Return type

[**Address**](Address.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeAddressesRetrieve**
> Address v1MeAddressesRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1MeAddressesRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeAddressesRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**Address**](Address.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeBeautyProfileDestroy**
> v1MeBeautyProfileDestroy()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1MeBeautyProfileDestroy();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeBeautyProfileDestroy: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeBeautyProfileRetrieve**
> BeautyProfile v1MeBeautyProfileRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1MeBeautyProfileRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeBeautyProfileRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BeautyProfile**](BeautyProfile.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeBeautyProfileUpdate**
> BeautyProfile v1MeBeautyProfileUpdate(beautyProfile)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final BeautyProfile beautyProfile = ; // BeautyProfile |

try {
    final response = api.v1MeBeautyProfileUpdate(beautyProfile);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeBeautyProfileUpdate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **beautyProfile** | [**BeautyProfile**](BeautyProfile.md)|  |

### Return type

[**BeautyProfile**](BeautyProfile.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeComparisonsCreate**
> ComparisonSet v1MeComparisonsCreate(savedComparisonInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final SavedComparisonInput savedComparisonInput = ; // SavedComparisonInput |

try {
    final response = api.v1MeComparisonsCreate(savedComparisonInput);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeComparisonsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **savedComparisonInput** | [**SavedComparisonInput**](SavedComparisonInput.md)|  |

### Return type

[**ComparisonSet**](ComparisonSet.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeComparisonsList**
> BuiltList<ComparisonSet> v1MeComparisonsList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1MeComparisonsList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeComparisonsList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;ComparisonSet&gt;**](ComparisonSet.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeConsentDocumentsRetrieve**
> ConsentDocument v1MeConsentDocumentsRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1MeConsentDocumentsRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeConsentDocumentsRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**ConsentDocument**](ConsentDocument.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeConsentsGrantCreate**
> ConsentAction v1MeConsentsGrantCreate(consentAction)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final ConsentAction consentAction = ; // ConsentAction |

try {
    final response = api.v1MeConsentsGrantCreate(consentAction);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeConsentsGrantCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **consentAction** | [**ConsentAction**](ConsentAction.md)|  |

### Return type

[**ConsentAction**](ConsentAction.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeConsentsWithdrawCreate**
> ConsentAction v1MeConsentsWithdrawCreate(consentAction)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final ConsentAction consentAction = ; // ConsentAction |

try {
    final response = api.v1MeConsentsWithdrawCreate(consentAction);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeConsentsWithdrawCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **consentAction** | [**ConsentAction**](ConsentAction.md)|  |

### Return type

[**ConsentAction**](ConsentAction.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeFollowsCreate**
> Follow v1MeFollowsCreate(follow)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final Follow follow = ; // Follow |

try {
    final response = api.v1MeFollowsCreate(follow);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeFollowsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **follow** | [**Follow**](Follow.md)|  |

### Return type

[**Follow**](Follow.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeFollowsDestroy**
> v1MeFollowsDestroy(itemId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String itemId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    api.v1MeFollowsDestroy(itemId);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeFollowsDestroy: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **itemId** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeFollowsList**
> BuiltList<Follow> v1MeFollowsList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1MeFollowsList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeFollowsList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;Follow&gt;**](Follow.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeIdentitiesCreate**
> IdentityLinkRequest v1MeIdentitiesCreate(identityLinkRequest)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final IdentityLinkRequest identityLinkRequest = ; // IdentityLinkRequest |

try {
    final response = api.v1MeIdentitiesCreate(identityLinkRequest);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeIdentitiesCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **identityLinkRequest** | [**IdentityLinkRequest**](IdentityLinkRequest.md)|  |

### Return type

[**IdentityLinkRequest**](IdentityLinkRequest.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeIdentitiesRetrieve**
> IdentityLinkRequest v1MeIdentitiesRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1MeIdentitiesRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeIdentitiesRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**IdentityLinkRequest**](IdentityLinkRequest.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeIdentitiesVerifyCreate**
> IdentityLinkVerify v1MeIdentitiesVerifyCreate(identityLinkVerify)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final IdentityLinkVerify identityLinkVerify = ; // IdentityLinkVerify |

try {
    final response = api.v1MeIdentitiesVerifyCreate(identityLinkVerify);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeIdentitiesVerifyCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **identityLinkVerify** | [**IdentityLinkVerify**](IdentityLinkVerify.md)|  |

### Return type

[**IdentityLinkVerify**](IdentityLinkVerify.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeInstallmentsCreate**
> v1MeInstallmentsCreate(creditApplicationInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final CreditApplicationInput creditApplicationInput = ; // CreditApplicationInput |

try {
    api.v1MeInstallmentsCreate(creditApplicationInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeInstallmentsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **creditApplicationInput** | [**CreditApplicationInput**](CreditApplicationInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeInstallmentsRetrieve**
> v1MeInstallmentsRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1MeInstallmentsRetrieve();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeInstallmentsRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeLoyaltyRetrieve**
> v1MeLoyaltyRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1MeLoyaltyRetrieve();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeLoyaltyRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MePartialUpdate**
> Profile v1MePartialUpdate(patchedProfile)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final PatchedProfile patchedProfile = ; // PatchedProfile |

try {
    final response = api.v1MePartialUpdate(patchedProfile);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MePartialUpdate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **patchedProfile** | [**PatchedProfile**](PatchedProfile.md)|  | [optional]

### Return type

[**Profile**](Profile.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MePreferencesNotificationsRetrieve**
> NotificationPreference v1MePreferencesNotificationsRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1MePreferencesNotificationsRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MePreferencesNotificationsRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**NotificationPreference**](NotificationPreference.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MePreferencesNotificationsUpdate**
> NotificationPreference v1MePreferencesNotificationsUpdate(notificationPreference)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final NotificationPreference notificationPreference = ; // NotificationPreference |

try {
    final response = api.v1MePreferencesNotificationsUpdate(notificationPreference);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MePreferencesNotificationsUpdate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **notificationPreference** | [**NotificationPreference**](NotificationPreference.md)|  |

### Return type

[**NotificationPreference**](NotificationPreference.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeRecentViewsCreate**
> v1MeRecentViewsCreate(recentViewInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final RecentViewInput recentViewInput = ; // RecentViewInput |

try {
    api.v1MeRecentViewsCreate(recentViewInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeRecentViewsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **recentViewInput** | [**RecentViewInput**](RecentViewInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeRecentViewsDestroy**
> v1MeRecentViewsDestroy()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1MeRecentViewsDestroy();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeRecentViewsDestroy: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeRecentViewsRetrieve**
> v1MeRecentViewsRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1MeRecentViewsRetrieve();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeRecentViewsRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeRetrieve**
> Profile v1MeRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1MeRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**Profile**](Profile.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeSavedSearchesCreate**
> SavedSearch v1MeSavedSearchesCreate(savedSearch)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final SavedSearch savedSearch = ; // SavedSearch |

try {
    final response = api.v1MeSavedSearchesCreate(savedSearch);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeSavedSearchesCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **savedSearch** | [**SavedSearch**](SavedSearch.md)|  |

### Return type

[**SavedSearch**](SavedSearch.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeSavedSearchesDestroy**
> v1MeSavedSearchesDestroy(itemId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String itemId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    api.v1MeSavedSearchesDestroy(itemId);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeSavedSearchesDestroy: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **itemId** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeSavedSearchesList**
> BuiltList<SavedSearch> v1MeSavedSearchesList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1MeSavedSearchesList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeSavedSearchesList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;SavedSearch&gt;**](SavedSearch.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeSavedSearchesPartialUpdate**
> SavedSearch v1MeSavedSearchesPartialUpdate(itemId, patchedSavedSearch)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String itemId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final PatchedSavedSearch patchedSavedSearch = ; // PatchedSavedSearch |

try {
    final response = api.v1MeSavedSearchesPartialUpdate(itemId, patchedSavedSearch);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeSavedSearchesPartialUpdate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **itemId** | **String**|  |
 **patchedSavedSearch** | [**PatchedSavedSearch**](PatchedSavedSearch.md)|  | [optional]

### Return type

[**SavedSearch**](SavedSearch.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeSessionsList**
> v1MeSessionsList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1MeSessionsList();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeSessionsList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeSessionsRevoke**
> v1MeSessionsRevoke(sessionId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String sessionId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    api.v1MeSessionsRevoke(sessionId);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeSessionsRevoke: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **sessionId** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeSessionsRevokeAll**
> v1MeSessionsRevokeAll()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1MeSessionsRevokeAll();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeSessionsRevokeAll: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeSubscriptionsCreate**
> v1MeSubscriptionsCreate(subscriptionInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final SubscriptionInput subscriptionInput = ; // SubscriptionInput |

try {
    api.v1MeSubscriptionsCreate(subscriptionInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeSubscriptionsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **subscriptionInput** | [**SubscriptionInput**](SubscriptionInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeSubscriptionsRetrieve**
> v1MeSubscriptionsRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1MeSubscriptionsRetrieve();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeSubscriptionsRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeWishlistsCreate**
> Wishlist v1MeWishlistsCreate(wishlist)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final Wishlist wishlist = ; // Wishlist |

try {
    final response = api.v1MeWishlistsCreate(wishlist);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeWishlistsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **wishlist** | [**Wishlist**](Wishlist.md)|  |

### Return type

[**Wishlist**](Wishlist.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeWishlistsDestroy**
> v1MeWishlistsDestroy(wishlistId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String wishlistId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    api.v1MeWishlistsDestroy(wishlistId);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeWishlistsDestroy: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **wishlistId** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeWishlistsItemsCreate**
> Wishlist v1MeWishlistsItemsCreate(wishlistId, wishlistItemInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String wishlistId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final WishlistItemInput wishlistItemInput = ; // WishlistItemInput |

try {
    final response = api.v1MeWishlistsItemsCreate(wishlistId, wishlistItemInput);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeWishlistsItemsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **wishlistId** | **String**|  |
 **wishlistItemInput** | [**WishlistItemInput**](WishlistItemInput.md)|  |

### Return type

[**Wishlist**](Wishlist.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeWishlistsItemsDestroy**
> v1MeWishlistsItemsDestroy(itemId, wishlistId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String itemId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final String wishlistId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    api.v1MeWishlistsItemsDestroy(itemId, wishlistId);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeWishlistsItemsDestroy: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **itemId** | **String**|  |
 **wishlistId** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeWishlistsList**
> BuiltList<Wishlist> v1MeWishlistsList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1MeWishlistsList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeWishlistsList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;Wishlist&gt;**](Wishlist.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeWishlistsPartialUpdate**
> Wishlist v1MeWishlistsPartialUpdate(wishlistId, patchedWishlist)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String wishlistId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final PatchedWishlist patchedWishlist = ; // PatchedWishlist |

try {
    final response = api.v1MeWishlistsPartialUpdate(wishlistId, patchedWishlist);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeWishlistsPartialUpdate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **wishlistId** | **String**|  |
 **patchedWishlist** | [**PatchedWishlist**](PatchedWishlist.md)|  | [optional]

### Return type

[**Wishlist**](Wishlist.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MeWishlistsRetrieve**
> Wishlist v1MeWishlistsRetrieve(wishlistId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String wishlistId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    final response = api.v1MeWishlistsRetrieve(wishlistId);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1MeWishlistsRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **wishlistId** | **String**|  |

### Return type

[**Wishlist**](Wishlist.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsAnalyticsEventsCreate**
> v1OperationsAnalyticsEventsCreate(idempotencyKey, analyticsInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String idempotencyKey = idempotencyKey_example; // String |
final AnalyticsInput analyticsInput = ; // AnalyticsInput |

try {
    api.v1OperationsAnalyticsEventsCreate(idempotencyKey, analyticsInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsAnalyticsEventsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **idempotencyKey** | **String**|  |
 **analyticsInput** | [**AnalyticsInput**](AnalyticsInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsAssistantAskCreate**
> v1OperationsAssistantAskCreate(xAssistantSession, assistantInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String xAssistantSession = xAssistantSession_example; // String |
final AssistantInput assistantInput = ; // AssistantInput |

try {
    api.v1OperationsAssistantAskCreate(xAssistantSession, assistantInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsAssistantAskCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **xAssistantSession** | **String**|  |
 **assistantInput** | [**AssistantInput**](AssistantInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsAssistantConversationsDestroy**
> v1OperationsAssistantConversationsDestroy(conversationId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String conversationId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    api.v1OperationsAssistantConversationsDestroy(conversationId);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsAssistantConversationsDestroy: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **conversationId** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsAssistantLiveFactsRetrieve**
> v1OperationsAssistantLiveFactsRetrieve(skuId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String skuId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    api.v1OperationsAssistantLiveFactsRetrieve(skuId);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsAssistantLiveFactsRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **skuId** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsAssistantToolsConfirmCreate**
> v1OperationsAssistantToolsConfirmCreate(toolId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String toolId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    api.v1OperationsAssistantToolsConfirmCreate(toolId);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsAssistantToolsConfirmCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **toolId** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsAssistantToolsCreate**
> v1OperationsAssistantToolsCreate(idempotencyKey, toolDraftInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String idempotencyKey = idempotencyKey_example; // String |
final ToolDraftInput toolDraftInput = ; // ToolDraftInput |

try {
    api.v1OperationsAssistantToolsCreate(idempotencyKey, toolDraftInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsAssistantToolsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **idempotencyKey** | **String**|  |
 **toolDraftInput** | [**ToolDraftInput**](ToolDraftInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsCarriersEventsCreate**
> v1OperationsCarriersEventsCreate(xCarrierSignature, carrierCode, carrierEventInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String xCarrierSignature = xCarrierSignature_example; // String |
final String carrierCode = carrierCode_example; // String |
final CarrierEventInput carrierEventInput = ; // CarrierEventInput |

try {
    api.v1OperationsCarriersEventsCreate(xCarrierSignature, carrierCode, carrierEventInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsCarriersEventsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **xCarrierSignature** | **String**|  |
 **carrierCode** | **String**|  |
 **carrierEventInput** | [**CarrierEventInput**](CarrierEventInput.md)|  |

### Return type

void (empty response body)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsConsoleAssistantEvaluateCreate**
> v1OperationsConsoleAssistantEvaluateCreate()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1OperationsConsoleAssistantEvaluateCreate();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsConsoleAssistantEvaluateCreate: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsConsoleAssistantProvidersCreate**
> v1OperationsConsoleAssistantProvidersCreate(aIProviderInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final AIProviderInput aIProviderInput = ; // AIProviderInput |

try {
    api.v1OperationsConsoleAssistantProvidersCreate(aIProviderInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsConsoleAssistantProvidersCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **aIProviderInput** | [**AIProviderInput**](AIProviderInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsConsoleAssistantProvidersRetrieve**
> v1OperationsConsoleAssistantProvidersRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1OperationsConsoleAssistantProvidersRetrieve();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsConsoleAssistantProvidersRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsConsoleAssistantResearchCreate**
> v1OperationsConsoleAssistantResearchCreate(aIResearchInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final AIResearchInput aIResearchInput = ; // AIResearchInput |

try {
    api.v1OperationsConsoleAssistantResearchCreate(aIResearchInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsConsoleAssistantResearchCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **aIResearchInput** | [**AIResearchInput**](AIResearchInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsConsoleAssistantResearchRetrieve**
> v1OperationsConsoleAssistantResearchRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1OperationsConsoleAssistantResearchRetrieve();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsConsoleAssistantResearchRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsConsoleDashboardRetrieve**
> v1OperationsConsoleDashboardRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1OperationsConsoleDashboardRetrieve();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsConsoleDashboardRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsConsoleExportsApproveCreate**
> v1OperationsConsoleExportsApproveCreate(exportId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String exportId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    api.v1OperationsConsoleExportsApproveCreate(exportId);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsConsoleExportsApproveCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **exportId** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsConsoleExportsCreate**
> v1OperationsConsoleExportsCreate(governedExportInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final GovernedExportInput governedExportInput = ; // GovernedExportInput |

try {
    api.v1OperationsConsoleExportsCreate(governedExportInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsConsoleExportsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **governedExportInput** | [**GovernedExportInput**](GovernedExportInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsConsoleFeatureFlagsCreate**
> v1OperationsConsoleFeatureFlagsCreate(key, featureFlagInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String key = key_example; // String |
final FeatureFlagInput featureFlagInput = ; // FeatureFlagInput |

try {
    api.v1OperationsConsoleFeatureFlagsCreate(key, featureFlagInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsConsoleFeatureFlagsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **key** | **String**|  |
 **featureFlagInput** | [**FeatureFlagInput**](FeatureFlagInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsConsoleFeatureFlagsRollbackCreate**
> v1OperationsConsoleFeatureFlagsRollbackCreate(key, featureFlagRollbackInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String key = key_example; // String |
final FeatureFlagRollbackInput featureFlagRollbackInput = ; // FeatureFlagRollbackInput |

try {
    api.v1OperationsConsoleFeatureFlagsRollbackCreate(key, featureFlagRollbackInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsConsoleFeatureFlagsRollbackCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **key** | **String**|  |
 **featureFlagRollbackInput** | [**FeatureFlagRollbackInput**](FeatureFlagRollbackInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsConsoleImpersonationCreate**
> v1OperationsConsoleImpersonationCreate(impersonationInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final ImpersonationInput impersonationInput = ; // ImpersonationInput |

try {
    api.v1OperationsConsoleImpersonationCreate(impersonationInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsConsoleImpersonationCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **impersonationInput** | [**ImpersonationInput**](ImpersonationInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsConsoleProductNarrationsAudioCreate**
> v1OperationsConsoleProductNarrationsAudioCreate(narrationId, productAudioPublishInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String narrationId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final ProductAudioPublishInput productAudioPublishInput = ; // ProductAudioPublishInput |

try {
    api.v1OperationsConsoleProductNarrationsAudioCreate(narrationId, productAudioPublishInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsConsoleProductNarrationsAudioCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **narrationId** | **String**|  |
 **productAudioPublishInput** | [**ProductAudioPublishInput**](ProductAudioPublishInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsConsoleProductNarrationsCreate**
> v1OperationsConsoleProductNarrationsCreate(narrationRequestInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final NarrationRequestInput narrationRequestInput = ; // NarrationRequestInput |

try {
    api.v1OperationsConsoleProductNarrationsCreate(narrationRequestInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsConsoleProductNarrationsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **narrationRequestInput** | [**NarrationRequestInput**](NarrationRequestInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsConsoleProductNarrationsScriptsCreate**
> v1OperationsConsoleProductNarrationsScriptsCreate(narrationId, narrationScriptInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String narrationId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final NarrationScriptInput narrationScriptInput = ; // NarrationScriptInput |

try {
    api.v1OperationsConsoleProductNarrationsScriptsCreate(narrationId, narrationScriptInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsConsoleProductNarrationsScriptsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **narrationId** | **String**|  |
 **narrationScriptInput** | [**NarrationScriptInput**](NarrationScriptInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsConsoleQueuesRetrieve**
> v1OperationsConsoleQueuesRetrieve(domain)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String domain = domain_example; // String |

try {
    api.v1OperationsConsoleQueuesRetrieve(domain);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsConsoleQueuesRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **domain** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsConsoleRefundsApproveCreate**
> v1OperationsConsoleRefundsApproveCreate(refundId, approvalInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String refundId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final ApprovalInput approvalInput = ; // ApprovalInput |

try {
    api.v1OperationsConsoleRefundsApproveCreate(refundId, approvalInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsConsoleRefundsApproveCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **refundId** | **String**|  |
 **approvalInput** | [**ApprovalInput**](ApprovalInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsConsoleRefundsCompleteCreate**
> v1OperationsConsoleRefundsCompleteCreate(refundId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String refundId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    api.v1OperationsConsoleRefundsCompleteCreate(refundId);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsConsoleRefundsCompleteCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **refundId** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsConsoleReturnDisputesResolveCreate**
> v1OperationsConsoleReturnDisputesResolveCreate(disputeId, returnDisputeResolution)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String disputeId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final ReturnDisputeResolution returnDisputeResolution = ; // ReturnDisputeResolution |

try {
    api.v1OperationsConsoleReturnDisputesResolveCreate(disputeId, returnDisputeResolution);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsConsoleReturnDisputesResolveCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **disputeId** | **String**|  |
 **returnDisputeResolution** | [**ReturnDisputeResolution**](ReturnDisputeResolution.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsConsoleReturnsInspectCreate**
> v1OperationsConsoleReturnsInspectCreate(returnId, inspectionInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String returnId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final InspectionInput inspectionInput = ; // InspectionInput |

try {
    api.v1OperationsConsoleReturnsInspectCreate(returnId, inspectionInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsConsoleReturnsInspectCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **returnId** | **String**|  |
 **inspectionInput** | [**InspectionInput**](InspectionInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsConsoleSettlementsApproveCreate**
> v1OperationsConsoleSettlementsApproveCreate(settlementId, approvalInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String settlementId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final ApprovalInput approvalInput = ; // ApprovalInput |

try {
    api.v1OperationsConsoleSettlementsApproveCreate(settlementId, approvalInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsConsoleSettlementsApproveCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **settlementId** | **String**|  |
 **approvalInput** | [**ApprovalInput**](ApprovalInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsConsoleSettlementsCreate**
> v1OperationsConsoleSettlementsCreate(settlementInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final SettlementInput settlementInput = ; // SettlementInput |

try {
    api.v1OperationsConsoleSettlementsCreate(settlementInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsConsoleSettlementsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **settlementInput** | [**SettlementInput**](SettlementInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsConsoleSettlementsPayCreate**
> v1OperationsConsoleSettlementsPayCreate(settlementId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String settlementId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    api.v1OperationsConsoleSettlementsPayCreate(settlementId);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsConsoleSettlementsPayCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **settlementId** | **String**|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsConsoleSourcingTransitionCreate**
> v1OperationsConsoleSourcingTransitionCreate(requestId, sourcingTransitionInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String requestId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final SourcingTransitionInput sourcingTransitionInput = ; // SourcingTransitionInput |

try {
    api.v1OperationsConsoleSourcingTransitionCreate(requestId, sourcingTransitionInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsConsoleSourcingTransitionCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **requestId** | **String**|  |
 **sourcingTransitionInput** | [**SourcingTransitionInput**](SourcingTransitionInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsConsoleSupportTicketsTransitionCreate**
> v1OperationsConsoleSupportTicketsTransitionCreate(ticketId, ticketTransitionInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String ticketId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final TicketTransitionInput ticketTransitionInput = ; // TicketTransitionInput |

try {
    api.v1OperationsConsoleSupportTicketsTransitionCreate(ticketId, ticketTransitionInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsConsoleSupportTicketsTransitionCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ticketId** | **String**|  |
 **ticketTransitionInput** | [**TicketTransitionInput**](TicketTransitionInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsLoyaltyRetrieve**
> v1OperationsLoyaltyRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1OperationsLoyaltyRetrieve();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsLoyaltyRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsMarketingPreferencesCreate**
> v1OperationsMarketingPreferencesCreate(marketingPreferenceInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final MarketingPreferenceInput marketingPreferenceInput = ; // MarketingPreferenceInput |

try {
    api.v1OperationsMarketingPreferencesCreate(marketingPreferenceInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsMarketingPreferencesCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **marketingPreferenceInput** | [**MarketingPreferenceInput**](MarketingPreferenceInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsMarketingPreferencesRetrieve**
> v1OperationsMarketingPreferencesRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1OperationsMarketingPreferencesRetrieve();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsMarketingPreferencesRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsReturnsDisputesCreate**
> v1OperationsReturnsDisputesCreate(publicNumber, returnDisputeInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String publicNumber = publicNumber_example; // String |
final ReturnDisputeInput returnDisputeInput = ; // ReturnDisputeInput |

try {
    api.v1OperationsReturnsDisputesCreate(publicNumber, returnDisputeInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsReturnsDisputesCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **publicNumber** | **String**|  |
 **returnDisputeInput** | [**ReturnDisputeInput**](ReturnDisputeInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsRiskAppealsCreate**
> v1OperationsRiskAppealsCreate(publicNumber, riskAppealInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String publicNumber = publicNumber_example; // String |
final RiskAppealInput riskAppealInput = ; // RiskAppealInput |

try {
    api.v1OperationsRiskAppealsCreate(publicNumber, riskAppealInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsRiskAppealsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **publicNumber** | **String**|  |
 **riskAppealInput** | [**RiskAppealInput**](RiskAppealInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsSellerOrdersPackagesCreate**
> v1OperationsSellerOrdersPackagesCreate(sellerOrderId, packageInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String sellerOrderId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final PackageInput packageInput = ; // PackageInput |

try {
    api.v1OperationsSellerOrdersPackagesCreate(sellerOrderId, packageInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsSellerOrdersPackagesCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **sellerOrderId** | **String**|  |
 **packageInput** | [**PackageInput**](PackageInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsSellerPackagesShipmentsCreate**
> v1OperationsSellerPackagesShipmentsCreate(packageId, shipmentInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String packageId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final ShipmentInput shipmentInput = ; // ShipmentInput |

try {
    api.v1OperationsSellerPackagesShipmentsCreate(packageId, shipmentInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsSellerPackagesShipmentsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **packageId** | **String**|  |
 **shipmentInput** | [**ShipmentInput**](ShipmentInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsSourcingCreate**
> v1OperationsSourcingCreate(sourcingInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final SourcingInput sourcingInput = ; // SourcingInput |

try {
    api.v1OperationsSourcingCreate(sourcingInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsSourcingCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **sourcingInput** | [**SourcingInput**](SourcingInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsSourcingRetrieve**
> v1OperationsSourcingRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1OperationsSourcingRetrieve();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsSourcingRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsSupportKnowledgeRetrieve**
> v1OperationsSupportKnowledgeRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1OperationsSupportKnowledgeRetrieve();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsSupportKnowledgeRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1OperationsWalletRetrieve**
> v1OperationsWalletRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1OperationsWalletRetrieve();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1OperationsWalletRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1PrivacyDeleteCreate**
> v1PrivacyDeleteCreate()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1PrivacyDeleteCreate();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1PrivacyDeleteCreate: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1PrivacyExportCreate**
> v1PrivacyExportCreate()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1PrivacyExportCreate();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1PrivacyExportCreate: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1PrivacyRequestsRetrieve**
> v1PrivacyRequestsRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1PrivacyRequestsRetrieve();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1PrivacyRequestsRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1RecommendationsEventsCreate**
> v1RecommendationsEventsCreate(behaviorEventInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final BehaviorEventInput behaviorEventInput = ; // BehaviorEventInput |

try {
    api.v1RecommendationsEventsCreate(behaviorEventInput);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1RecommendationsEventsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **behaviorEventInput** | [**BehaviorEventInput**](BehaviorEventInput.md)|  |

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1RecommendationsFeedRetrieve**
> v1RecommendationsFeedRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1RecommendationsFeedRetrieve();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1RecommendationsFeedRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerAppealsCreate**
> BuiltMap<String, JsonObject?> v1SellerAppealsCreate(sellerAppealInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final SellerAppealInput sellerAppealInput = ; // SellerAppealInput |

try {
    final response = api.v1SellerAppealsCreate(sellerAppealInput);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerAppealsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **sellerAppealInput** | [**SellerAppealInput**](SellerAppealInput.md)|  |

### Return type

[**BuiltMap&lt;String, JsonObject?&gt;**](JsonObject.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerAppealsRetrieve**
> BuiltMap<String, JsonObject?> v1SellerAppealsRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1SellerAppealsRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerAppealsRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltMap&lt;String, JsonObject?&gt;**](JsonObject.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerApplicationsAppealCreate**
> BuiltMap<String, JsonObject?> v1SellerApplicationsAppealCreate(applicationId, appealInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String applicationId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final AppealInput appealInput = ; // AppealInput |

try {
    final response = api.v1SellerApplicationsAppealCreate(applicationId, appealInput);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerApplicationsAppealCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **applicationId** | **String**|  |
 **appealInput** | [**AppealInput**](AppealInput.md)|  |

### Return type

[**BuiltMap&lt;String, JsonObject?&gt;**](JsonObject.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerApplicationsCreate**
> SellerApplication v1SellerApplicationsCreate(applicationCreate)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final ApplicationCreate applicationCreate = ; // ApplicationCreate |

try {
    final response = api.v1SellerApplicationsCreate(applicationCreate);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerApplicationsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **applicationCreate** | [**ApplicationCreate**](ApplicationCreate.md)|  |

### Return type

[**SellerApplication**](SellerApplication.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerApplicationsDocumentsCreate**
> SellerDocument v1SellerApplicationsDocumentsCreate(applicationId, applicationDocumentInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String applicationId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final ApplicationDocumentInput applicationDocumentInput = ; // ApplicationDocumentInput |

try {
    final response = api.v1SellerApplicationsDocumentsCreate(applicationId, applicationDocumentInput);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerApplicationsDocumentsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **applicationId** | **String**|  |
 **applicationDocumentInput** | [**ApplicationDocumentInput**](ApplicationDocumentInput.md)|  |

### Return type

[**SellerDocument**](SellerDocument.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerApplicationsList**
> BuiltList<SellerApplication> v1SellerApplicationsList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1SellerApplicationsList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerApplicationsList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;SellerApplication&gt;**](SellerApplication.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerApplicationsRetrieve**
> SellerApplication v1SellerApplicationsRetrieve(applicationId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String applicationId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    final response = api.v1SellerApplicationsRetrieve(applicationId);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerApplicationsRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **applicationId** | **String**|  |

### Return type

[**SellerApplication**](SellerApplication.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerApplicationsSubmitCreate**
> SellerApplication v1SellerApplicationsSubmitCreate(applicationId, applicationSubmit)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String applicationId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final ApplicationSubmit applicationSubmit = ; // ApplicationSubmit |

try {
    final response = api.v1SellerApplicationsSubmitCreate(applicationId, applicationSubmit);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerApplicationsSubmitCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **applicationId** | **String**|  |
 **applicationSubmit** | [**ApplicationSubmit**](ApplicationSubmit.md)|  |

### Return type

[**SellerApplication**](SellerApplication.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerCatalogChangeRequestsCreate**
> CatalogOfferGap v1SellerCatalogChangeRequestsCreate(catalogChangeRequest)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final CatalogChangeRequest catalogChangeRequest = ; // CatalogChangeRequest |

try {
    final response = api.v1SellerCatalogChangeRequestsCreate(catalogChangeRequest);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerCatalogChangeRequestsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **catalogChangeRequest** | [**CatalogChangeRequest**](CatalogChangeRequest.md)|  |

### Return type

[**CatalogOfferGap**](CatalogOfferGap.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerCatalogChangeRequestsList**
> BuiltList<CatalogOfferGap> v1SellerCatalogChangeRequestsList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1SellerCatalogChangeRequestsList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerCatalogChangeRequestsList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;CatalogOfferGap&gt;**](CatalogOfferGap.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerCatalogSearchRetrieve**
> BuiltMap<String, JsonObject?> v1SellerCatalogSearchRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1SellerCatalogSearchRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerCatalogSearchRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltMap&lt;String, JsonObject?&gt;**](JsonObject.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerDashboardRetrieve**
> BuiltMap<String, JsonObject?> v1SellerDashboardRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1SellerDashboardRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerDashboardRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltMap&lt;String, JsonObject?&gt;**](JsonObject.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerFeedsCreate**
> SellerFeed v1SellerFeedsCreate(sellerFeed)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final SellerFeed sellerFeed = ; // SellerFeed |

try {
    final response = api.v1SellerFeedsCreate(sellerFeed);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerFeedsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **sellerFeed** | [**SellerFeed**](SellerFeed.md)|  |

### Return type

[**SellerFeed**](SellerFeed.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerFeedsList**
> BuiltList<SellerFeed> v1SellerFeedsList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1SellerFeedsList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerFeedsList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;SellerFeed&gt;**](SellerFeed.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerFeedsRunsCreate**
> SellerFeedRun v1SellerFeedsRunsCreate(feedId, feedRunInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String feedId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final FeedRunInput feedRunInput = ; // FeedRunInput |

try {
    final response = api.v1SellerFeedsRunsCreate(feedId, feedRunInput);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerFeedsRunsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **feedId** | **String**|  |
 **feedRunInput** | [**FeedRunInput**](FeedRunInput.md)|  |

### Return type

[**SellerFeedRun**](SellerFeedRun.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerInventoryAdjustmentsCreate**
> InventoryJournal v1SellerInventoryAdjustmentsCreate(inventoryAdjustment)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final InventoryAdjustment inventoryAdjustment = ; // InventoryAdjustment |

try {
    final response = api.v1SellerInventoryAdjustmentsCreate(inventoryAdjustment);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerInventoryAdjustmentsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **inventoryAdjustment** | [**InventoryAdjustment**](InventoryAdjustment.md)|  |

### Return type

[**InventoryJournal**](InventoryJournal.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerInventoryCreate**
> StockItem v1SellerInventoryCreate(stockEnsure)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final StockEnsure stockEnsure = ; // StockEnsure |

try {
    final response = api.v1SellerInventoryCreate(stockEnsure);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerInventoryCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **stockEnsure** | [**StockEnsure**](StockEnsure.md)|  |

### Return type

[**StockItem**](StockItem.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerInventoryLedgerList**
> BuiltList<InventoryJournal> v1SellerInventoryLedgerList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1SellerInventoryLedgerList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerInventoryLedgerList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;InventoryJournal&gt;**](InventoryJournal.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerInventoryList**
> BuiltList<StockItem> v1SellerInventoryList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1SellerInventoryList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerInventoryList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;StockItem&gt;**](StockItem.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerMembersCreate**
> SellerMember v1SellerMembersCreate(memberInvite)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final MemberInvite memberInvite = ; // MemberInvite |

try {
    final response = api.v1SellerMembersCreate(memberInvite);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerMembersCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **memberInvite** | [**MemberInvite**](MemberInvite.md)|  |

### Return type

[**SellerMember**](SellerMember.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerMembersDestroy**
> v1SellerMembersDestroy()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    api.v1SellerMembersDestroy();
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerMembersDestroy: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerMembersList**
> BuiltList<SellerMember> v1SellerMembersList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1SellerMembersList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerMembersList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;SellerMember&gt;**](SellerMember.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerOffersCreate**
> Offer v1SellerOffersCreate(offerInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final OfferInput offerInput = ; // OfferInput |

try {
    final response = api.v1SellerOffersCreate(offerInput);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerOffersCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **offerInput** | [**OfferInput**](OfferInput.md)|  |

### Return type

[**Offer**](Offer.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerOffersList**
> BuiltList<Offer> v1SellerOffersList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1SellerOffersList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerOffersList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;Offer&gt;**](Offer.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerOffersPricesCreate**
> OfferPrice v1SellerOffersPricesCreate(offerId, offerPriceInput)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String offerId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |
final OfferPriceInput offerPriceInput = ; // OfferPriceInput |

try {
    final response = api.v1SellerOffersPricesCreate(offerId, offerPriceInput);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerOffersPricesCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **offerId** | **String**|  |
 **offerPriceInput** | [**OfferPriceInput**](OfferPriceInput.md)|  |

### Return type

[**OfferPrice**](OfferPrice.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerOffersPricesList**
> BuiltList<OfferPrice> v1SellerOffersPricesList(offerId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String offerId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    final response = api.v1SellerOffersPricesList(offerId);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerOffersPricesList: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **offerId** | **String**|  |

### Return type

[**BuiltList&lt;OfferPrice&gt;**](OfferPrice.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerWarehousesCreate**
> Warehouse v1SellerWarehousesCreate(warehouse)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final Warehouse warehouse = ; // Warehouse |

try {
    final response = api.v1SellerWarehousesCreate(warehouse);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerWarehousesCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **warehouse** | [**Warehouse**](Warehouse.md)|  |

### Return type

[**Warehouse**](Warehouse.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerWarehousesList**
> BuiltList<Warehouse> v1SellerWarehousesList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1SellerWarehousesList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerWarehousesList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;Warehouse&gt;**](Warehouse.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1SellerWorkspacesRetrieve**
> BuiltMap<String, JsonObject?> v1SellerWorkspacesRetrieve()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1SellerWorkspacesRetrieve();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1SellerWorkspacesRetrieve: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltMap&lt;String, JsonObject?&gt;**](JsonObject.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1UploadsCreate**
> Upload v1UploadsCreate(purpose, file)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final UploadCreatePurposeEnum purpose = ; // UploadCreatePurposeEnum |
final String file = file_example; // String |

try {
    final response = api.v1UploadsCreate(purpose, file);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1UploadsCreate: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **purpose** | [**UploadCreatePurposeEnum**](UploadCreatePurposeEnum.md)|  |
 **file** | **String**|  |

### Return type

[**Upload**](Upload.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: multipart/form-data, application/x-www-form-urlencoded
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1UploadsList**
> BuiltList<Upload> v1UploadsList()



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();

try {
    final response = api.v1UploadsList();
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1UploadsList: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**BuiltList&lt;Upload&gt;**](Upload.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1UploadsRetrieve**
> Upload v1UploadsRetrieve(uploadId)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String uploadId = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    final response = api.v1UploadsRetrieve(uploadId);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1UploadsRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **uploadId** | **String**|  |

### Return type

[**Upload**](Upload.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1WishlistsSharedRetrieve**
> Wishlist v1WishlistsSharedRetrieve(token)



### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getV1Api();
final String token = 38400000-8cf0-11bd-b23e-10b96e4ef00d; // String |

try {
    final response = api.v1WishlistsSharedRetrieve(token);
    print(response);
} on DioException catch (e) {
    print('Exception when calling V1Api->v1WishlistsSharedRetrieve: $e\n');
}
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **token** | **String**|  |

### Return type

[**Wishlist**](Wishlist.md)

### Authorization

[opaqueBearer](../README.md#opaqueBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)
