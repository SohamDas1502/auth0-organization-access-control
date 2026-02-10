from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class OrganizationDataBase(BaseModel):
    title: str
    content: str
    organization_id: str


class OrganizationDataCreate(OrganizationDataBase):
    pass


class OrganizationDataResponse(BaseModel):
    id: int
    title: str
    content: str
    organization_id: str
    created_at: datetime

    class Config:
        from_attributes = True


class OrganizationDataListItem(BaseModel):
    id: int
    title: str
    organization_id: str

    class Config:
        from_attributes = True
