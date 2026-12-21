import copy

from domain.model.game import Game
from web.model.game_web import GameWeb

class GameMapperWeb:

    def domain_to_web(self, game):
        web = GameWeb()
        web.uuid = game.uuid
        web.field.field = copy.deepcopy(game.field.field)
        web.status = game.status
        web.player_x = game.player_x
        web.player_o = game.player_o
        return web
    
    def web_to_domain(self, web):
        game = Game()
        game.uuid = web.uuid
        game.field.field = copy.deepcopy(web.field.field)
        game.status = web.status
        game.player_x = web.player_x
        game.player_o = web.player_o
        return game