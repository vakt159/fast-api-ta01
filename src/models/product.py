
from sqlalchemy import DateTime, func, Text, DECIMAL, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime

from src.core.db import Base

class Product(Base):
    __tablename__ = "product"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(nullable=False,
                                      unique=True,
                                      index=True,
                                      )
    description: Mapped[str] = mapped_column(Text, nullable=True)
    price: Mapped[float] = mapped_column(DECIMAL(10, 2),
                                         nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    quantity: Mapped[int] = mapped_column(nullable=False)
    category_id:Mapped[int]=mapped_column(ForeignKey("category.id"))
    category: Mapped["Category"] = relationship(back_populates="products")