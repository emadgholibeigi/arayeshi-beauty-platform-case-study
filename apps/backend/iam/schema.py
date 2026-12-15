from drf_spectacular.extensions import OpenApiAuthenticationExtension


class OpaqueTokenAuthenticationScheme(OpenApiAuthenticationExtension):  # type: ignore[no-untyped-call]
    target_class = "iam.authentication.OpaqueTokenAuthentication"
    name = "opaqueBearer"

    def get_security_definition(self, auto_schema: object) -> dict[str, str]:
        return {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "opaque",
            "description": (
                "Short-lived opaque access token. Web clients may use the HttpOnly cookie."
            ),
        }
