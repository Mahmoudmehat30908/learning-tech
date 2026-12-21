import jwt
from datetime import datetime , timezone , timedelta
from fastapi import HTTPException , Depends
from fastapi.security import HTTPBearer , HTTPAuthorizationCredentials
security=HTTPBearer()
SECRET_KEY="mnlkpo09"
ALGORITHM="HS256"
def make_token(user_id:int,type:str):
    payload={"user_id":user_id,"type":type,"exp":datetime.now(timezone.utc)+timedelta(hours=2)}
    token=jwt.encode(payload,SECRET_KEY,algorithm=ALGORITHM)
    return token
def take_current_acc(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token=credentials.credentials
    try:
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        return payload 
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401)
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401)