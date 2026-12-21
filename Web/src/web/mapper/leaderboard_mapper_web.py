from datasource.model.leaderboard_data import LeaderboardData
from web.model.leaderboard_web import LeaderboardWeb

class LeaderboardMapper:
    def domain_to_web(self, domain_leaderboard):
        web = LeaderboardWeb()
        web.user_uuid = domain_leaderboard.user_uuid
        web.win_ratio = domain_leaderboard.win_ratio
        web.login = domain_leaderboard.login
        return web
