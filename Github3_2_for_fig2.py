import numpy as np
import matplotlib.pyplot as plt

# パラメータ
lam = 1e-6        # 波長 (m)
w0 = 0.5e-3       # ウエスト半径 (m)
zR = np.pi*w0**2/lam

# z方向
z = np.linspace(0,1.6,400)
w = w0*np.sqrt(1+(z/zR)**2)
z1_list = np.linspace(0,1.4,8)

# r方向（断面）
r = np.linspace(-2e-3,2e-3,400)

fig, ax = plt.subplots(1,2, figsize=(10,4))

# --- 左：ビーム半径 ---
ax[0].plot(z, w*1e3,color='b')
ax[0].plot(z,-w*1e3,color='b')
ax[0].set_xlabel("z (m)")
ax[0].set_ylabel("beam radius (mm)")
ax[0].set_title("Gaussian beam propagation")
ax[0].grid()

for z1 in z1_list:
    w1 = w0*np.sqrt(1+(z1/zR)**2)
    I = (w0/w1)**2 * np.exp(-2*r**2/w1**2)
    ax[1].plot(r*1e3,I,label=f"z={z1:.1f} m")

# --- 右：強度分布 ---
ax[1].set_xlabel("r (mm)")
ax[1].set_ylabel("Intensity (a.u.)")
ax[1].set_title("Intensity")
ax[1].legend()
ax[1].grid()

plt.tight_layout()
plt.show()
