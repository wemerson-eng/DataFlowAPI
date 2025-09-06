from __future__ import annotations
from typing import Generic, TypeVar, Type, Iterable, Optional, Callable
from sqlalchemy.orm import Session
from sqlalchemy import select
from .database import Base

T = TypeVar("T", bound=Base)

class Repository(Generic[T]):
    def __init__(self, session: Session, model: Type[T]):
        self.session = session
        self.model = model

    def add(self, entity: T) -> T:
        self.session.add(entity)
        return entity

    def get(self, entity_id: int) -> Optional[T]:
        return self.session.get(self.model, entity_id)

    def list(self) -> Iterable[T]:
        return self.session.scalars(select(self.model)).all()

    def find(self, predicate: Callable[[T], bool]) -> list[T]:
        return [e for e in self.list() if predicate(e)]

    def remove(self, entity: T) -> None:
        self.session.delete(entity)
