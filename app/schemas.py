from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field, field_validator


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
    

