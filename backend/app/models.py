from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Text, DateTime, Integer
from sqlalchemy.sql import func
from app.database import Base

class Bill(Base):
    __tablename__ = "bills"

    id: Mapped[str] = mapped_column(String, primary_key=True, index=True)
    congress: Mapped[int | None] = mapped_column(Integer, nullable=True)
    number: Mapped[str | None] = mapped_column(String, nullable=True)
    bill_type: Mapped[str | None] = mapped_column(String, nullable=True)
    title: Mapped[str] = mapped_column(String, nullable=False)
    summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    status: Mapped[str | None] = mapped_column(String, nullable=True)
    sponsor: Mapped[str | None] = mapped_column(String, nullable=True)
    chamber: Mapped[str | None] = mapped_column(String, nullable=True)
    topic: Mapped[str | None] = mapped_column(String, nullable=True)
    bill_text: Mapped[str | None] = mapped_column(Text, nullable=True)
    introduced_date: Mapped[str | None] = mapped_column(String, nullable=True)
    last_action_date: Mapped[str | None] = mapped_column(String, nullable=True)
    lastest_action: Mapped[str | None] = mapped_column(String, nullable=True)
    update_date: Mapped[str | None] = mapped_column(String, nullable=True)
    api_url: Mapped[str | None] = mapped_column(String, nullable=True)
    created_at: Mapped[DateTime] = mapped_column(
        DateTime, server_default=func.now()
    )
    updated_at: Mapped[DateTime] = mapped_column(
        DateTime, server_default=func.now(), onupdate=func.now()
    )