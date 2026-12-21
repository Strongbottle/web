import copy

from datasource.model.user_data import UserData
from domain.model.user import User

class UserMapper:

    def domain_to_datasource(self, user):
        data = UserData()
        data.uuid = user.uuid
        data.login = user.login
        data.password = user.password
        return data
    
    def datasource_to_domain(self, data):
        user = User()
        user.uuid = data.uuid
        user.login = data.login
        user.password = data.password
        return user
