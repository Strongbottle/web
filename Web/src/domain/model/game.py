from domain.model.game_field import GameField
import uuid

class Game:
    def __init__(self, game_id=None):
        self.uuid = game_id or str(uuid.uuid4())
        self.field = GameField()
        self.status = "waiting"
        self.player_x = None
        self.player_o = None
        self.creation_date = None
        self.date_time = None