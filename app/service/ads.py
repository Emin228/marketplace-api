from fastapi import HTTPException
from sqlalchemy.orm import Session


from app.schemas import AdCreate, AdUpdate
from app.repository import ads as ads_repository

from app.models import Ad



#Получить все объявдения
def get_all_ads(db: Session):
    return ads_repository.get_all_ads(db)
    

#Получить объявление по айди
def get_ad_by_id(db: Session, ad_id:int):
    ad = ads_repository.get_ad_by_id(db, ad_id)
    
    if ad is None:
        raise HTTPException(
            status_code=404,
            detail=f"Ad with id {ad_id} does not exist"
        )
    
    return ad
    
        
    

#Создать объявление
def create_ad(db: Session, ad: AdCreate):
    new_ad = Ad(**ad.model_dump())
    created_ad = ads_repository.create_ad(db, new_ad)
    db.commit()
    db.refresh(created_ad)
    return created_ad
    
    
            


#Обновить данные объявления
def update_ad(db: Session, ad_id: int, ad: AdUpdate):
    updated_data = ad.model_dump(exclude_unset=True)
    
    updated_ad = ads_repository.update_ad(db, ad_id, updated_data)
    
    
    if updated_ad is None:
        raise HTTPException(
            status_code=404,
            detail=f'AD width id {ad_id} does not exists'
        )
    db.commit()
    db.refresh(updated_ad)
    return updated_ad
        

def delete_ad(db: Session, ad_id: int ) -> None:
    deleted_ad = ads_repository.delete_ad(db, ad_id)
    
    if not deleted_ad:
        raise HTTPException(
            status_code=404,
            detail=f'AD width id {ad_id} does not exists'
        )
    db.commit()
        
    
    

