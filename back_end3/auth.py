import jwt
from datetime import  datetime , timezone , timedelta
from fastapi import HTTPException , Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
SECRET_KEY="king_mahmoud"
ALGORITHM = "HS256"
security=HTTPBearer()
def create_token( user_id ,user_type):
    payload={ "user_id":user_id,"user_type":user_type , "exp":datetime.now(timezone.utc)+timedelta(hours=2)}
    token=jwt.encode(payload,SECRET_KEY,algorithm=ALGORITHM)
    return token
def current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token=credentials.credentials
    try :
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401)
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401)