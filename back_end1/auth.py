import jwt
from datetime import datetime , timezone , timedelta
from fastapi import HTTPException , Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

SECRET_KEY="king_mahmoud"
ALGORITHM = "HS256"

http_bearer=HTTPBearer()

def create_access_token(user_id):
    payload={ "user_id":user_id, "exp":datetime.now(timezone.utc)+timedelta(hours=2)}
    token=jwt.encode(payload,SECRET_KEY,algorithm=ALGORITHM)
    return token

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(http_bearer)):
    token=credentials.credentials
    try :
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401)
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401)
