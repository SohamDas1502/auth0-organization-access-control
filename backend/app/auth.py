from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
import httpx
from typing import Optional
from app.config import settings

token_auth_scheme = HTTPBearer()


class VerifyToken:
    def __init__(self):
        self.config = {
            "DOMAIN": settings.AUTH0_DOMAIN,
            "API_AUDIENCE": settings.AUTH0_API_AUDIENCE,
            "ISSUER": settings.AUTH0_ISSUER,
        }
        
        # Get JWKS
        jwks_url = f'https://{self.config["DOMAIN"]}/.well-known/jwks.json'
        self.jwks_client = None

    async def verify(
        self,
        credentials: HTTPAuthorizationCredentials = Depends(token_auth_scheme)
    ) -> dict:
        token = credentials.credentials
        
        try:
            # Get the JWKS
            jwks_url = f'https://{self.config["DOMAIN"]}/.well-known/jwks.json'
            async with httpx.AsyncClient() as client:
                jwks_response = await client.get(jwks_url)
                jwks = jwks_response.json()

            # Get the key ID from the token header
            unverified_header = jwt.get_unverified_header(token)
            rsa_key = {}
            
            for key in jwks["keys"]:
                if key["kid"] == unverified_header["kid"]:
                    rsa_key = {
                        "kty": key["kty"],
                        "kid": key["kid"],
                        "use": key["use"],
                        "n": key["n"],
                        "e": key["e"]
                    }
                    break
            
            if rsa_key:
                payload = jwt.decode(
                    token,
                    rsa_key,
                    algorithms=["RS256"],
                    audience=self.config["API_AUDIENCE"],
                    issuer=self.config["ISSUER"],
                )
                return payload
            else:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Unable to find appropriate key"
                )
                
        except JWTError as e:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=f"Invalid token: {str(e)}"
            )
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=f"Unable to validate token: {str(e)}"
            )


def get_user_org_id(payload: dict) -> Optional[str]:
    """Extract organization ID from the token payload"""
    # Auth0 includes organization ID in the token
    return payload.get("org_id")
