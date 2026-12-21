import copy
from domain.service.game_service_interface import GameServiceInterface
from domain.model.leaderboard import Leaderboard

class GameService(GameServiceInterface):

    def __init__(self, repository, user_repository):
        self.repository = repository
        self.user_repository = user_repository

    def make_computer_move(self, game):
        field = copy.deepcopy(game.field.field)
        best_move = None
        best_score = -9999

        for i in range(3):
            for j in range(3):
                if field[i][j] == 0:
                    field[i][j] = -1
                    score = self._minimax(field, False)
                    field[i][j] = 0

                    if score > best_score:
                        best_score = score
                        best_move = (i, j)
        if best_move:
            game.field.field[best_move[0]][best_move[1]] = -1

        self.repository.save(game)
        return game
    
    def validate_field(self, game, new_field, user_id):
        old = game.field.field
        new = new_field.field
        changes = 0

        if user_id == game.player_x:
            player_mark = 1
        elif user_id == game.player_o:
            player_mark = -1
        else:
            return False

        for i in range(3):
            for j in range(3):
                if old[i][j] != 0:
                    if old[i][j] != new[i][j]:
                        return False

                elif new[i][j] != 0:
                    if new[i][j] != player_mark:
                        return False

                    changes += 1

        return changes == 1
    
    def _get_next_player(self, game):
        x_count = 0
        o_count = 0

        for i in game.field.field:
            for j in i:
                if j == 1:
                    x_count += 1
                elif j == -1:
                    o_count += 1
                
        if x_count <= o_count:
            return game.player_x
        
        return game.player_o
                

    
    def check_game_over(self, game):
        winner = self._check_winner(game.field.field)

        if winner == "X":
            game.status = f"win_{game.player_x}"
        elif winner == "O":
            game.status = f"win_{game.player_o}"
        elif winner == "draw":
            game.status = "draw"
        else:
            next_player = self._get_next_player(game)
            game.status = f"turn: {next_player}"

        return game.status


    
    def all_completed_games(self, user_id):
        if self.user_repository.get_by_uuid(user_id) is None:
            return None
        return self.repository.completed_games(user_id)
    
    def switch_turn(self, game):
        if game.status == f"turn: {game.player_x}":
            game.status = f"turn: {game.player_o}"
        else:
            game.status = f"turn: {game.player_x}"
        return game
    
    def _check_winner(self, field):
        flat = [field[i][j] for i in range(3) for j in range(3)]

        win_lines = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]

        for line in win_lines:
            a,b,c = line
            if flat[a] == flat[b] == flat[c] != 0:
                if flat[a] == 1:
                    return "X"
                else:
                    return "O"
                
        if 0 not in flat:
            return "draw"
        
        return None
    
    def _minimax(self, field, is_computer_turn):
        result = self._check_winner(field)
        if result == "X":
            return -10
        elif result == "O":
            return 10
        elif result == "draw":
            return 0
        
        if is_computer_turn:
            best = -9999
            for i in range(3):
                for j in range(3):
                    if field[i][j] == 0:
                        field[i][j] = -1
                        score = self._minimax(field, False)
                        field[i][j] = 0
                        best = max(best, score)
            return best
        
        else:
            best = 9999
            for i in range(3):
                for j in range(3):
                    if field[i][j] == 0:
                        field[i][j] = 1
                        score = self._minimax(field, True)
                        field[i][j] = 0
                        best = min(best, score)
            return best
        
    def update_leaderboard(self, user_id):
        if not user_id or user_id == "computer":
            return
        
        completed_games = self.repository.completed_games(user_id)

        if not completed_games:
            return
        
        wins = 0
        losses = 0

        for game in completed_games:
            if game.status == f"win_{user_id}":
                wins += 1
            else:
                losses += 1
        
        if losses > 0:
            ratio = float(wins) / float(losses)
        else:
            ratio = float(wins)

        new_leaderboard = Leaderboard()
        new_leaderboard.user_uuid = user_id
        new_leaderboard.win_ratio = ratio

        self.repository.save_user_leaderboard(new_leaderboard)



    
    
