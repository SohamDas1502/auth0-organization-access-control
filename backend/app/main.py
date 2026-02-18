from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List

from app.config import settings
from app.database import get_db, init_db, OrganizationData
from app.schemas import OrganizationDataResponse, OrganizationDataListItem, OrganizationDataCreate
from app.auth import VerifyToken, get_user_org_id

app = FastAPI(title="Auth0 OIDC Organization Access Control API")

# Configure CORS
origins = settings.CORS_ORIGINS.split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database
@app.on_event("startup")
def on_startup():
    init_db()

verify_token = VerifyToken()


@app.get("/")
def read_root():
    return {"message": "Auth0 OIDC Organization Access Control API"}


@app.get("/api/data", response_model=List[OrganizationDataListItem])
async def get_all_data(
    db: Session = Depends(get_db),
    payload: dict = Depends(verify_token.verify)
):
    """
    Get all data titles from all organizations.
    Requires authentication but shows all data regardless of user's organization.
    """
    data = db.query(OrganizationData).all()
    return data


@app.get("/api/data/{data_id}", response_model=OrganizationDataResponse)
async def get_data_by_id(
    data_id: int,
    db: Session = Depends(get_db),
    payload: dict = Depends(verify_token.verify)
):
    """
    Get specific data by ID.
    Only accessible if the user belongs to the same organization as the data.
    """
    # Get user's organization ID from token
    user_org_id = get_user_org_id(payload)
    
    if not user_org_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No organization found in token"
        )
    
    # Get the data
    data = db.query(OrganizationData).filter(OrganizationData.id == data_id).first()
    
    if not data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Data not found"
        )
    
    # Check if user's organization matches data's organization
    if data.organization_id != user_org_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Unauthorized access. The contents of this title is not part of your organization"
        )
    
    return data


@app.post("/api/data", response_model=OrganizationDataResponse)
async def create_data(
    data: OrganizationDataCreate,
    db: Session = Depends(get_db),
    payload: dict = Depends(verify_token.verify)
):
    """
    Create new organization data.
    Only for testing/admin purposes.
    """
    new_data = OrganizationData(**data.dict())
    db.add(new_data)
    db.commit()
    db.refresh(new_data)
    return new_data


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
