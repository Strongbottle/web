from abc import ABC, abstractmethod
from domain.model.game_field import GameField
from domain.model.game import Game

class GameServiceInterface(ABC):

    @abstractmethod
    def make_computer_move(self, game: Game) -> Game:
        pass

    @abstractmethod
    def validate_field(self, game: Game, new_field: GameField) -> bool:
        pass

    @abstractmethod
    def check_game_over(self, game: Game) -> str:
        pass
