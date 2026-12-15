import 'package:test/test.dart';
import 'package:arayeshi_api/arayeshi_api.dart';


/// tests for V1Api
void main() {
  final instance = ArayeshiApi().getV1Api();

  group(V1Api, () {
    //Future<AccountMergeRequest> v1AuthAccountMergeRequestCreate(AccountMergeRequest accountMergeRequest) async
    test('test v1AuthAccountMergeRequestCreate', () async {
      // TODO
    });

    //Future<AccountMergeVerify> v1AuthAccountMergeVerifyCreate(AccountMergeVerify accountMergeVerify) async
    test('test v1AuthAccountMergeVerifyCreate', () async {
      // TODO
    });

    //Future v1AuthLogoutCreate() async
    test('test v1AuthLogoutCreate', () async {
      // TODO
    });

    //Future<MfaEnroll> v1AuthMfaTotpEnrollCreate(MfaEnroll mfaEnroll) async
    test('test v1AuthMfaTotpEnrollCreate', () async {
      // TODO
    });

    //Future<MfaVerify> v1AuthMfaVerifyCreate(MfaVerify mfaVerify) async
    test('test v1AuthMfaVerifyCreate', () async {
      // TODO
    });

    //Future<OtpRequest> v1AuthOtpRequestCreate(OtpRequest otpRequest) async
    test('test v1AuthOtpRequestCreate', () async {
      // TODO
    });

    //Future<OtpVerify> v1AuthOtpVerifyCreate(OtpVerify otpVerify) async
    test('test v1AuthOtpVerifyCreate', () async {
      // TODO
    });

    //Future<Refresh> v1AuthRefreshCreate({ Refresh refresh }) async
    test('test v1AuthRefreshCreate', () async {
      // TODO
    });

    //Future v1ConsoleApiAccessCheckCreate() async
    test('test v1ConsoleApiAccessCheckCreate', () async {
      // TODO
    });

    //Future v1ConsoleApiAuditRetrieve() async
    test('test v1ConsoleApiAuditRetrieve', () async {
      // TODO
    });

    //Future<RoleAssignment> v1ConsoleApiRoleAssignmentsCreate(RoleAssignment roleAssignment) async
    test('test v1ConsoleApiRoleAssignmentsCreate', () async {
      // TODO
    });

    //Future v1ConsoleApiRoleAssignmentsDestroy(String assignmentId) async
    test('test v1ConsoleApiRoleAssignmentsDestroy', () async {
      // TODO
    });

    //Future<RoleAssignment> v1ConsoleApiRoleAssignmentsRetrieve() async
    test('test v1ConsoleApiRoleAssignmentsRetrieve', () async {
      // TODO
    });

    //Future v1ConsoleApiRolesRetrieve() async
    test('test v1ConsoleApiRolesRetrieve', () async {
      // TODO
    });

    //Future<LiveHealth> v1HealthLiveRetrieve() async
    test('test v1HealthLiveRetrieve', () async {
      // TODO
    });

    //Future<ReadyHealth> v1HealthReadyRetrieve() async
    test('test v1HealthReadyRetrieve', () async {
      // TODO
    });

    //Future<Address> v1MeAddressesCreate(Address address) async
    test('test v1MeAddressesCreate', () async {
      // TODO
    });

    //Future v1MeAddressesDestroy(String addressId) async
    test('test v1MeAddressesDestroy', () async {
      // TODO
    });

    //Future<Address> v1MeAddressesPartialUpdate(String addressId, { PatchedAddress patchedAddress }) async
    test('test v1MeAddressesPartialUpdate', () async {
      // TODO
    });

    //Future<Address> v1MeAddressesRetrieve() async
    test('test v1MeAddressesRetrieve', () async {
      // TODO
    });

    //Future v1MeBeautyProfileDestroy() async
    test('test v1MeBeautyProfileDestroy', () async {
      // TODO
    });

    //Future<BeautyProfile> v1MeBeautyProfileRetrieve() async
    test('test v1MeBeautyProfileRetrieve', () async {
      // TODO
    });

    //Future<BeautyProfile> v1MeBeautyProfileUpdate(BeautyProfile beautyProfile) async
    test('test v1MeBeautyProfileUpdate', () async {
      // TODO
    });

    //Future<ConsentDocument> v1MeConsentDocumentsRetrieve() async
    test('test v1MeConsentDocumentsRetrieve', () async {
      // TODO
    });

    //Future<ConsentAction> v1MeConsentsGrantCreate(ConsentAction consentAction) async
    test('test v1MeConsentsGrantCreate', () async {
      // TODO
    });

    //Future<ConsentAction> v1MeConsentsWithdrawCreate(ConsentAction consentAction) async
    test('test v1MeConsentsWithdrawCreate', () async {
      // TODO
    });

    //Future<IdentityLinkRequest> v1MeIdentitiesCreate(IdentityLinkRequest identityLinkRequest) async
    test('test v1MeIdentitiesCreate', () async {
      // TODO
    });

    //Future<IdentityLinkRequest> v1MeIdentitiesRetrieve() async
    test('test v1MeIdentitiesRetrieve', () async {
      // TODO
    });

    //Future<IdentityLinkVerify> v1MeIdentitiesVerifyCreate(IdentityLinkVerify identityLinkVerify) async
    test('test v1MeIdentitiesVerifyCreate', () async {
      // TODO
    });

    //Future<Profile> v1MePartialUpdate({ PatchedProfile patchedProfile }) async
    test('test v1MePartialUpdate', () async {
      // TODO
    });

    //Future<NotificationPreference> v1MePreferencesNotificationsRetrieve() async
    test('test v1MePreferencesNotificationsRetrieve', () async {
      // TODO
    });

    //Future<NotificationPreference> v1MePreferencesNotificationsUpdate(NotificationPreference notificationPreference) async
    test('test v1MePreferencesNotificationsUpdate', () async {
      // TODO
    });

    //Future<Profile> v1MeRetrieve() async
    test('test v1MeRetrieve', () async {
      // TODO
    });

    //Future v1MeSessionsList() async
    test('test v1MeSessionsList', () async {
      // TODO
    });

    //Future v1MeSessionsRevoke(String sessionId) async
    test('test v1MeSessionsRevoke', () async {
      // TODO
    });

    //Future v1MeSessionsRevokeAll() async
    test('test v1MeSessionsRevokeAll', () async {
      // TODO
    });

    //Future v1PrivacyDeleteCreate() async
    test('test v1PrivacyDeleteCreate', () async {
      // TODO
    });

    //Future v1PrivacyExportCreate() async
    test('test v1PrivacyExportCreate', () async {
      // TODO
    });

    //Future v1PrivacyRequestsRetrieve() async
    test('test v1PrivacyRequestsRetrieve', () async {
      // TODO
    });

    //Future<Upload> v1UploadsCreate(UploadCreatePurposeEnum purpose, String file) async
    test('test v1UploadsCreate', () async {
      // TODO
    });

    //Future<BuiltList<Upload>> v1UploadsList() async
    test('test v1UploadsList', () async {
      // TODO
    });

    //Future<Upload> v1UploadsRetrieve(String uploadId) async
    test('test v1UploadsRetrieve', () async {
      // TODO
    });

  });
}
