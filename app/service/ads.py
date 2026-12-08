from fastapi import HTTPException


from app.schemas import AdCreate, AdUpdate
from app.repository import ads as ads_repository

from app.models import Ad


#Получить все объявдения
def get_all_ads():
    return ads_repository.get_all_ads()
    
    

#Получить объявление по айди
def get_ad_by_id(ad_id:int):
    ad = ads_repository.get_ad_by_id(ad_id)

    if ad is None:
        raise HTTPException(
            status_code=404,
            detail=f"Ad with id {ad_id} does not exist"
        )
    
    return ad
    
    

#Создать объявление
def create_ad(ad: AdCreate):
    new_ad = Ad(**ad.model_dump())
    return ads_repository.create_ad(new_ad)


#Обновить данные объявления
def update_ad(ad_id: int, ad: AdUpdate):
    updated_ad = ad.model_dump(exclude_unset=True)

    updated_ad = ads_repository.update_ad(ad_id, updated_ad)
    
    
    if updated_ad is None:
        raise HTTPException(
            status_code=404,
            detail=f'AD width id {ad_id} does not exists'
        )
    return updated_ad

def delete_ad(ad_id: int ) -> None:

    deleted_ad = ads_repository.delete_ad(ad_id)

    if not deleted_ad:
        raise HTTPException(
            status_code=404,
            detail=f'AD width id {ad_id} does not exists'
        )
    
    

