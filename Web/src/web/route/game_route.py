from domain.model.game import Game

class GameRoute:

    def __init__(self, service, repository, mapper, mapper_leaderboard):
        self.service = service
        self.repository = repository
        self.mapper = mapper
        self.leaderboard_mapper = mapper_leaderboard

    def update_game(self, game_id, web_game, user_id):
        game = self.repository.get(game_id)

        if game is None:
            return None
        
        if game.status != f"turn: {user_id}":
            return None

        new_game = self.mapper.web_to_domain(web_game)
        if not self.service.validate_field(game, new_game.field, user_id):
            return None

        game.field = new_game.field

        result = self.service.check_game_over(game)
        if result and (result.startswith("win_") or result == "draw"):
            self.repository.save(game)

            self.service.update_leaderboard(game.player_x)
            self.service.update_leaderboard(game.player_o)

            return self.mapper.domain_to_web(game), result
        
        if game.player_o == "computer":
            game = self.service.make_computer_move(game)
            result = self.service.check_game_over(game)

        self.repository.save(game)
        return self.mapper.domain_to_web(game), result
    
    def create_game(self, user_id, mode):
        game = Game()
        if mode == "user":
            game.player_x = user_id
            game.player_o = None
            game.status = "waiting"

        elif mode == "computer":
            game.player_x = user_id
            game.player_o = "computer"
            game.status = f"turn: {user_id}"

        else:
            return None
        
        self.repository.save(game)

        return self.mapper.domain_to_web(game)
    
    def get_available_games(self):
        games = self.repository.get_available_games()

        return [
            self.mapper.domain_to_web(game)
            for game in games
        ]
    
    def join_game(self, game_id, user_id):
        game = self.repository.get(game_id)

        if game is None:
            return None
        
        if game.status != "waiting":
            return None
        
        if game.player_x == user_id:
            return None
        
        game.player_o = user_id
        game.status = f"turn: {game.player_x}"

        self.repository.save(game)

        return self.mapper.domain_to_web(game)
    
    def get_game(self, game_id):
        game = self.repository.get(game_id)

        if game is None:
            return None
        
        return self.mapper.domain_to_web(game)
    
    def get_completed_games(self, user_id):
        data = self.service.all_completed_games(user_id)
        if data is None:
            return None
        return data
    
    def get_leaderboard(self, limit):
        leaderboard = self.repository.get_leaderboard(limit)

        return [
            self.leaderboard_mapper.domain_to_web(status)
            for status in leaderboard
        ]
