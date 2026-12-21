import uuid
import base64
from domain.model.user import User

from domain.service.jwt_provider import JwtProvider
from domain.model.jwt_response import JwtResponse

class UserService:
    def __init__(self, repository, jwt_provider):
        self.repository = repository
        self.jwt_provider = jwt_provider

    def registration(self, userreq):
        user = User()
        if self.repository.get_login(userreq.login) is not None:
            return None
        user.login = userreq.login
        user.password = userreq.password
        user.uuid = str(uuid.uuid4())

        self.repository.save(user)

        return True
    
    def authorization(self, jwt_request):
        user = self.repository.get_login(jwt_request.login)

        if user is None or user.password != jwt_request.password:
            return None
        
        access = self.jwt_provider.generate_access_token(user)
        refresh = self.jwt_provider.generate_refresh_token(user)

        response = JwtResponse()
        response.type = "Bearer"
        response.accessToken = access
        response.refreshToken = refresh

        return response
    
    def refresh_access_token(self, refresh_token):
        user_id = self.jwt_provider.validate_refresh_token(refresh_token)

        if user_id is None:
            return None
        
        user = self.repository.get_by_uuid(user_id)

        if user is None:
            return None
        
        access = self.jwt_provider.generate_access_token(user)

        response = JwtResponse()
        response.type = "Bearer"
        response.accessToken = access
        response.refreshToken = refresh_token

        return response
    
    def refresh_refresh_token(self, refresh_token):
        user_id = self.jwt_provider.validate_refresh_token(refresh_token)

        if user_id is None:
            return None
        
        user = self.repository.get_by_uuid(user_id)

        if user is None:
            return None
        
        access = self.jwt_provider.generate_access_token(user)
        new_refresh = self.jwt_provider.generate_refresh_token(user)

        response = JwtResponse()
        response.type = "Bearer"
        response.accessToken = access
        response.refreshToken = new_refresh

        return response
    
    
    def get_user_by_uuid(self, user_id):
        return self.repository.get_by_uuid(user_id)


