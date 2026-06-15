"""
Úloha 3 – Jak připravit nejlevnější chemickou směs?
===================================================

Zadání:
    Chceme V litrů roztoku o cílové koncentraci c_cil.
    K dispozici jsou dva roztoky:
        A: koncentrace 10 %, cena 40 Kč/l
        B: koncentrace 50 %, cena 80 Kč/l

Sestavení rovnic:
    Označme x = objem roztoku A [l], y = objem roztoku B [l].
        (1) objemová bilance:  x + y = V
        (2) bilance látky:     cA*x + cB*y = c_cil * V

    Z (1) je x = V - y; dosazením do (2):
        cA*(V - y) + cB*y = c_cil*V
        y = V * (c_cil - cA) / (cB - cA)
        x = V - y

Poznámka k "nejlevnější" směsi:
    Máme dvě neznámé (x, y) a dvě rovnice (objem + koncentrace), proto je
    řešení JEDNOZNAČNÉ – pro daný objem a koncentraci neexistuje levnější
    a dražší varianta, složení i cena jsou určeny pevně. (Volba by vznikla,
    kdybychom měli třetí složku, např. vodu nebo třetí roztok.)

Program:
  - spočítá složení a cenu směsi pro libovolný objem a koncentraci,
  - vyřeší konkrétně 30 % a 35 %,
  - vykreslí závislost složení a ceny na cílové koncentraci.
"""

import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------------
# Zadané hodnoty roztoků
# ---------------------------------------------------------------------------
KONC_A, CENA_A = 0.10, 40   # roztok A: 10 %, 40 Kč/l
KONC_B, CENA_B = 0.50, 80   # roztok B: 50 %, 80 Kč/l


# ---------------------------------------------------------------------------
# Výpočet složení a ceny směsi
# ---------------------------------------------------------------------------
def slozeni_smesi(V, c_cil, kA=KONC_A, kB=KONC_B, cenaA=CENA_A, cenaB=CENA_B):
    """Vrátí (objem A, objem B, celková cena, cena za litr).

    V      – požadovaný objem [l]
    c_cil  – cílová koncentrace jako desetinné číslo (např. 0.30 pro 30 %)
    """
    if not (min(kA, kB) <= c_cil <= max(kA, kB)):
        raise ValueError(
            f"Koncentraci {c_cil:.0%} nelze namíchat z roztoků "
            f"{kA:.0%} a {kB:.0%} – musí ležet mezi nimi.")

    objem_B = V * (c_cil - kA) / (kB - kA)
    objem_A = V - objem_B
    cena = objem_A * cenaA + objem_B * cenaB
    return objem_A, objem_B, cena, cena / V


def vypis_reseni(V, c_cil):
    """Přehledně vypíše výsledek pro daný objem a koncentraci."""
    a, b, cena, cena_l = slozeni_smesi(V, c_cil)
    print(f"  Cíl: {V:g} l roztoku o koncentraci {c_cil:.0%}")
    print(f"     roztok A (10 %): {a:7.2f} l")
    print(f"     roztok B (50 %): {b:7.2f} l")
    print(f"     celková cena:    {cena:8.2f} Kč   ({cena_l:.2f} Kč/l)")


# ---------------------------------------------------------------------------
# Graf – složení a cena podle cílové koncentrace
# ---------------------------------------------------------------------------
def nakresli_graf(V=100, soubor="uloha3_graf.png"):
    koncentrace = np.linspace(KONC_A, KONC_B, 200)   # od 10 % do 50 %
    objemy_A, objemy_B, ceny = [], [], []
    for c in koncentrace:
        a, b, cena, _ = slozeni_smesi(V, c)
        objemy_A.append(a)
        objemy_B.append(b)
        ceny.append(cena)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    # levý graf – složení směsi
    ax1.plot(koncentrace * 100, objemy_A, label="roztok A (10 %)", lw=2)
    ax1.plot(koncentrace * 100, objemy_B, label="roztok B (50 %)", lw=2)
    for c in (0.30, 0.35):
        ax1.axvline(c * 100, color="gray", ls=":", lw=1)
    ax1.set_title(f"Složení směsi ({V} l)")
    ax1.set_xlabel("cílová koncentrace [%]")
    ax1.set_ylabel("objem [l]")
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    # pravý graf – cena směsi
    ax2.plot(koncentrace * 100, ceny, color="#d62728", lw=2)
    for c in (0.30, 0.35):
        _, _, cena, _ = slozeni_smesi(V, c)
        ax2.axvline(c * 100, color="gray", ls=":", lw=1)
        ax2.scatter([c * 100], [cena], color="black", zorder=5)
        ax2.annotate(f"{c:.0%}: {cena:.0f} Kč", (c * 100, cena),
                     textcoords="offset points", xytext=(8, -12))
    ax2.set_title(f"Cena směsi ({V} l)")
    ax2.set_xlabel("cílová koncentrace [%]")
    ax2.set_ylabel("cena [Kč]")
    ax2.grid(True, alpha=0.3)

    fig.suptitle("Úloha 3 – Míchání roztoků")
    fig.tight_layout()
    fig.savefig(soubor, dpi=120)
    print(f"Graf uložen do souboru: {soubor}")
    plt.show()


# ---------------------------------------------------------------------------
# Hlavní program
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print("=" * 60)
    print("ÚLOHA 3 – JAK PŘIPRAVIT NEJLEVNĚJŠÍ CHEMICKOU SMĚS?")
    print("=" * 60)
    print(f"Roztok A: {KONC_A:.0%}, {CENA_A} Kč/l")
    print(f"Roztok B: {KONC_B:.0%}, {CENA_B} Kč/l")

    print("\n1) + 2) 100 l roztoku o koncentraci 30 %:")
    vypis_reseni(100, 0.30)

    print("\n3) 100 l roztoku o koncentraci 35 %:")
    vypis_reseni(100, 0.35)

    # Ukázka obecnosti programu – libovolný objem a koncentrace
    print("\n4) Ukázka pro libovolné zadání (např. 250 l, 22 %):")
    vypis_reseni(250, 0.22)

    print()
    nakresli_graf(100)
