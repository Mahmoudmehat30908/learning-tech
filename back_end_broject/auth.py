import jwt
from datetime import datetime , timezone , timedelta
from fastapi import HTTPException , Depends
from fastapi.security import HTTPBearer , HTTPAuthorizationCredentials
security=HTTPBearer()
SECERT_KEY="MNLKPO09"
ALGORITHM="HS256"
def create_token(type:str,id:int):
    payload={"Id_User":id,"Type":type,"exp":datetime.now(timezone.utc)+timedelta(hours=2)}
    token=jwt.encode(payload,SECERT_KEY,algorithm=ALGORITHM)
    return token
def check_account(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token=credentials.credentials
    try:
        payload=jwt.decode(token,SECERT_KEY,algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
           raise HTTPException(status_code=401)
    except jwt.InvalidTokenError:
           raise HTTPException(status_code=401)
