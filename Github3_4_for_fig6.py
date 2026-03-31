import numpy as np
import matplotlib.pyplot as plt

lam = 10e-6
w0 = 0.5e-3

zL = 0.3 #ビームウエスト～コリメートレンズ
f = 0.3

zL2 = 0.5 #コリメートレンズ～集光レンズ
f2 = 0.1

zR = np.pi*w0**2/lam
print(zR)

# ----------------
# レンズ前
# ----------------

z1 = np.linspace(0,zL,400)
w1 = w0*np.sqrt(1+(z1/zR)**2)

# レンズ位置のq
q_in = zL + 1j*zR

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
q_in2 = q_out+zL2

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

#集光レンズ後のビームウエスト
z_waist = -np.real(q_out2)
zR_new = np.imag(q_out2)
w0_new = np.sqrt(lam*zR_new/np.pi)
z_waist_global = zL + zL2 + z_waist

# ----------------
# プロット
# ----------------

plt.figure(figsize=(8,4))

# コリメートレンズ前
plt.plot(z1, w1*1e3,"b")
plt.plot(z1,-w1*1e3,"b")


# コリメートレンズ後
plt.plot(zL+z2,w2*1e3,"r")
plt.plot(zL+z2,-w2*1e3,"r")

# レンズ
plt.axvline(zL,color="black",linestyle="--",label="collimating lens")
plt.axvline(zL+zL2,color="green",linestyle="--",label="focusing lens")

#集光レンズ後
plt.plot(zL+zL2+z3,w3*1e3,"r")
plt.plot(zL+zL2+z3,-w3*1e3,"r")
#ビームウエスト位置
plt.axvline(z_waist_global, color="red", linestyle="--", label="new waist")

plt.xlabel("z (m)")
plt.ylabel("beam radius (mm)")
plt.title("Gaussian beam through a lens")

plt.text(
    0.02,-2.5,
    f"$\\lambda$={lam*10**6}um\n"
    f"w0={w0*10**3}mm\n"
    f"zR={zR:.2f}m\n"
    f"f={f}m\n"
    f"f2={f2}"
    )
plt.text(
    z_waist_global-0.15,-0.2,
    f"z={z_waist_global:.3f}\n"
    f"w0'={w0_new*10**3:.3f}mm"    
    )

plt.axis([0,zL+zL2+f2*1.3,-3,3])
plt.legend(loc="upper left")
plt.grid()
plt.show()

