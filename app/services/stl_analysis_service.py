from pathlib import Path
import trimesh

def analyze_stl(path: str | Path) -> dict:
    mesh = trimesh.load_mesh(path)
    ext = mesh.extents
    return {
        "volume_mm3": float(mesh.volume),
        "area_mm2": float(mesh.area),
        "bbox_x_mm": float(ext[0]),
        "bbox_y_mm": float(ext[1]),
        "bbox_z_mm": float(ext[2]),
    }
