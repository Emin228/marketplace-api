from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field, field_validator, EmailStr
from datetime import datetime

class AdBase(BaseModel):
    ad_name: str = Field(..., max_length=127) 
    description: str | None = Field(default=None, max_length=1027)
    price: Decimal = Field(ge=0)


    @field_validator("ad_name")
    @classmethod
    def ad_name_not_empty(cls, v:str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("Ad name cannot be empty")
        return v


class AdCreate(AdBase):
    pass

class Ad(AdBase):
    model_config = ConfigDict(from_attributes=True)
    id: int

#Обновление 
class AdUpdate(BaseModel):
    ad_name: str | None = Field(default=None, max_length=127)
    description: str | None = Field(default=None, max_length=1027)
    price: Decimal | None = Field(default=None, ge=0)


    @field_validator('ad_name', 'price')
    @classmethod
    def validate_not_none(cls, v):
        if v is None:
            raise ValueError("Field cannot be null")
        return v

    @field_validator("ad_name")
    @classmethod
    def ad_name_not_empty(cls, v:str | None) -> str | None:
        if v is None:
            return v
        
        v = v.strip()
        if not v:
            raise ValueError("Ad name cannot be empty")
        return v


class UserCreate(BaseModel):
    username: str = Field(max_length=50)
    email: EmailStr 
    password: str = Field(min_length=8, max_length=128)
    
    

    @field_validator("username")
    @classmethod
    def user_name_not_empty(cls, v:str ) -> str:
    
        v = v.strip()
        if len(v) < 3:
            raise ValueError("Username must contain at least 3 characters")
        if not v:
            raise ValueError("User name cannot be empty")
        return v

class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str = Field(max_length=50)
    email: EmailStr 
    is_active: bool 
    created_at: datetime 


class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    

