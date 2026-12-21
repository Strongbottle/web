from datasource.model.user_data import UserData
from datasource.mapper.user_mapper import UserMapper

class UserRepository:
    def __init__(self, session):
        self.session = session
        self.mapper = UserMapper()

    def save(self, user):
        data = self.mapper.domain_to_datasource(user)
        self.session.add(data)
        self.session.commit()
    
    def get_login(self, login):
        data = self.session.query(UserData).filter_by(login=login).first()

        if data is None:
            return None
        return self.mapper.datasource_to_domain(data)
    
    def get_by_uuid(self, user_id):
        data = self.session.query(UserData).filter_by(uuid=str(user_id)).first()
    
        if data is None:
          return None
    
        return self.mapper.datasource_to_domain(data)
    


    

