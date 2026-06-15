"""
Úloha 2 – Může projít vadný výrobek kontrolou?
==============================================

Zadání:
    Norma:           koncentrace musí být v intervalu  14,7 g/l až 15,3 g/l.
    Měřicí přístroj: má chybu ±3 %, tj. naměřená hodnota m = c * k,
                     kde k leží v intervalu [0,97 ; 1,03] a c je skutečná
                     koncentrace.

Klíčová myšlenka:
    O přijetí/vyřazení rozhoduje NAMĚŘENÁ hodnota m, ale kvalita výrobku
    závisí na SKUTEČNÉ koncentraci c. Protože přístroj měří s chybou,
    mohou nastat dvě nebezpečné situace:
        - dobrý výrobek je omylem vyřazen (falešné vyřazení),
        - vadný výrobek projde kontrolou (falešné přijetí).

Program:
  1) spočítá rozsah hodnot, které přístroj může zobrazit pro c = 15 g/l,
  2) rozhodne, zda může být dobrý výrobek vyřazen,
  3) rozhodne, zda může vadný výrobek projít,
  4) navrhne bezpečnější kontrolní interval (a ukáže, proč je přístroj
     pro danou normu vlastně nedostatečně přesný),
  5) simuluje měření pro různé skutečné koncentrace (Monte Carlo).
"""

import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------------
# Zadané hodnoty
# ---------------------------------------------------------------------------
NORMA_DOLNI = 14.7   # g/l – dolní mez normy
NORMA_HORNI = 15.3   # g/l – horní mez normy
CHYBA = 0.03         # ±3 % chyba přístroje


# ---------------------------------------------------------------------------
# Pomocné funkce
# ---------------------------------------------------------------------------
def rozsah_mereni(c, chyba=CHYBA):
    """Krajní hodnoty, které přístroj může zobrazit pro skutečnou koncentraci c."""
    return c * (1 - chyba), c * (1 + chyba)


def rozsah_skutecne(m, chyba=CHYBA):
    """Z naměřené hodnoty m zpětně rozsah možných skutečných koncentrací.
    Z m = c*k, k v [1-chyba, 1+chyba], plyne c = m/k v [m/(1+chyba), m/(1-chyba)].
    """
    return m / (1 + chyba), m / (1 - chyba)


def je_v_norme(c):
    """True, pokud skutečná koncentrace c vyhovuje normě."""
    return NORMA_DOLNI <= c <= NORMA_HORNI


# ---------------------------------------------------------------------------
# Simulace (Monte Carlo)
# ---------------------------------------------------------------------------
def simuluj_mereni(c, n=20000, chyba=CHYBA, rng=None):
    """Simuluje n měření výrobku se skutečnou koncentrací c.

    Chyba přístroje je modelována rovnoměrným rozdělením v intervalu
    [-chyba, +chyba]. Vrací naměřené hodnoty a podíl přijatých kusů.
    """
    if rng is None:
        rng = np.random.default_rng(42)
    k = rng.uniform(1 - chyba, 1 + chyba, size=n)   # náhodná chyba měření
    namereno = c * k
    prijato = (namereno >= NORMA_DOLNI) & (namereno <= NORMA_HORNI)
    return namereno, prijato.mean()


# ---------------------------------------------------------------------------
# Graf – pravděpodobnost přijetí podle skutečné koncentrace
# ---------------------------------------------------------------------------
def nakresli_graf(soubor="uloha2_graf.png"):
    koncentrace = np.linspace(13.8, 16.2, 400)
    rng = np.random.default_rng(0)
    p_prijeti = [simuluj_mereni(c, n=4000, rng=rng)[1] for c in koncentrace]

    fig, ax = plt.subplots(figsize=(9, 5.5))
    ax.plot(koncentrace, p_prijeti, color="#1f77b4", lw=2,
            label="pravděpodobnost přijetí")

    # pásmo normy (dobré výrobky)
    ax.axvspan(NORMA_DOLNI, NORMA_HORNI, color="green", alpha=0.12,
               label="norma (dobrý výrobek)")
    ax.axvline(NORMA_DOLNI, color="green", ls="--", lw=1)
    ax.axvline(NORMA_HORNI, color="green", ls="--", lw=1)
    ax.axvline(15.0, color="black", ls=":", lw=1, label="c = 15 g/l")

    ax.set_title("Úloha 2 – Pravděpodobnost přijetí výrobku podle skutečné koncentrace")
    ax.set_xlabel("skutečná koncentrace c [g/l]")
    ax.set_ylabel("podíl přijatých měření")
    ax.set_ylim(-0.05, 1.05)
    ax.legend(loc="lower center")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(soubor, dpi=120)
    print(f"Graf uložen do souboru: {soubor}")
    plt.show()


# ---------------------------------------------------------------------------
# Hlavní program
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print("=" * 64)
    print("ÚLOHA 2 – MŮŽE PROJÍT VADNÝ VÝROBEK KONTROLOU?")
    print("=" * 64)
    print(f"Norma:           {NORMA_DOLNI} – {NORMA_HORNI} g/l")
    print(f"Chyba přístroje: ±{CHYBA*100:.0f} %")

    # 1) Rozsah zobrazených hodnot pro c = 15 g/l
    dolni, horni = rozsah_mereni(15.0)
    print(f"\n1) Pro skutečnou koncentraci 15 g/l přístroj zobrazí hodnotu")
    print(f"   v intervalu  [{dolni:.3f} ; {horni:.3f}] g/l   (15 g/l ±3 %).")

    # 2) Může být dobrý výrobek vyřazen?
    print("\n2) Může být DOBRÝ výrobek omylem vyřazen?")
    print(f"   Dolní mez měření {dolni:.3f} < {NORMA_DOLNI} (norma) a")
    print(f"   horní mez měření {horni:.3f} > {NORMA_HORNI} (norma).")
    print("   ANO – i dokonalý výrobek (15 g/l) může přístroj zobrazit mimo normu,")
    print("   takže by byl zbytečně vyřazen.")

    # 3) Může vadný výrobek projít?
    # Vadný kus těsně nad normou (c > 15,3) projde, pokud ho přístroj
    # podhodnotí až do normy: c*(1-CHYBA) <= 15,3  =>  c <= 15,3/0,97.
    c_max_proklouzne = NORMA_HORNI / (1 - CHYBA)
    c_min_proklouzne = NORMA_DOLNI / (1 + CHYBA)
    print("\n3) Může VADNÝ výrobek projít kontrolou?")
    print(f"   Příklad: skutečné c = 15,5 g/l (vadné) přístroj zobrazí v rozsahu")
    d, h = rozsah_mereni(15.5)
    print(f"   [{d:.3f} ; {h:.3f}] g/l – část tohoto rozsahu padne do normy,")
    print("   takže kus může být přijat.")
    print("   ANO – vadný výrobek může projít. Konkrétně proklouznou kusy se")
    print(f"   skutečnou koncentrací v rozsazích:")
    print(f"      [{c_min_proklouzne:.3f} ; {NORMA_DOLNI}) g/l   (podhodnocené vadné)")
    print(f"      ({NORMA_HORNI} ; {c_max_proklouzne:.3f}] g/l   (nadhodnocené vadné)")

    # 4) Bezpečnější kontrolní interval (princip ochranného pásma)
    print("\n4) Bezpečnější kontrolní interval (ochranné pásmo):")
    bezp_dolni = NORMA_DOLNI * (1 + CHYBA)   # přijmout jen když i nejhorší případ vyhoví
    bezp_horni = NORMA_HORNI * (1 - CHYBA)
    print(f"   Aby přijatý kus BYL JISTĚ v normě, musí platit zároveň")
    print(f"   m >= {bezp_dolni:.3f}  a zároveň  m <= {bezp_horni:.3f}  g/l.")
    if bezp_dolni > bezp_horni:
        print(f"   Tento interval je PRÁZDNÝ ({bezp_dolni:.3f} > {bezp_horni:.3f})!")
        print("   => S chybou ±3 % NELZE zaručit bezvadnou kontrolu.")
        # jaká přesnost by stačila? 14,7*(1+e) <= 15,3*(1-e)  =>  e <= 0,6/30
        e_max = (NORMA_HORNI - NORMA_DOLNI) / (NORMA_HORNI + NORMA_DOLNI)
        print(f"   Bezpečný interval by existoval až při chybě e ≤ {e_max*100:.2f} %.")
        e = 0.01
        print(f"   Např. s přístrojem ±1 % by bezpečný interval byl")
        print(f"   [{NORMA_DOLNI*(1+e):.3f} ; {NORMA_HORNI*(1-e):.3f}] g/l.")
    else:
        print(f"   Bezpečný interval: [{bezp_dolni:.3f} ; {bezp_horni:.3f}] g/l.")

    # 5) Simulace měření pro různé skutečné koncentrace
    print("\n5) Simulace měření (20 000 měření na koncentraci):")
    print(f"   {'c [g/l]':>8} | {'P(přijetí)':>11} | poznámka")
    print("   " + "-" * 46)
    for c in (14.5, 14.7, 15.0, 15.3, 15.5, 15.8):
        _, p = simuluj_mereni(c)
        if je_v_norme(c):
            pozn = "dobrý" + ("" if p == 1 else " – ALE může být vyřazen!")
        else:
            pozn = "vadný" + (" – ALE může projít!" if p > 0 else "")
        print(f"   {c:>8.1f} | {p:>10.1%} | {pozn}")

    print()
    nakresli_graf()
