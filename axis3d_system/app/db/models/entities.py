from sqlalchemy import String, Float, Date, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from app.db.base import Base

class Client(Base):
    __tablename__='clients'
    id: Mapped[int]=mapped_column(primary_key=True)
    name: Mapped[str]=mapped_column(String(180), index=True)
    email: Mapped[str|None]=mapped_column(String(150))
    phone: Mapped[str|None]=mapped_column(String(40))
    whatsapp: Mapped[str|None]=mapped_column(String(40))
    rfc: Mapped[str|None]=mapped_column(String(20))
    fiscal_regime: Mapped[str|None]=mapped_column(String(80))
    quotes=relationship('Quote', back_populates='client')

class Machine(Base):
    __tablename__='machines'
    id: Mapped[int]=mapped_column(primary_key=True)
    name: Mapped[str]=mapped_column(String(120))
    type: Mapped[str]=mapped_column(String(40))
    cost_per_hour: Mapped[float]=mapped_column(Float, default=0)
    power_kw: Mapped[float]=mapped_column(Float, default=0)

class Quote(Base):
    __tablename__='quotes'
    id: Mapped[int]=mapped_column(primary_key=True)
    folio: Mapped[str]=mapped_column(String(30), unique=True, index=True)
    created_at: Mapped[datetime]=mapped_column(DateTime, default=datetime.utcnow)
    due_date: Mapped[Date|None]=mapped_column(Date)
    status: Mapped[str]=mapped_column(String(30), default='nueva')
    client_id: Mapped[int]=mapped_column(ForeignKey('clients.id'))
    subtotal: Mapped[float]=mapped_column(Float, default=0)
    discount: Mapped[float]=mapped_column(Float, default=0)
    iva: Mapped[float]=mapped_column(Float, default=0)
    total: Mapped[float]=mapped_column(Float, default=0)
    internal_cost: Mapped[float]=mapped_column(Float, default=0)
    margin: Mapped[float]=mapped_column(Float, default=0)
    client=relationship('Client', back_populates='quotes')
    items=relationship('QuoteItem', back_populates='quote', cascade='all, delete-orphan')

class QuoteItem(Base):
    __tablename__='quote_items'
    id: Mapped[int]=mapped_column(primary_key=True)
    quote_id: Mapped[int]=mapped_column(ForeignKey('quotes.id'))
    description: Mapped[str]=mapped_column(Text)
    quantity: Mapped[float]=mapped_column(Float, default=1)
    unit_price: Mapped[float]=mapped_column(Float, default=0)
    source_type: Mapped[str]=mapped_column(String(30), default='manual')
    quote=relationship('Quote', back_populates='items')
