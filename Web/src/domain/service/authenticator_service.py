from domain.service.user_service import UserService
from domain.service.jwt_provider import JwtProvider

class UserAuthenticator:
    def __init__(self, jwt_provider: JwtProvider):
        self.jwt_provider = jwt_provider

    def authenticate(self, auth_data):
        if auth_data is None:
            return None

        if not auth_data.startswith("Bearer "):
            return None

        token = auth_data[7:]

        return self.jwt_provider.validate_access_token(token)