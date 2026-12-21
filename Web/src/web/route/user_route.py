from domain.service.user_service import UserService

class UserRoute:
    def __init__(self, service: UserService, mapper, authenticate, jwt_mapper):
        self.service = service
        self.mapper = mapper
        self.authenticate = authenticate
        self.jwt_mapper = jwt_mapper

    def signup(self, web_request):
        request = self.mapper.web_to_domain(web_request)

        result = self.service.registration(request)
        if result is None:
            return None

        return result
    
    def login(self, web_request):
        request = self.jwt_mapper.web_to_domain_request(web_request)
        result = self.service.authorization(request)

        if result is None:
            return None
        return self.jwt_mapper.domain_to_web_response(result)

    def get_user_info(self, user_id):
        return self.service.get_user_by_uuid(user_id)
    
    def refresh_access(self, web_request):
        request = self.jwt_mapper.web_to_domain_refresh(web_request)
        result = self.service.refresh_access_token(request.refreshToken)

        if result is None:
            return None
        return self.jwt_mapper.domain_to_web_response(result)
    
    def refresh_refresh(self, web_request):
        request = self.jwt_mapper.web_to_domain_refresh(web_request)
        result = self.service.refresh_refresh_token(request.refreshToken)

        if result is None:
            return None
        return self.jwt_mapper.domain_to_web_response(result)

    

    
    
