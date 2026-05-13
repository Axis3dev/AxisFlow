from app.db.session import SessionLocal
from app.db.models.entities import Client, Machine

def seed():
    db = SessionLocal()
    if not db.query(Client).first():
        db.add_all([Client(name='Cliente Demo', email='demo@axis3d.mx')])
    if not db.query(Machine).first():
        db.add_all([Machine(name='FDM Pro', type='fdm', cost_per_hour=120, power_kw=0.35)])
    db.commit(); db.close()

if __name__=='__main__':
    seed()
