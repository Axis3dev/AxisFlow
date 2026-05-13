from app.db.session import SessionLocal
from app.db.models.models import Client, Concept, Machine

def main() -> None:
    db = SessionLocal()
    if not db.query(Client).count():
        db.add_all([Client(name="Cliente Demo", contact="Compras")])
    if not db.query(Concept).count():
        db.add_all([Concept(name="Impresión 3D FDM", category="FDM", unit_price=120), Concept(name="Diseño 3D", category="Diseño", unit_price=450)])
    if not db.query(Machine).count():
        db.add_all([Machine(name="Bambu X1C", type="FDM", hourly_cost=95)])
    db.commit()
    db.close()
    print("Seed completado")

if __name__ == "__main__":
    main()
