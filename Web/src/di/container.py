from datasource.database import Session
from datasource.init_db import init_database

from datasource.repository.game_repository import GameRepository
from domain.service.game_service import GameService
from web.mapper.game_mapper_web import GameMapperWeb
from web.route.game_route import GameRoute
from datasource.repository.user_repository import UserRepository
from domain.service.user_service import UserService
from web.mapper.sign_up_mapper import SignUpMapperWeb
from web.route.user_route import UserRoute
from domain.service.authenticator_service import UserAuthenticator
from domain.service.jwt_provider import JwtProvider
from web.mapper.jwt_mapper import JwtMapperWeb
from web.mapper.leaderboard_mapper_web import LeaderboardMapper

init_database()

class Container:

    def __init__(self):

        self.repository = GameRepository(
            Session
        )

        self.user_repository = UserRepository(
            Session
        )

        self.service = GameService(
            self.repository,
            self.user_repository
        )

        self.jwt_provider = JwtProvider()

        self.user_service = UserService(
            self.user_repository,
            self.jwt_provider
        )

        self.authenticate = UserAuthenticator(
            self.jwt_provider
        )

        self.game_mapper = GameMapperWeb()
        self.sign_up_mapper = SignUpMapperWeb()
        self.leaderboard_mapper = LeaderboardMapper()

        self.game_route = GameRoute(
            self.service,
            self.repository,
            self.game_mapper,
            self.leaderboard_mapper
        )

        self.jwt_mapper = JwtMapperWeb()

        self.user_route = UserRoute(
            self.user_service,
            self.sign_up_mapper,
            self.authenticate,
            self.jwt_mapper

        )