"""
Úloha 1 – Kdy se přemnoží bakterie?
===================================

Model růstu:
    Na začátku je N0 = 500 bakterií. Každou hodinu se počet zvýší o 80 %,
    tedy se vynásobí faktorem q = 1 + 0,80 = 1,8.

    Po t hodinách:        N(t) = N0 * q**t
    Petriho miska pojme:  KAPACITA = 2 000 000 bakterií.

Hledáme okamžik, kdy N(t) >= KAPACITA. Rovnici
    N0 * q**t = KAPACITA
vyřešíme logaritmem:
    t = log(KAPACITA / N0) / log(q)

Program:
  1) spočítá počet bakterií po zadaném počtu hodin,
  2) určí přesný (spojitý) okamžik překročení kapacity,
  3) určí první celou hodinu, kdy je miska zaplněná,
  4) vykreslí graf počtu bakterií v závislosti na čase.
"""

import math
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------------
# Zadané hodnoty
# ---------------------------------------------------------------------------
N0 = 500            # počáteční počet bakterií
PRIRUSTEK = 0.80    # nárůst o 80 % za hodinu
Q = 1 + PRIRUSTEK   # růstový faktor za jednu hodinu (= 1,8)
KAPACITA = 2_000_000  # maximální počet bakterií v misce


# ---------------------------------------------------------------------------
# Základní funkce modelu
# ---------------------------------------------------------------------------
def pocet_bakterii(t, n0=N0, q=Q):
    """Vrátí počet bakterií po t hodinách (spojitý exponenciální model)."""
    return n0 * q ** t


def okamzik_prekroceni(n0=N0, q=Q, kapacita=KAPACITA):
    """Vrátí přesný čas (v hodinách), kdy počet bakterií dosáhne kapacity.

    Řeší rovnici  n0 * q**t = kapacita  =>  t = log(kapacita/n0) / log(q).
    """
    return math.log(kapacita / n0) / math.log(q)


def prvni_cela_hodina(n0=N0, q=Q, kapacita=KAPACITA):
    """Vrátí první CELOU hodinu, ve které je kapacita poprvé překročena."""
    return math.ceil(okamzik_prekroceni(n0, q, kapacita))


# ---------------------------------------------------------------------------
# Vykreslení grafu
# ---------------------------------------------------------------------------
def nakresli_graf(t_krit, soubor="uloha1_graf.png"):
    """Vykreslí počet bakterií v čase spolu s hranicí kapacity."""
    # jemná spojitá křivka po okamžik překročení (+ kousek navíc)
    t_max = t_krit + 1.5
    casy = [i * t_max / 400 for i in range(401)]
    pocty = [pocet_bakterii(t) for t in casy]

    fig, ax = plt.subplots(figsize=(9, 5.5))
    ax.plot(casy, pocty, color="#1f77b4", lw=2, label="N(t) = 500 · 1,8ᵗ")

    # body pro celé hodiny (jak by je mikrobiolog odečítal)
    cele_hodiny = list(range(0, math.ceil(t_max) + 1))
    ax.scatter(cele_hodiny, [pocet_bakterii(h) for h in cele_hodiny],
               color="#1f77b4", zorder=5, s=25)

    # vodorovná čára = kapacita misky
    ax.axhline(KAPACITA, color="red", ls="--", lw=1.5,
               label=f"kapacita = {KAPACITA:,} bakterií".replace(",", " "))
    # svislá čára = přesný okamžik překročení
    ax.axvline(t_krit, color="green", ls=":", lw=1.5,
               label=f"překročení v t = {t_krit:.2f} h")

    ax.set_title("Úloha 1 – Růst bakteriální kultury")
    ax.set_xlabel("čas t [hodiny]")
    ax.set_ylabel("počet bakterií N(t)")
    ax.legend(loc="upper left")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(soubor, dpi=120)
    print(f"Graf uložen do souboru: {soubor}")
    plt.show()


# ---------------------------------------------------------------------------
# Hlavní program
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print("=" * 60)
    print("ÚLOHA 1 – KDY SE PŘEMNOŽÍ BAKTERIE?")
    print("=" * 60)
    print(f"Počáteční počet:   {N0} bakterií")
    print(f"Růst za hodinu:    +{PRIRUSTEK*100:.0f} %  (faktor q = {Q})")
    print(f"Kapacita misky:    {KAPACITA:,} bakterií".replace(",", " "))

    # 1) Tabulka počtu bakterií po jednotlivých hodinách
    print("\nPočet bakterií po jednotlivých hodinách:")
    print(f"{'hodina':>6} | {'počet bakterií':>16} | stav")
    print("-" * 40)
    t_krit = okamzik_prekroceni()
    for h in range(0, prvni_cela_hodina() + 1):
        n = pocet_bakterii(h)
        stav = "PŘEKROČENO" if n >= KAPACITA else "ok"
        print(f"{h:>6} | {n:>16,.0f} | {stav}".replace(",", " "))

    # 2) Odhad a přesný okamžik
    print("\nVÝSLEDKY:")
    print(f"  Odhad (celé hodiny): miska se zaplní mezi 14. a 15. hodinou.")
    print(f"  Po 14 h je {pocet_bakterii(14):,.0f} bakterií (ještě ok)."
          .replace(",", " "))
    print(f"  Po 15 h je {pocet_bakterii(15):,.0f} bakterií (překročeno)."
          .replace(",", " "))
    hodiny = int(t_krit)
    minuty = (t_krit - hodiny) * 60
    print(f"  Přesný okamžik překročení: t = {t_krit:.4f} h "
          f"(≈ {hodiny} h {minuty:.0f} min).")
    print(f"  První celá hodina s překročením: {prvni_cela_hodina()}. hodina.")

    # 3) Ukázka výpočtu pro zadaný počet hodin
    print("\nUkázka – počet bakterií po zadaném počtu hodin:")
    for h in (5, 10, 14, 20):
        print(f"  po {h:>2} h:  {pocet_bakterii(h):,.0f} bakterií"
              .replace(",", " "))

    # 4) Graf
    print()
    nakresli_graf(t_krit)
