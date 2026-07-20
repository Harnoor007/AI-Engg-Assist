from uuid import UUID 
from fastapi import Depends, HTTPException 
from sqlalchemy.ext.asyncio import AsyncSession 
# 1. Import HTTPBearer instead of OAuth2PasswordBearer
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials 
from app.core.security import decode_token 
from app.dependencies.database import get_db 
from app.repositories.user_repository import UserRepository 

# 2. Change the scheme to HTTPBearer
# Swagger will now show a simple token input field and handle the "Bearer " prefix automatically
security_scheme = HTTPBearer() 

async def get_current_user( 
    # 3. Update the type hint to expect HTTPAuthorizationCredentials
    token_auth: HTTPAuthorizationCredentials = Depends(security_scheme), 
    db: AsyncSession = Depends(get_db), 
):
    # 4. Extract the raw string token from the credentials object
    token = token_auth.credentials

    payload = decode_token(token) 
    if not payload: 
        raise HTTPException( 
            status_code=401, 
            detail="Invalid token", 
        ) 
        
    repository = UserRepository(db) 
    user = await repository.get_by_id(UUID(payload["sub"])) 
    if not user: 
        raise HTTPException( 
            status_code=401, 
            detail="User not found", 
        ) 
    return user
