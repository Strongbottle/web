from datasource.database import Base, engine
from datasource.model.user_data import UserData
from datasource.model.game_data import GameData
from datasource.model.leaderboard_data import LeaderboardData

def init_database():
    Base.metadata.create_all(engine)