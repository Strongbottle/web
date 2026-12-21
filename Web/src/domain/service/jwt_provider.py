from flask_jwt_extended import create_access_token, create_refresh_token, decode_token, get_jwt_identity
from flask_jwt_extended.exceptions import JWTExtendedException

class JwtProvider:
    
    def generate_access_token(self, user):
        return create_access_token(identity=user.uuid)
    
    def generate_refresh_token(self, user):
        return create_refresh_token(identity=user.uuid)
    
    def validate_access_token(self, token):
        try:
            decoded = decode_token(token)
            if decoded.get("type") != "access":
                return None
            return decoded["sub"]
        except JWTExtendedException:
            return None
    
    def validate_refresh_token(self, token):
        try:
            decoded = decode_token(token)
            if decoded.get("type") != "refresh":
                return None
            return decoded["sub"]
        except JWTExtendedException:
            return None
        
    def get_uuid_from_token(self):
        return get_jwt_identity()
        

    

