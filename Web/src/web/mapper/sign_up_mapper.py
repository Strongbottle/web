from domain.model.sign_up_request import SignUpRequest

class SignUpMapperWeb:

    def web_to_domain(self, web):
        request = SignUpRequest()
        request.login = web.login
        request.password = web.password
        return request