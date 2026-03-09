from typing import List

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.db import Base


class Category(Base):
    __tablename__ = "category"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100),
                                      nullable=False,
                                      unique=True,
                                      index=True,
                                      )
    products: Mapped[List["Product"]] = relationship(back_populates="category")
