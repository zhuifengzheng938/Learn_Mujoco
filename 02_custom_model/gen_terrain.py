import numpy as np
import os

script_dir = os.path.dirname(__file__)
out_path = os.path.join(script_dir, "terrain.stl")

# === 6 个顶点 ===
verts = np.array([
    [0, 0, 0],       # v0 — 地面左下
    [2, 0, 0],       # v1 — 地面右下
    [0, 4, 0],       # v2 — 地面左上 → 斜坡底边
    [2, 4, 0],       # v3 — 地面右上 → 斜坡底边
    [2, 5, 0.5],     # v4 — 斜坡顶（右后，z=0.5）
    [0, 5, 0.5],     # v5 — 斜坡顶（左后，z=0.5）
])

# === 4 个三角形（每个三角形 = 3 个顶点索引）===
faces = np.array([
    [0, 1, 3],   # 地面前半 (v0,v1,v3)
    [0, 3, 2],   # 地面后半 (v0,v3,v2)
    [3, 4, 5],   # 斜坡 (v3,v4,v5)
    [3, 5, 2],   # 斜坡 (v3,v5,v2)  — 与地面共底边
])

# === 计算法向量 ===
def calc_normal(v0, v1, v2):
    """右手定则：顶点顺序 (v0,v1,v2) 逆时针时法向量朝外"""
    edge1 = v1 - v0
    edge2 = v2 - v0
    n = np.cross(edge1, edge2)
    length = np.linalg.norm(n)
    if length == 0:
        return np.array([0, 0, 1])
    return n / length

# === 写二进制 STL（MuJoCo 只认二进制）===
import struct
with open(out_path, "wb") as f:
    # 80 字节头（写文件名或空）
    f.write(b"terrain")
    f.write(b"\x00" * 73)
    # 三角形数量
    f.write(struct.pack("<I", len(faces)))
    # 每个三角形 50 字节
    for face in faces:
        v0, v1, v2 = verts[face[0]], verts[face[1]], verts[face[2]]
        n = calc_normal(v0, v1, v2)
        # 法向量 (12 bytes)
        f.write(struct.pack("<fff", n[0], n[1], n[2]))
        # 3 个顶点 (36 bytes)
        for v in [v0, v1, v2]:
            f.write(struct.pack("<fff", v[0], v[1], v[2]))
        # 属性 (2 bytes)
        f.write(struct.pack("<H", 0))

print(f"Done: {out_path}")
