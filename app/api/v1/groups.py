from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas.group import GroupCreate, GroupRead
from app.services.group_service import GroupService

router = APIRouter(prefix="/groups", tags=["groups"])


def get_group_service(db: Session = Depends(get_db)) -> GroupService:
    """Factory de injeção de dependência (DIP)."""
    return GroupService(db)


@router.get("/", response_model=list[GroupRead])
def list_groups(
    skip: int = 0,
    limit: int = 100,
    service: GroupService = Depends(get_group_service),
) -> list[GroupRead]:
    return service.list_groups(skip=skip, limit=limit)


@router.post("/", response_model=GroupRead, status_code=status.HTTP_201_CREATED)
def create_group(
    group_in: GroupCreate,
    service: GroupService = Depends(get_group_service),
) -> GroupRead:
    return service.create_group(group_in)


@router.get("/{group_id}", response_model=GroupRead)
def get_group(
    group_id: int,
    service: GroupService = Depends(get_group_service),
) -> GroupRead:
    return service.get_group_or_404(group_id)

