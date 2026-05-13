from app.services.pricing_service import PricingInput, calculate_price

def estimate_from_stl(analysis: dict, machine_profile: dict, material_profile: dict) -> dict:
    vol_cm3 = analysis['volume_mm3']/1000
    weight_g = vol_cm3 * material_profile['density_g_cm3']
    material_cost = (weight_g/1000)*material_profile['price_per_kg']
    z = analysis['bbox_mm']['z']
    layer_h = machine_profile.get('layer_height_mm',0.2)
    layers = max(1, z/layer_h)
    time_h = (layers*machine_profile.get('seconds_per_layer',6))/3600 * machine_profile.get('complexity_factor',1.0)
    inp = PricingInput(material_cost=material_cost,machine_hours=time_h,machine_hour_rate=machine_profile['hour_rate'],energy_cost=time_h*machine_profile.get('energy_per_hour',3),labor_cost=machine_profile.get('setup_labor',20),iva_percent=machine_profile.get('iva',0.16))
    out = calculate_price(inp)
    out['estimated_without_slicer'] = True
    out['weight_g'] = weight_g
    out['layers'] = layers
    return out
