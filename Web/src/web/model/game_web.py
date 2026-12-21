from web.model.game_field_web import GameFieldWeb

class GameWeb:
    def __init__(self):
        self.uuid = None
        self.field = GameFieldWeb()
        self.status = "waiting"
        self.player_x = None
        self.player_o = None