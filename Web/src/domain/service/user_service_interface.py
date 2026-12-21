from abc import ABC, abstractmethod
from domain.model.user import User
from domain.model.sign_up_request import SignUpRequest
from domain.model.jwt_request import JwtRequest
from domain.model.jwt_response import JwtResponse

class UserServiceInterface(ABC):

    @abstractmethod
    def registration(self, userreq: SignUpRequest) -> bool:
        pass

    @abstractmethod
    def authorization(self, jwt_request: JwtRequest) -> JwtResponse:
        pass
