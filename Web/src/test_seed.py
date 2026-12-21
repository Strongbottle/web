import uuid
import random
from di.container import Container
from datasource.database import Session
from datasource.model.user_data import UserData
from datasource.model.game_data import GameData

def generate_bulk_data():
    container = Container()
    game_service = container.service
    session = Session()

    logins = ["Vadim", "Grigory", "Ivan", "Elena", "Dmitry", "Olga", "Alex", "Maria", "Pavel", "Anna"]
    user_uuids = []

    for login in logins:
        user_uuid = str(uuid.uuid4())
        user_uuids.append(user_uuid)
        
        user_db = UserData(
            uuid=user_uuid,
            login=login,
            password=f"password_{login.lower()}"
        )
        session.add(user_db)
    
    session.commit()
    print(f"создано {len(user_uuids)} пользователей.")

    possible_statuses = ["win_x", "win_o", "draw"]

    for i in range(20):
        player_x = random.choice(user_uuids)
        player_o = random.choice(user_uuids)
        
        if random.random() < 0.15:
            player_o = "computer"
            
        while player_x == player_o:
            player_o = random.choice(user_uuids)

        outcome = random.choice(possible_statuses)
        if outcome == "win_x":
            status = f"win_{player_x}"
        elif outcome == "win_o":
            status = f"win_{player_o}" if player_o != "computer" else "win_computer"
        else:
            status = "draw"

        game_db = GameData(
            uuid=str(uuid.uuid4()),
            field=[[1, -1, 1], [-1, 1, -1], [0, 0, 0]], 
            status=status,
            player_x=player_x,
            player_o=player_o
        )
        session.add(game_db)

    session.commit()

    for user_uuid in user_uuids:
        game_service.update_leaderboard(user_uuid)
        
    session.close()
    print("Генерация завершена")

if __name__ == "__main__":
    generate_bulk_data()
