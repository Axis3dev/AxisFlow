import trimesh

def analyze_stl(path: str) -> dict:
    mesh = trimesh.load_mesh(path)
    bounds = mesh.bounds
    size = bounds[1]-bounds[0]
    return {
        'volume_mm3': float(mesh.volume),
        'area_mm2': float(mesh.area),
        'bbox_mm': {'x': float(size[0]), 'y': float(size[1]), 'z': float(size[2])},
        'watertight': bool(mesh.is_watertight),
        'faces': int(len(mesh.faces)),
    }
