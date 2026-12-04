from pathlib import Path
from PIL import Image

IMG = Path("sources/hs2583/images")
Z = Path("sources/hs2583/zooms")
Z.mkdir(parents=True, exist_ok=True)

# 1. F-516x natural high-res zooms (no harsh autocontrast that darkens stains)
im1 = Image.open(IMG / "F-516x_c1.jpg")
W, H = im1.size
im1.crop((int(W*0.54), int(H*0.10), int(W*0.75), int(H*0.42))).save(Z / "F-516x_2r_a_mid.jpg", quality=94)
im1.crop((int(W*0.54), int(H*0.40), int(W*0.75), int(H*0.75))).save(Z / "F-516x_2r_a_low.jpg", quality=94)
im1.crop((int(W*0.24), int(H*0.07), int(W*0.47), int(H*0.42))).save(Z / "F-516x_1v_b_top.jpg", quality=94)

im0 = Image.open(IMG / "F-516x_c0.jpg")
W0, H0 = im0.size
im0.crop((int(W0*0.08), int(H0*0.06), int(W0*0.30), int(H0*0.42))).save(Z / "F-516x_2v_a_top.jpg", quality=94)
im0.crop((int(W0*0.54), int(H0*0.06), int(W0*0.76), int(H0*0.42))).save(Z / "F-516x_1r_a_top.jpg", quality=94)

# 2. Cluster 073/074/078/084 cleanest natural zooms
im074_0 = Image.open(IMG / "F-8epz_c0.jpg")
w, h = im074_0.size
im074_0.crop((int(w*0.74), int(h*0.07), int(w*0.96), int(h*0.46))).save(Z / "F-8epz_1r_b_top.jpg", quality=94)
im074_1 = Image.open(IMG / "F-8epz_c1.jpg")
w, h = im074_1.size
im074_1.crop((int(w*0.54), int(h*0.36), int(w*0.77), int(h*0.72))).save(Z / "F-8epz_2r_a_mid.jpg", quality=94)
im074_1.crop((int(w*0.74), int(h*0.06), int(w*0.96), int(h*0.46))).save(Z / "F-8epz_2r_b_top.jpg", quality=94)

im073_0 = Image.open(IMG / "F-01ku_c0.jpg")
w, h = im073_0.size
im073_0.crop((int(w*0.06), int(h*0.14), int(w*0.54), int(h*0.45))).save(Z / "F-01ku_1r_a_mid.jpg", quality=94)
im073_1 = Image.open(IMG / "F-01ku_c1.jpg")
w, h = im073_1.size
im073_1.crop((int(w*0.06), int(h*0.06), int(w*0.54), int(h*0.50))).save(Z / "F-01ku_1v_a_top.jpg", quality=94)
im073_1.crop((int(w*0.48), int(h*0.06), int(w*0.96), int(h*0.50))).save(Z / "F-01ku_1v_b_top.jpg", quality=94)

im078_1 = Image.open(IMG / "F-jnvq_c1.jpg")
w, h = im078_1.size
im078_1.crop((int(w*0.05), int(h*0.06), int(w*0.55), int(h*0.50))).save(Z / "F-jnvq_1v_a_top.jpg", quality=94)
im078_1.crop((int(w*0.45), int(h*0.06), int(w*0.96), int(h*0.50))).save(Z / "F-jnvq_1v_b_top.jpg", quality=94)

print("Saved natural zooms!")
