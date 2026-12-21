from flask import Flask, request, jsonify, g
from flask_jwt_extended import JWTManager, get_jwt_identity
from datetime import timedelta
import secrets

from web.model.game_web import GameWeb
from web.model.sign_up_web import SignUpWeb
from web.model.jwt_request_web import JwtRequestWeb
from web.model.refresh_jwt_request_web import RefreshJwtRequestWeb
from di.container import Container

app = Flask(__name__)

app.config["JWT_SECRET_KEY"] = "TAyqjbCOojYW"
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(hours=1)
app.config["JWT_REFRESH_TOKEN_EXPIRES"] = timedelta(days=30)
jwt = JWTManager(app)

container = Container()
game_route = container.game_route
user_route = container.user_route
authenticator = container.authenticate

@app.before_request
def check_authorization():
    if request.endpoint in ["signup", "login", "access", "refresh"]:
        return None
    
    auth_data = request.headers.get("Authorization")

    if auth_data is None:
        return jsonify({
            "error": "Unauthorized"
        }), 401
    if not auth_data.startswith("Bearer "):
        return jsonify({
            "error": "Unauthorized"
        }), 401
    
    user_id = authenticator.authenticate(auth_data)

    if user_id is None:
        return jsonify({
            "error": "Unauthorized"
        }), 401

    g.user_id = user_id
    
@app.route("/newgame", methods=["POST"])
def new_game():
    data = request.get_json()

    mode = data.get("mode", "user")

    result = game_route.create_game(g.user_id, mode)

    if result is None:
        return jsonify({
            "error": "Invalid mode"
        }), 400
    
    return jsonify({
        "uuid": str(result.uuid),
        "field": {
            "field": result.field.field
        },
        "status": result.status,
        "player_x": result.player_x,
        "player_o": result.player_o
    })

'''
curl -X POST \
  http://127.0.0.1:5000/newgame \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ..." \
  -d '{"mode": "computer"}'
'''



@app.route("/currentgames", methods=["GET"])
def current_games():
    games = game_route.get_available_games()

    return jsonify([
        {
            "uuid": str(game.uuid),
            "status": game.status,
            "player_x": game.player_x,
            "player_o": game.player_o
        }
        for game in games
    ])

'''
curl -X GET \
  http://127.0.0.1:5000/currentgames \
  -H "Authorization: ..."
'''

@app.route("/completedgames", methods=["GET"])
def completed_games():
    result = game_route.get_completed_games(g.user_id)

    if result is None:
        return jsonify({
            "error": "User not found"
        })
    
    return jsonify([
        {
        "uuid": str(game.uuid),
        "field": {"field": game.field.field},
        "status": game.status,
        "player_x": game.player_x,
        "player_o": game.player_o
        }
        for game in result

    ])
'''
curl -X GET http://127.0.0.1:5000/completedgames \
  -H "Authorization: Bearer ..."
'''

@app.route("/join", methods=["POST"])
def join():
    data = request.get_json()
    game_id = data.get("uuid")

    result = game_route.join_game(game_id, g.user_id)

    if result is None:
        return jsonify({
            "error": "Cannot join game"
        }), 400
    
    return jsonify({
        "uuid": str(result.uuid),
        "field": {"field": result.field.field},
        "status": result.status,
        "player_x": result.player_x,
        "player_o": result.player_o
    })

'''
curl -X POST \
  http://127.0.0.1:5000/join \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ..." \
  -d '{"uuid": "1826ef74-2f82-4d6f-b67c-fc435276c0d5"}'
'''


@app.route("/currentgame", methods=["POST"])
def current_game():
    data = request.get_json()
    game_id = data.get("uuid")

    result = game_route.get_game(game_id)

    if result is None:
        return jsonify({
            "error": "Game not found"
        }), 404
    
    return jsonify({
        "uuid": str(result.uuid),
        "field": {"field": result.field.field},
        "status": result.status,
        "player_x": result.player_x,
        "player_o": result.player_o,
    })

'''
curl -X POST \
  http://127.0.0.1:5000/currentgame \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ..." \
  -d '{"uuid": "8d8a0897-5ee4-47d8-9dcc-f3a199cfdf30"}'
'''

@app.route("/uuidinformation", methods=["POST"])
def uuid_information():
    data = request.get_json()
    user_id = data.get("uuid")
    
    result = user_route.get_user_info(user_id)
    
    if result is None:
        return jsonify({
            "error": "User not found"
        }), 404
    
    return jsonify({
        "uuid": str(result.uuid),
        "login": result.login
    })

'''
curl -X POST http://127.0.0.1:5000/uuidinformation \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ..." \
  -d '{"uuid": "baf02cb3-486f-4bc4-8a80-36c89896276e"}'
'''

@app.route("/me", methods=["POST"])
def me():
    result = user_route.get_user_info(g.user_id)

    if result is None:
        return jsonify({
            "error": "User not found"
        }), 404
    
    return jsonify({
        "uuid": str(result.uuid),
        "login": result.login
    })

'''
curl -X POST http://127.0.0.1:5000/me \
  -H "Authorization: Bearer ..."
'''

@app.route("/leaderboard", methods=["GET"])
def leaderboard():
    limit = request.args.get("limit", default=10, type=int)

    result = game_route.get_leaderboard(limit)

    return jsonify([
        {
            "user_uuid": status.user_uuid,
            "login": status.login,
            "win_ratio": status.win_ratio
        }
        for status in result
    ])

'''
curl -X GET "http://127.0.0.1:5000/leaderboard?limit=10" \
  -H "Authorization: Bearer "
'''

@app.route("/signup", methods=["POST"])
def signup():
    data = request.get_json()

    web_request = SignUpWeb()
    web_request.login = data["login"]
    web_request.password = data["password"]

    result = user_route.signup(web_request)

    if result is None:
        return jsonify({
            "error": "Such a user exists"
        })

    return jsonify({
        "success": result
    })
'''
curl -X POST http://127.0.0.1:5000/signup \
  -H "Content-Type: application/json" \
  -d '{"login": "Anton", "password": "qwerty"}'

  curl -X POST http://127.0.0.1:5000/signup \
  -H "Content-Type: application/json" \
  -d '{"login": "Sergey", "password": "asdfg"}'
'''

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    web_request = JwtRequestWeb()
    web_request.login = data["login"]
    web_request.password = data["password"]

    result = user_route.login(web_request)

    if result is None:
        return jsonify({
            "error": "Invalid login or password"
        }), 401
    
    return jsonify({
        "type": result.type,
        "accessToken": result.accessToken,
        "refreshToken": result.refreshToken
    })

'''
curl -X POST http://127.0.0.1:5000/login \
  -H "Content-Type: application/json" \
  -d '{"login": "Anton", "password": "qwerty"}'

  curl -X POST http://127.0.0.1:5000/login \
  -H "Content-Type: application/json" \
  -d '{"login": "Sergey", "password": "asdfg"}'
'''

@app.route("/access", methods=["POST"])
def access():
    data = request.get_json()

    web_request = RefreshJwtRequestWeb()
    web_request.refreshToken = data["refreshToken"]

    result = user_route.refresh_access(web_request)

    if result is None:
        return jsonify({
            "error": "Invalid refresh token"
        }), 401
    

    return jsonify({
        "type": result.type,
        "accessToken": result.accessToken,
        "refreshToken": result.refreshToken
    })

'''
curl -X POST http://127.0.0.1:5000/access \
  -H "Content-Type: application/json" \
  -d '{"refreshToken": "..."}'
'''

@app.route("/refresh", methods=["POST"])
def refresh():
    data = request.get_json()

    web_request = RefreshJwtRequestWeb()
    web_request.refreshToken = data["refreshToken"]

    result = user_route.refresh_refresh(web_request)

    if result is None:
        return jsonify({
            "error": "Invalid refresh token"
        }), 401
    

    return jsonify({
        "type": result.type,
        "accessToken": result.accessToken,
        "refreshToken": result.refreshToken
    })

'''
curl -X POST http://127.0.0.1:5000/refresh \
  -H "Content-Type: application/json" \
  -d '{"refreshToken": "eyJhbGciOi..."}'
'''
    

@app.route("/game/<uuid:game_id>", methods=["POST"])
def game_endpoint(game_id):
    data = request.get_json()

    web_game = GameWeb()
    web_game.uuid = game_id
    web_game.field.field = data["field"]["field"]

    route_result = game_route.update_game(game_id, web_game, g.user_id)

    if route_result is None:
        return jsonify({
            "error": "Invalid game"
        }), 400
    
    result, game_result = route_result


    
    return jsonify({
        "uuid": str(result.uuid),
        "field": {
            "field": result.field.field
        },
        "result": game_result
    })

if __name__ == "__main__":
    app.run(debug=True)

'''
curl -X POST \
  http://127.0.0.1:5000/game/8d8a0897-5ee4-47d8-9dcc-f3a199cfdf30 \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ..." \
  -d '{"field": {"field": [[1, 0, 0], [0, 0, 0], [0, 0, 0]]}}'
'''