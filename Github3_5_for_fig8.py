import numpy as np
import matplotlib.pyplot as plt

lam = 10e-6
w0 = 0.5e-3

zL1 = 0.3 #ビームウエスト～コリメートレンズ
f = 0.3

zL2 = 0.5 #コリメートレンズ～集光レンズ
f2 = 0.1

zR = np.pi*w0**2/lam
print(zR)

z_list = []
w_list = []

# ----------------
# レンズ前
# ----------------
for zL_fluc in np.linspace(zL1-0.1,zL1+0.1,400):

    z1 = np.linspace(0,zL_fluc,400)
    w1 = w0*np.sqrt(1+(z1/zR)**2)

# レンズ位置のq
    q_in = zL_fluc + 1j*zR

# ----------------
# レンズ通過
# ----------------

    q_out = q_in/(1 - q_in/f)

# ----------------
# コリメートレンズ後
# ----------------

    z2 = np.linspace(0,zL2,400)
    qz = q_out + z2
    w2 = np.sqrt(-lam/(np.pi*np.imag(1/qz)))

# 集光レンズ位置のq
    z_focus = zL1 + zL2  # 固定位置

    zL2_new = z_focus - zL_fluc
    q_in2 = q_out + zL2_new

# ----------------
# 集光レンズ通過
# ----------------
    q_out2 = q_in2/(1 - q_in2/f2)
# ----------------
# 集光レンズ後
# ----------------
    z3 = np.linspace(0,f2*1.3,400)
    qz2 = q_out2 + z3
    w3 = np.sqrt(-lam/(np.pi*np.imag(1/qz2)))
    qz2_atf2 = q_out2 + f2
    w3_atf2=np.sqrt(-lam/(np.pi*np.imag(1/qz2_atf2)))
    
    z_list.append(zL_fluc)
    w_list.append(w3_atf2)
    
z_arr = np.array(z_list)
w_arr = np.array(w_list) * 1e3  # mmに変換

# 最小値
idx_min = np.argmin(w_arr)
z_min = z_arr[idx_min]
w_min = w_arr[idx_min]

fig, ax = plt.subplots(1,2, figsize=(10,4))

# プロット
ax[0].plot(z_arr, w_arr)

# 最小点をプロット
ax[0].plot(z_min, w_min, "ro")

# 座標表示
ax[0].set_title("Focus beam radius vs lens position")
ax[0].text(z_min-0.005, w_min-0.015,
         f"({z_min:.3f}, {w_min:.3f})")
ax[0].axis([0.2,0.4,0,0.26])        
ax[0].plot(z_list, np.array(w_list)*1e3)

ax[0].set_xlabel("position of collimating lens(m)")
ax[0].set_ylabel("beam radius(mm)")

from matplotlib.ticker import MultipleLocator

ax[0].xaxis.set_major_locator(MultipleLocator(0.05))
ax[0].grid()

# r方向プロット
r = np.linspace(-0.5e-3,0.5e-3,400)

for zL_fluc in np.linspace(zL1, zL1+0.1, 5):

    # --- q計算 ---
    q_in = zL_fluc + 1j*zR
    q_out = q_in/(1 - q_in/f)

    z_focus = zL1 + zL2
    zL2_new = z_focus - zL_fluc
    q_in2 = q_out + zL2_new
    q_out2 = q_in2/(1 - q_in2/f2)

    # --- f2位置のビーム径 ---
    q_at_f2 = q_out2 + f2
    w_f2 = np.sqrt(-lam/(np.pi*np.imag(1/q_at_f2)))

    # --- 強度分布 ---
    I = ((w_min*1e-3 / w_f2)**2) * np.exp(-2 * r**2 / w_f2**2)
    I0 = (w_min*1e-3 / w_f2)**2

    ax[1].plot(r*1e3, I, label=f"{zL_fluc:.3f}m")
    ax[1].legend(loc='lower left')
    ax[1].plot(0,I0,"ko",markersize=3)
    ax[1].text(
        0.02,I0,
        f"{I0:.2f}")

ax[1].set_title("Intensity distribution at focus for different lens positions")
ax[1].set_xlabel("r (mm)")
ax[1].set_ylabel("Intensity (a.u.)")
ax[1].grid()   

plt.show()
