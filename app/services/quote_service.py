from app.core.folio_manager import build_folio
from app.db.session import SessionLocal
from app.db.models.models import Quote, QuoteItem, Setting

class QuoteService:
    def __init__(self):
        self.db = SessionLocal()

    def _next_quote_folio(self) -> str:
        setting = self.db.get(Setting, "quote_counter")
        number = int(setting.value) if setting else 150
        if not setting:
            self.db.add(Setting(key="quote_counter", value=str(number + 1)))
        else:
            setting.value = str(number + 1)
        self.db.commit()
        return build_folio("AX", number)

    def create_quote(self, client_id: int, items: list[dict], tax_pct: float = 0.16) -> Quote:
        folio = self._next_quote_folio()
        quote = Quote(folio=folio, client_id=client_id, status="nueva")
        subtotal = 0.0
        for i in items:
            line = QuoteItem(description=i["description"], quantity=i["quantity"], unit_price=i["unit_price"], cost_internal=i.get("cost_internal",0))
            subtotal += line.quantity * line.unit_price
            quote.items.append(line)
        quote.subtotal = subtotal
        quote.tax = subtotal * tax_pct
        quote.total = quote.subtotal + quote.tax
        self.db.add(quote)
        self.db.commit()
        self.db.refresh(quote)
        return quote
