

from app.models import Ad as AD

from sqlalchemy.orm import Session

def ad_exist(db:Session, ad_id:int) ->bool:
    return db.query(AD).filter(AD.id == ad_id).first() is not None


def get_all_ads(db:Session, ) -> list[AD]:
    return db.query(AD).all() 
    
def create_ad(db:Session, ad:AD) -> AD:
    db.add(ad)
    return ad
    
    

def update_ad(db:Session, ad_id: int, updated_data: dict) -> AD | None:
    ad = db.get(AD, ad_id)

    if ad is None:
        return None
        
    for k, data in updated_data.items():
        setattr(ad, k, data)
    
    
    return ad
    

def delete_ad(db:Session, ad_id: int) -> bool:
    ad = db.get(AD, ad_id)

    if ad is None:
        return False
        
    db.delete(ad)
    return True


def get_ad_by_id(db: Session, ad_id:int) -> AD | None:
    return db.get(AD, ad_id)
    


