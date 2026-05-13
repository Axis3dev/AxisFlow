from dataclasses import dataclass

def normalize_percent(value: float|str) -> float:
    s = str(value).strip().replace('%','')
    n = float(s)
    return n/100 if n>1 else n

@dataclass
class PricingInput:
    material_cost: float
    machine_hours: float
    machine_hour_rate: float
    energy_cost: float
    labor_cost: float
    postprocess_cost: float=0
    waste_percent: float=0
    contingency_percent: float=0
    discount_percent: float=0
    iva_percent: float=0.16


def calculate_price(data: PricingInput) -> dict:
    waste = data.material_cost * normalize_percent(data.waste_percent)
    base = data.material_cost + waste + data.machine_hours*data.machine_hour_rate + data.energy_cost + data.labor_cost + data.postprocess_cost
    contingency = base * normalize_percent(data.contingency_percent)
    subtotal = base + contingency
    discount = subtotal * normalize_percent(data.discount_percent)
    taxable = subtotal - discount
    iva = taxable * normalize_percent(data.iva_percent)
    total = taxable + iva
    margin = (taxable - base)/taxable if taxable else 0
    return locals()
