<<<<<<< HEAD
import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from .. import database, models, schemas, oauth2, utils

# We leave the router empty here so we can use custom tags below
router = APIRouter()

# --- FOLDER: Users ---

@router.get("/me", response_model=schemas.UserResponse, tags=["Users"])
def read_users_me(current_user: models.User = Depends(oauth2.get_current_user)):
    return current_user

@router.get("/", response_model=List[schemas.UserResponse], tags=["Users"])
def read_all_users(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    return db.query(models.User).offset(skip).limit(limit).all()

@router.put("/me", response_model=schemas.UserResponse, tags=["Users"])
def update_user_profile(user_update: schemas.UserUpdate, db: Session = Depends(database.get_db), current_user: models.User = Depends(oauth2.get_current_user)):
    if user_update.full_name: current_user.full_name = user_update.full_name
    if user_update.mobile_number: current_user.mobile_number = user_update.mobile_number
    if user_update.address: current_user.address = user_update.address
    db.commit()
    db.refresh(current_user)
    return current_user

@router.post("/change_password", tags=["Users"])
def change_password(pass_data: schemas.UserPasswordChange, db: Session = Depends(database.get_db), current_user: models.User = Depends(oauth2.get_current_user)):
    current_user.hashed_password = utils.Hash.bcrypt(pass_data.new_password)
    db.commit()
    return {"message": "Password Updated"}

# --- FOLDER: Family ---

@router.post("/family/invite", tags=["Family"])
def send_invite(sender_id: int, receiver_email: str, role_for_receiver: str, db: Session = Depends(database.get_db)):
    sender = db.query(models.User).filter(models.User.id == sender_id).first()
    receiver = db.query(models.User).filter(models.User.email == receiver_email).first()
    if not receiver: raise HTTPException(status_code=404, detail="User not found")

    if not sender.family_id:
        new_family_entry = models.Family(family_name=f"{sender.full_name}'s Family")
        db.add(new_family_entry)
        db.flush() 
        sender.family_id = str(new_family_entry.id) 
        db.commit()

    new_invite = models.FamilyConnection(
        sender_id=sender.id, receiver_id=receiver.id,
        receiver_role=role_for_receiver, target_family_id=sender.family_id
    )
    db.add(new_invite)
    db.commit()
    return {"message": "Invitation Sent"}

@router.get("/family/pending-requests/{user_id}", tags=["Family"])
def get_pending_invites(user_id: int, db: Session = Depends(database.get_db)):
    invites = db.query(models.FamilyConnection).filter(models.FamilyConnection.receiver_id == user_id, models.FamilyConnection.status == "pending").all()
    results = []
    for i in invites:
        sender = db.query(models.User).filter(models.User.id == i.sender_id).first()
        results.append({"invite_id": i.id, "from_name": sender.full_name, "assigned_role": i.receiver_role})
    return results

@router.post("/family/accept/{request_id}", tags=["Family"])
def accept_invite(request_id: int, db: Session = Depends(database.get_db)):
    invite = db.query(models.FamilyConnection).filter(models.FamilyConnection.id == request_id).first()
    receiver = db.query(models.User).filter(models.User.id == invite.receiver_id).first()
    receiver.family_id = invite.target_family_id
    receiver.family_role = invite.receiver_role
    if receiver.family_role == "Father": receiver.is_main_member = True
    invite.status = "accepted"
    db.commit()
    return {"message": "Joined Family"}

@router.get("/family/list/{user_id}", tags=["Family"])
def get_family_members(user_id: int, db: Session = Depends(database.get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user or not user.family_id: return []
    return db.query(models.User).filter(models.User.family_id == user.family_id).all()

@router.get("/family/member-history/{target_user_id}", tags=["Family"])
def get_member_history(target_user_id: int, requester_id: int, db: Session = Depends(database.get_db)):
    target = db.query(models.User).filter(models.User.id == target_user_id).first()
    requester = db.query(models.User).filter(models.User.id == requester_id).first()
    if target.family_id != requester.family_id: raise HTTPException(status_code=403, detail="Unauthorized")
    diagnoses = db.query(models.Diagnosis).filter(models.Diagnosis.user_id == target_user_id).all()
    return {"full_name": target.full_name, "history": diagnoses}
=======
from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from typing import List
from .. import database,models,schemas

router=APIRouter()

@router.get("/",response_model=List[schemas.UserResponse])
def read_all_users(skip:int=0,limit:int=100,db:Session=Depends(database.get_db)):
    users=db.query(models.User).offset(skip).limit(limit).all()
    return users

@router.get("/{user_id}",response_model=List[schemas.UserResponse])
def read_user(user_id:int,db:Session=Depends(database.get_db)):
    user=db.query(models.User).filter(models.User.id==user_id).first()
    return user
>>>>>>> 8946133d07972677649c3520545f1574f01be0cd
