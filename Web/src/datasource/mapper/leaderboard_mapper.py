from datasource.model.leaderboard_data import LeaderboardData
from domain.model.leaderboard import Leaderboard

class LeaderboardMapper:
    def domain_to_datasource(self, domain_leaderboard):
        data = LeaderboardData()
        data.user_uuid = domain_leaderboard.user_uuid
        data.win_ratio = domain_leaderboard.win_ratio

        return data

    
    def datasource_to_domain(self, data_leaderboard):
        domain = Leaderboard()
        domain.user_uuid = data_leaderboard.user_uuid
        domain.win_ratio = data_leaderboard.win_ratio

        return domain