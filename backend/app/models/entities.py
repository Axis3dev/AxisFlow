from sqlalchemy import Float, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from backend.app.models.core import AxisBaseModel


class Client(AxisBaseModel):
    __tablename__ = "clients"
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    phone: Mapped[str] = mapped_column(String(30), unique=True, nullable=False)
    email: Mapped[str | None] = mapped_column(String(120), nullable=True)


class Quote(AxisBaseModel):
    __tablename__ = "quotes"
    client_id: Mapped[int] = mapped_column(ForeignKey("clients.id"), nullable=False)
    status: Mapped[str] = mapped_column(String(30), default="borrador")
    subtotal: Mapped[float] = mapped_column(Float, default=0)
    iva: Mapped[float] = mapped_column(Float, default=0)
    total: Mapped[float] = mapped_column(Float, default=0)


class Order(AxisBaseModel):
    __tablename__ = "orders"
    quote_id: Mapped[int | None] = mapped_column(ForeignKey("quotes.id"), nullable=True)
    status: Mapped[str] = mapped_column(String(30), default="nuevo")
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
