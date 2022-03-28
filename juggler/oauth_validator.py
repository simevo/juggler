from oauth2_provider.oauth2_validators import OAuth2Validator


class CustomOAuth2Validator(OAuth2Validator):
    def get_additional_claims(self, request):
        claims = {}
        claims["email"] = request.user.email
        claims["username"] = request.user.username

        return claims
