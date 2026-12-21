from datasource.mapper.game_mapper import GameMapper
from datasource.model.game_data import GameData
from datasource.model.leaderboard_data import LeaderboardData
from datasource.mapper.leaderboard_mapper import LeaderboardMapper
from datasource.model.user_data import UserData
from sqlalchemy import or_

class GameRepository:

    def __init__(self, session):
        self.session = session
        self.mapper = GameMapper()
        self.leaderboard_mapper = LeaderboardMapper()

    def save(self, game):
        data = self.mapper.domain_to_datasource(game)

        self.session.merge(data)
        self.session.commit()

    def get(self, game_id):
        data = self.session.query(GameData).filter_by(uuid=str(game_id)).first()

        if data is None:
            return None
        
        return self.mapper.datasource_to_domain(data)
    
    def get_available_games(self):
        data = self.session.query(GameData).filter_by(
            status = "waiting",
            player_o = None
        ).all()

        return [
            self.mapper.datasource_to_domain(game)
            for game in data
        ]
    
    def completed_games(self, user_id):
        data = self.session.query(GameData).filter(
            or_(
                GameData.player_x == user_id,
                GameData.player_o == user_id
            ),
            or_(
                GameData.status == "draw",
                GameData.status.like("win_%")
            )
        ).all()

        return [
            self.mapper.datasource_to_domain(game)
            for game in data
        ]
    
    def get_leaderboard(self, limit):
        data = (
        self.session.query(LeaderboardData, UserData)
        .join(UserData, LeaderboardData.user_uuid == UserData.uuid)
        .order_by(LeaderboardData.win_ratio.desc())
        .limit(limit)
        .all()
        )

        result = []
        for stats_data, user_data in data:
            domain_stats = self.leaderboard_mapper.datasource_to_domain(stats_data)
            domain_stats.login = user_data.login
            result.append(domain_stats)

        return result
    
    def save_user_leaderboard(self, domain_leaderboard):
        data = self.leaderboard_mapper.domain_to_datasource(domain_leaderboard)
        self.session.merge(data)
        self.session.commit()