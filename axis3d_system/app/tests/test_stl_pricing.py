from app.services.stl_pricing_service import estimate_from_stl

def test_estimate_from_stl():
    analysis={'volume_mm3':10000,'bbox_mm':{'z':50}}
    machine={'layer_height_mm':0.2,'seconds_per_layer':6,'complexity_factor':1.1,'hour_rate':100,'energy_per_hour':4,'setup_labor':30,'iva':0.16}
    material={'density_g_cm3':1.24,'price_per_kg':400}
    out=estimate_from_stl(analysis,machine,material)
    assert out['estimated_without_slicer']
    assert out['total']>0
