from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.congress_api import fetch_bills
from app.database import get_db
from app.models import Bill

router = APIRouter(prefix="/bills", tags=["bills"])

@router.get("/")
async def get_bills(limit: int = 20, offset: int = 0):
    """Get a list of active bills from Congress"""
    try:
        data = await fetch_bills(limit=limit, offset=offset)
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.post("/sync")
async def sync_bills(db: Session = Depends(get_db)):
    """Fetch bills from Congress API and save them to the database"""
    try:
        data = await fetch_bills(limit=20)
        bills = data.get("bills", [])

        saved = 0
        for bill in bills:
            latest_action = bill.get("latestAction", {})

            bill_id = f"{bill.get('congress')}-{bill.get('type')}-{bill.get('number')}"

            existing = db.query(Bill).filter(Bill.id == bill_id).first()
            if existing:
                continue
            
            new_bill = Bill(
                id=bill_id,
                congress=bill.get("congress"),
                number=bill.get("number"),
                bill_type=bill.get("type"),
                title=bill.get("title"),
                chamber=bill.get("originChamber"),
                lastest_action=latest_action.get("text"),
                last_action_date=latest_action.get("actionDate"),
                update_date=bill.get("updateDate"),
                api_url=bill.get("url"),
            )

            db.add(new_bill)
            saved += 1

        db.commit()
        return {"message": f"Synced {saved} new bills successfully"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/saved")
def get_saved_bills(db: Session = Depends(get_db)):
    """Get all bills saved in our database"""
    bills = db.query(Bill).all()
    return {"bills": bills, "total": len(bills)}