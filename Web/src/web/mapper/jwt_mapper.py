from domain.model.jwt_request import JwtRequest
from domain.model.refresh_jwt_request import RefreshJwtRequest
from web.model.jwt_response_web import JwtResponseWeb

class JwtMapperWeb:
    
    def web_to_domain_request(self, web):
        request = JwtRequest()
        request.login = web.login
        request.password = web.password
        return request
    
    def web_to_domain_refresh(self, web):
        request = RefreshJwtRequest()
        request.refreshToken = web.refreshToken
        return request
    
    def domain_to_web_response(self, domain):
        web = JwtResponseWeb()
        web.type = domain.type
        web.accessToken = domain.accessToken
        web.refreshToken = domain.refreshToken
        return web