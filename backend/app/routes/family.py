import secrets

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps.auth import get_current_user
from app.models import FamilyGroup, User
from app.schemas import FamilyGroupCreate, FamilyGroupOut, FamilyInviteOut, FamilyJoinRequest

router = APIRouter(prefix="/api/family", tags=["family"])


@router.post("/create", response_model=FamilyGroupOut, status_code=status.HTTP_201_CREATED)
def create_family(
    payload: FamilyGroupCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> FamilyGroup:
    if current_user.premium_type != "family":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Family premium required")

    existing = db.query(FamilyGroup).filter(FamilyGroup.owner_telegram_id == current_user.telegram_id).first()
    if existing:
        return existing

    members = payload.member_telegram_ids[:3]
    group = FamilyGroup(
        owner_telegram_id=current_user.telegram_id,
        member_ids=members,
        invite_code=secrets.token_urlsafe(8),
    )
    db.add(group)
    db.commit()
    db.refresh(group)
    return group


@router.post("/invite", response_model=FamilyInviteOut)
def create_invite(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> FamilyInviteOut:
    group = db.query(FamilyGroup).filter(FamilyGroup.owner_telegram_id == current_user.telegram_id).first()
    if not group:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Family group not found")

    group.invite_code = secrets.token_urlsafe(8)
    db.add(group)
    db.commit()
    return FamilyInviteOut(invite_code=group.invite_code)


@router.post("/join", response_model=FamilyGroupOut)
def join_family(
    payload: FamilyJoinRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> FamilyGroup:
    group = db.query(FamilyGroup).filter(FamilyGroup.invite_code == payload.invite_code).first()
    if not group:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invite code not found")
    if current_user.telegram_id == group.owner_telegram_id:
        return group
    if current_user.telegram_id in group.member_ids:
        return group
    if len(group.member_ids) >= 3:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Family group is full")

    group.member_ids = [*group.member_ids, current_user.telegram_id]
    db.add(group)
    db.commit()
    db.refresh(group)
    return group
