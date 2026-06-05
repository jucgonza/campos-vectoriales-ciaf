import numpy as np
import matplotlib.pyplot as plt


# ============================================================
# FIGURA 1: Campo vectorial + curva (Green)
# ============================================================
def figura_green():
    # Malla de puntos
    x = np.linspace(-2.5, 2.5, 20)
    y = np.linspace(-2.5, 2.5, 20)
    X, Y = np.meshgrid(x, y)

    # Campo vectorial F = (x^2 - y^3, x^3 + y^2)
    U = X**2 - Y**3
    V = X**3 + Y**2

    # Magnitud del campo
    M = np.sqrt(U**2 + V**2)

    plt.figure(figsize=(7, 6))

    # Campo vectorial coloreado por magnitud
    q = plt.quiver(
        X, Y, U, V, M,
        cmap="viridis",
        pivot="mid"
    )
    plt.colorbar(q, label="|F|")

    # Círculo x^2 + y^2 = 4
    t = np.linspace(0, 2*np.pi, 400)
    x_c = 2 * np.cos(t)
    y_c = 2 * np.sin(t)
    plt.plot(x_c, y_c, "r", linewidth=2, label="Círculo $x^2+y^2=4$")

    # Flecha de orientación antihoraria
    plt.annotate(
        "Dirección antihoraria",
        xy=(0, 2),
        xytext=(1.5, 2.3),
        arrowprops=dict(facecolor="black", arrowstyle="->")
    )

    # Estética
    plt.title("Figura 1: Campo vectorial + curva (Teorema de Green)")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.axis("equal")
    plt.legend()
    plt.grid(True)

    # Guardar figura
    plt.savefig("output/fig_green.png", dpi=150, bbox_inches="tight")
    plt.close()


# ============================================================
# FIGURA 2: Curvas de nivel + gradiente (Campo conservativo)
# ============================================================
def figura_potencial():

    # Malla
    x = np.linspace(-1.5, 2, 100)
    y = np.linspace(-1.5, 2.5, 100)
    X, Y = np.meshgrid(x, y)

    # Potencial φ(x,y) = x^2 y
    Phi = X**2 * Y

    # Gradiente ∇φ = (2xy, x^2)
    U = 2 * X * Y
    V = X**2

    plt.figure(figsize=(7, 6))

    # Curvas de nivel rellenas
    cf = plt.contourf(X, Y, Phi, 20, cmap="coolwarm", alpha=0.8)
    plt.colorbar(cf, label=r"$\phi(x,y)$")

    # Contornos
    plt.contour(X, Y, Phi, 10, colors="black", linewidths=0.5, alpha=0.6)

    # Campo gradiente
    plt.quiver(X, Y, U, V, color="white", pivot="mid", scale=50)

    # Puntos A y B
    A = (0, 0)
    B = (1, 2)

    plt.scatter(*A, color="red", s=100, marker="*", label="A = (0,0)")
    plt.scatter(*B, color="blue", s=100, marker="*", label="B = (1,2)")

    # Estética
    plt.title("Figura 2: Curvas de nivel y gradiente del potencial φ(x,y)")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.axis("equal")
    plt.legend()
    plt.grid(True)

    # Guardar figura
    plt.savefig("output/fig_potencial.png", dpi=150, bbox_inches="tight")
    plt.close()


# ============================================================
# FIGURA 3: Superficie 3D + borde (Teorema de Stokes)
# ============================================================
def figura_stokes():

    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection='3d')

    # =========================================================
    # Superficie: disco z = 0, x^2 + y^2 <= 4
    # =========================================================
    r = np.linspace(0, 2, 50)
    theta = np.linspace(0, 2*np.pi, 50)
    R, T = np.meshgrid(r, theta)

    X = R * np.cos(T)
    Y = R * np.sin(T)
    Z = np.zeros_like(X)

    ax.plot_surface(
        X, Y, Z,
        alpha=0.4,
        color="cyan",
        edgecolor="none"
    )

    # =========================================================
    # Borde C (círculo)
    # =========================================================
    t = np.linspace(0, 2*np.pi, 400)
    x_c = 2 * np.cos(t)
    y_c = 2 * np.sin(t)
    z_c = np.zeros_like(t)

    ax.plot(x_c, y_c, z_c, color="red", linewidth=2, label="Curva C")

    # =========================================================
    # Vector normal n = k
    # =========================================================
    ax.quiver(
        0, 0, 0,
        0, 0, 1,
        color="black",
        linewidth=2,
        arrow_length_ratio=0.2
    )

    ax.text(0, 0, 1.1, "n = k", color="black")

    # =========================================================
    # Estética
    # =========================================================
    ax.set_title("Figura 3: Superficie + borde (Teorema de Stokes)")
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")

    ax.set_xlim([-2.5, 2.5])
    ax.set_ylim([-2.5, 2.5])
    ax.set_zlim([0, 1.5])

    ax.legend()

    # =========================================================
    # Guardar figura
    # =========================================================
    plt.savefig("output/fig_stokes.png", dpi=150, bbox_inches="tight")
    plt.close()


# ============================================================
# MAIN
# ============================================================
if __name__ == "__main__":
    figura_green()
    print("Figura guardada como fig_green.png")
    figura_potencial()
    print("Figura guardada como fig_potencial.png")
    figura_stokes()
    print("Figura guardada como fig_stokes.png")