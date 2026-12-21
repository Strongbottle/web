import copy

from datasource.model.game_data import GameData
from domain.model.game import Game

class GameMapper:

    def domain_to_datasource(self, game):
        data = GameData()
        data.uuid = game.uuid
        data.field = copy.deepcopy(game.field.field)
        data.status = game.status
        data.player_x = game.player_x
        data.player_o = game.player_o
        data.date_time = game.date_time
        return data
    
    def datasource_to_domain(self, data):
        game = Game()
        game.uuid = data.uuid
        game.field.field = copy.deepcopy(data.field)
        game.status = data.status
        game.player_x = data.player_x
        game.player_o = data.player_o
        game.date_time = data.date_time
        return game

