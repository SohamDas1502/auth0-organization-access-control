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
            "AUTHORITY": settings.OIDC_AUTHORITY,
            "AUDIENCE": settings.OIDC_AUDIENCE,
            "CLIENT_ID": settings.OIDC_CLIENT_ID,
        }

    async def verify(
        self,
        credentials: HTTPAuthorizationCredentials = Depends(token_auth_scheme)
    ) -> dict:
        token = credentials.credentials
        
        try:
            # Get the JWKS from Auth0
            jwks_url = f'{self.config["AUTHORITY"]}/.well-known/jwks.json'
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
                # For Auth0, we validate against the issuer and API audience
                payload = jwt.decode(
                    token,
                    rsa_key,
                    algorithms=["RS256"],
                    audience=self.config["AUDIENCE"],
                    issuer=f'{self.config["AUTHORITY"]}/',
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
    """Extract organization ID from the token payload
    Auth0 includes organization ID in the org_id claim
    """
    return payload.get("org_id")
