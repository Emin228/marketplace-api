

from app.database import SessionLocal
from app.models import Ad as AD


def ad_exist(ad_id:int) ->bool:
    db = SessionLocal()
    try:
        return db.query(AD).filter(AD.id == ad_id).first() is not None
    finally:
        db.close()


def get_all_ads() -> list[AD]:
    db = SessionLocal()
    try:
        return db.query(AD).all() 
    finally:
        db.close()

def create_ad(ad:AD) -> AD:
    db = SessionLocal()
    try:
        db.add(ad)
        db.commit()
        db.refresh(ad)
        return ad
    finally:
        db.close()
    

def update_ad(ad_id: int, updated_data: dict) -> AD | None:
    db = SessionLocal()
    try:
        ad = db.get(AD, ad_id)

        if ad is None:
            return False
        
        for k, data in updated_data.items():
            setattr(ad, k, data)
        db.commit()
        db.refresh(ad)
        return ad
    finally:
        db.close()

def delete_ad(ad_id: int) -> bool:
    db = SessionLocal()
    try:
        ad = db.get(AD, ad_id)

        if ad is None:
            return None
        
        db.delete(ad)
        db.commit()
        return True
    finally:
        db.close()

def get_ad_by_id(ad_id:int) -> AD | None:
    db = SessionLocal()
    try:
        return db.get(AD, ad_id)
    finally:
        db.close()


