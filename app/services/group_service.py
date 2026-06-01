from typing import Optional

from sqlalchemy.orm import Session

from app.models.group import Group
from app.schemas.group import GroupCreate, GroupRead


class GroupService:
    """Service layer for Group entity - handles business logic."""

    def __init__(self, db: Session) -> None:
        self.db = db

    def list_groups(self, offset: int = 0, limit: int = 100) -> list[Group]:
        """Retrieve all groups with pagination."""
        return self.db.query(Group).offset(offset).limit(limit).all()

    def get_group(self, group_id: int) -> Optional[Group]:
        """Retrieve a single group by ID."""
        return self.db.query(Group).filter(Group.id == group_id).first()

    def create_group(self, group_in: GroupCreate) -> Group:
        """Create a new group."""
        group = Group(
            name=group_in.name,
            description=group_in.description,
        )
        self.db.add(group)
        self.db.commit()
        self.db.refresh(group)
        return group
