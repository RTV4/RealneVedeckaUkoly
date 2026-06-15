"""
Úloha 4 – Kde se nachází meteorit?
==================================

Zadání:
    Observatoř A = (0, 0) km,  azimut k meteoritu 60° ± 1°
    Observatoř B = (20, 5) km, azimut k meteoritu 135° ± 1°
    Azimut se měří od severu (osa +y) ve směru hodinových ručiček.

Převod azimutu na směrový vektor:
    Sever = (0, 1), východ = (1, 0). Pro azimut θ (po směru hodinových
    ručiček od severu) platí:
        směr = (sin θ, cos θ)
    Kontrola: θ=0° -> (0,1) sever; θ=90° -> (1,0) východ. Souhlasí.

Triangulace (určení polohy):
    Z každé observatoře vede přímka (zaměřovací paprsek). Poloha meteoritu
    je jejich průsečíkem. Pro
        P1 + s*d1 = P2 + t*d2
    řešíme soustavu dvou lineárních rovnic pro neznámé s, t.

Nepřesnost ±1°:
    Skutečný azimut může být kdekoli v okolí ±1°. Oblast možného výskytu
    určíme metodou Monte Carlo: tisíckrát náhodně zvolíme oba azimuty
    v rozsahu ±1° a pokaždé spočítáme průsečík. Vznikne "mráček" bodů.

Program:
  - spočítá nominální polohu meteoritu a vzdálenosti od obou observatoří,
  - simuluje >= 1000 měření a vykreslí oblast možného výskytu.
"""

import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------------
# Zadané hodnoty
# ---------------------------------------------------------------------------
A = np.array([0.0, 0.0])    # observatoř A [km]
B = np.array([20.0, 5.0])   # observatoř B [km]
AZ_A, AZ_B = 60.0, 135.0    # naměřené azimuty [°]
DELTA = 1.0                 # nepřesnost azimutu ±1°


# ---------------------------------------------------------------------------
# Geometrické funkce
# ---------------------------------------------------------------------------
def smer(azimut_deg):
    """Jednotkový směrový vektor pro azimut (od severu po směru hod. ručiček)."""
    a = np.radians(azimut_deg)
    return np.array([np.sin(a), np.cos(a)])


def prusecik(P1, az1, P2, az2):
    """Průsečík dvou zaměřovacích přímek daných bodem a azimutem.

    Řeší  P1 + s*d1 = P2 + t*d2, tj. soustavu  [d1  -d2] (s, t)^T = P2 - P1.
    """
    d1, d2 = smer(az1), smer(az2)
    M = np.column_stack((d1, -d2))      # matice soustavy 2x2
    s, t = np.linalg.solve(M, P2 - P1)  # vyřešení soustavy
    return P1 + s * d1


# ---------------------------------------------------------------------------
# Monte Carlo simulace nepřesnosti měření
# ---------------------------------------------------------------------------
def simuluj(n=2000, delta=DELTA, rng=None):
    """Vrátí pole n možných poloh meteoritu při náhodné chybě azimutů ±delta."""
    if rng is None:
        rng = np.random.default_rng(1)
    # rovnoměrná chyba v rozsahu ±delta stupňů pro každou observatoř
    az_a = AZ_A + rng.uniform(-delta, delta, n)
    az_b = AZ_B + rng.uniform(-delta, delta, n)
    body = np.array([prusecik(A, a, B, b) for a, b in zip(az_a, az_b)])
    return body


# ---------------------------------------------------------------------------
# Vykreslení situace a oblasti možného výskytu
# ---------------------------------------------------------------------------
def _vykresli_situaci(ax):
    """Pomocná funkce – nakreslí přímky polohy, observatoře a meteorit."""
    # zaměřovací přímky (lines of position) – vykreslené na obě strany,
    # aby byl jejich průsečík názorně vidět
    for P, az in ((A, AZ_A), (B, AZ_B)):
        p1 = P - smer(az) * 30
        p2 = P + smer(az) * 30
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], "--", lw=1, color="gray")

    ax.scatter(*A, color="blue", s=90, marker="^", zorder=5, label="observatoř A (0, 0)")
    ax.scatter(*B, color="green", s=90, marker="^", zorder=5, label="observatoř B (20, 5)")


def nakresli(meteorit, body, soubor="uloha4_graf.png"):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 6))

    # ----- levý panel: přehled celé situace -----
    _vykresli_situaci(ax1)
    ax1.scatter(body[:, 0], body[:, 1], s=6, alpha=0.25, color="orange")
    ax1.scatter(*meteorit, color="red", s=110, marker="*", zorder=6,
                label=f"meteorit ({meteorit[0]:.2f}, {meteorit[1]:.2f})")
    ax1.annotate("60°", A + smer(AZ_A) * 4, fontsize=9)
    ax1.annotate("135°", B + smer(AZ_B) * 4, fontsize=9)
    ax1.set_title("Situace – zaměřovací přímky a jejich průsečík")
    ax1.set_xlabel("x [km]"); ax1.set_ylabel("y [km]")
    ax1.set_xlim(-3, 28); ax1.set_ylim(-3, 18)
    ax1.legend(loc="lower right", fontsize=9)
    ax1.grid(True, alpha=0.3)
    ax1.set_aspect("equal")

    # ----- pravý panel: detail oblasti možného výskytu (mráček) -----
    _vykresli_situaci(ax2)
    ax2.scatter(body[:, 0], body[:, 1], s=10, alpha=0.3, color="orange",
                label=f"možné polohy ({len(body)} simulací, ±{DELTA}°)")
    ax2.scatter(*meteorit, color="red", s=140, marker="*", zorder=6,
                label="nominální poloha")
    # výřez těsně kolem mráčku
    okraj = 0.15
    ax2.set_xlim(body[:, 0].min() - okraj, body[:, 0].max() + okraj)
    ax2.set_ylim(body[:, 1].min() - okraj, body[:, 1].max() + okraj)
    ax2.set_title("Detail – oblast možného výskytu")
    ax2.set_xlabel("x [km]"); ax2.set_ylabel("y [km]")
    ax2.legend(loc="upper right", fontsize=9)
    ax2.grid(True, alpha=0.3)
    ax2.set_aspect("equal")

    fig.suptitle("Úloha 4 – Triangulace polohy meteoritu", fontsize=13)
    fig.tight_layout()
    fig.savefig(soubor, dpi=120)
    print(f"Graf uložen do souboru: {soubor}")
    plt.show()


# ---------------------------------------------------------------------------
# Hlavní program
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print("=" * 60)
    print("ÚLOHA 4 – KDE SE NACHÁZÍ METEORIT?")
    print("=" * 60)
    print(f"Observatoř A = ({A[0]:.0f}, {A[1]:.0f}) km, azimut {AZ_A}° ± {DELTA}°")
    print(f"Observatoř B = ({B[0]:.0f}, {B[1]:.0f}) km, azimut {AZ_B}° ± {DELTA}°")

    # 1) Nominální poloha (z naměřených azimutů)
    meteorit = prusecik(A, AZ_A, B, AZ_B)
    print(f"\n1) Odhadovaná poloha meteoritu: "
          f"({meteorit[0]:.3f}, {meteorit[1]:.3f}) km")

    # 2) Vzdálenosti od observatoří
    d_A = np.linalg.norm(meteorit - A)
    d_B = np.linalg.norm(meteorit - B)
    print(f"   Vzdálenost od A: {d_A:.3f} km")
    print(f"   Vzdálenost od B: {d_B:.3f} km")

    # 3) Oblast možného výskytu – Monte Carlo (>= 1000 simulací)
    body = simuluj(n=2000)
    x, y = body[:, 0], body[:, 1]
    print(f"\n3) Oblast možného výskytu (2000 simulací, ±{DELTA}°):")
    print(f"   x v rozsahu [{x.min():.2f} ; {x.max():.2f}] km")
    print(f"   y v rozsahu [{y.min():.2f} ; {y.max():.2f}] km")
    print(f"   těžiště mráčku: ({x.mean():.3f}, {y.mean():.3f}) km")
    print(f"   rozptyl polohy: σx = {x.std():.3f} km, σy = {y.std():.3f} km")

    # rozsah vzdáleností v rámci nepřesnosti
    dA_all = np.linalg.norm(body - A, axis=1)
    dB_all = np.linalg.norm(body - B, axis=1)
    print(f"   vzdálenost od A: {dA_all.min():.2f} – {dA_all.max():.2f} km")
    print(f"   vzdálenost od B: {dB_all.min():.2f} – {dB_all.max():.2f} km")

    # 4) Graf
    print()
    nakresli(meteorit, body)
