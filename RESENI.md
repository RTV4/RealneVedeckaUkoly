# Reálné vědecké úlohy – řešení

Postup, výpočty a odpovědi ke všem čtyřem úlohám. Ke každé úloze patří
samostatný okomentovaný program v Pythonu, který výpočty provede a vykreslí graf.

| Úloha | Program | Graf |
|-------|---------|------|
| 1. Bakterie | `uloha1_bakterie.py` | `uloha1_graf.png` |
| 2. Kontrola výrobku | `uloha2_kontrola.py` | `uloha2_graf.png` |
| 3. Míchání směsi | `uloha3_smes.py` | `uloha3_graf.png` |
| 4. Poloha meteoritu | `uloha4_meteorit.py` | `uloha4_graf.png` |

### Jak programy spustit
Knihovny `numpy` a `matplotlib` jsou nainstalované v lokálním prostředí `.venv`:
```bash
.venv/bin/python uloha1_bakterie.py
```
Každý program vypíše výsledky do konzole a uloží graf jako obrázek PNG
(a zároveň ho zobrazí, pokud běží na počítači s grafickým rozhraním).

---

## Úloha 1 – Kdy se přemnoží bakterie?

### Postup
Počet bakterií se každou hodinu zvýší o 80 %, tedy se vždy **vynásobí**
faktorem `q = 1 + 0,80 = 1,8`. Jde o **geometrickou (exponenciální) posloupnost**:

```
N(t) = N0 · q^t = 500 · 1,8^t          (t … čas v hodinách)
```

Miska je zaplněná, když `N(t) ≥ 2 000 000`. Hraniční okamžik najdeme řešením
rovnice `500 · 1,8^t = 2 000 000`, tedy `1,8^t = 4000`. Logaritmováním:

```
t = log(4000) / log(1,8)
```

### Výpočet
```
t = log(4000) / log(1,8) = 8,2940 / 0,5878 ≈ 14,11 h
```
Po dosazení celých hodin:

| hodina | počet bakterií | stav |
|-------:|---------------:|------|
| 13 | 1 041 148 | ok |
| **14** | **1 874 067** | ještě ok |
| **15** | **3 373 320** | překročeno |

`14,11 h = 14 h + 0,11·60 min ≈ 14 h 7 min`.

### Odpověď
- **Odhad:** miska se zaplní mezi **14. a 15. hodinou**.
- **Přesný okamžik překročení:** `t ≈ 14,11 h`, tj. zhruba **14 hodin a 7 minut**
  od začátku experimentu.
- Při odečítání po celých hodinách je kapacita poprvé překročena **po 15 hodinách**.

---

## Úloha 2 – Může projít vadný výrobek kontrolou?

### Postup
Norma: koncentrace `c` musí ležet v intervalu **14,7 – 15,3 g/l**.
Přístroj má chybu ±3 %, takže pro skutečnou koncentraci `c` zobrazí hodnotu

```
m = c · k,     kde k ∈ [0,97 ; 1,03]
```

O přijetí rozhoduje **naměřená** hodnota `m`, ale kvalita závisí na **skutečné**
koncentraci `c`. Proto mohou nastat chyby.

### Výpočet a rozhodnutí

**a) Rozsah měření pro c = 15 g/l**
```
m ∈ [15·0,97 ; 15·1,03] = [14,55 ; 15,45] g/l
```

**b) Může být dobrý výrobek vyřazen?**
Dolní mez 14,55 < 14,7 a horní mez 15,45 > 15,3. → **ANO.** I dokonalý
výrobek (přesně 15 g/l) může přístroj zobrazit mimo normu, takže by byl
zbytečně vyřazen.

**c) Může vadný výrobek projít?** → **ANO.** Vadný kus těsně nad normou projde,
pokud ho přístroj podhodnotí do normy. Mez najdeme z `c·0,97 ≤ 15,3` a
`c·1,03 ≥ 14,7`:
```
proklouznou vadné kusy se skutečnou koncentrací
  [14,272 ; 14,7) g/l   (přístroj je nadhodnotí do normy)
  (15,3 ; 15,773] g/l   (přístroj je podhodnotí do normy)
```

**d) Bezpečnější kontrolní interval (ochranné pásmo)**
Aby přijatý kus **jistě** vyhověl normě, musí i nejhorší případ chyby padnout
do normy:
```
m ≥ 14,7·1,03 = 15,141   a zároveň   m ≤ 15,3·0,97 = 14,841
```
Tento interval je **prázdný** (15,141 > 14,841)! S chybou ±3 % proto **nelze**
zaručit bezchybnou kontrolu – chyba přístroje (±0,45 g/l při 15 g/l) je větší
než poloviční šířka tolerance (±0,3 g/l).

Bezpečný interval existuje, až když je chyba `e` dost malá:
```
14,7·(1+e) ≤ 15,3·(1−e)  ⇒  e ≤ 0,6/30 = 0,02 = 2 %
```

### Odpověď
- Pro 15 g/l přístroj ukáže **14,55 – 15,45 g/l**.
- Dobrý výrobek **může být omylem vyřazen**; vadný výrobek **může projít**.
- **Doporučení:** přístroj s chybou ±3 % je pro tuto normu nedostatečně přesný.
  Je potřeba přesnější přístroj (**chyba ≤ ±2 %**); pak má smysl zavést ochranné
  pásmo – např. při ±1 % přijímat jen měření v intervalu **14,847 – 15,147 g/l**.

---

## Úloha 3 – Jak připravit nejlevnější chemickou směs?

### Postup
Označme `x` = objem roztoku A (10 %), `y` = objem roztoku B (50 %).
Sestavíme dvě bilanční rovnice:

```
(1) objem:  x + y = V
(2) látka:  0,10·x + 0,50·y = c · V       (c … cílová koncentrace)
```

Dosazením `x = V − y` do (2) dostaneme obecný vzorec:

```
y = V · (c − 0,10) / (0,50 − 0,10)
x = V − y
cena = x·40 + y·80   [Kč]
```

### Výpočet

**100 l o koncentraci 30 %** (`c = 0,30`):
```
y = 100·(0,30−0,10)/(0,40) = 50 l   →  x = 50 l
cena = 50·40 + 50·80 = 2000 + 4000 = 6000 Kč  (60 Kč/l)
```

**100 l o koncentraci 35 %** (`c = 0,35`):
```
y = 100·(0,35−0,10)/(0,40) = 62,5 l →  x = 37,5 l
cena = 37,5·40 + 62,5·80 = 1500 + 5000 = 6500 Kč  (65 Kč/l)
```

### Odpověď
- **30 %:** smíchat **50 l roztoku A a 50 l roztoku B**, cena **6000 Kč** (60 Kč/l).
- **35 %:** smíchat **37,5 l A a 62,5 l B**, cena **6500 Kč** (65 Kč/l).
- Pozn.: máme 2 neznámé a 2 rovnice, takže složení i cena jsou **jednoznačně
  určeny** – pro daný objem a koncentraci neexistuje žádná levnější varianta
  (volba by vznikla teprve při třetí složce, např. vodě).

---

## Úloha 4 – Kde se nachází meteorit?

### Postup
Azimut se měří od **severu** (osa +y) ve směru hodinových ručiček, proto směr
o azimutu `θ` je vektor `(sin θ, cos θ)`. Z každé observatoře vede zaměřovací
**přímka**; meteorit leží v jejich **průsečíku** (triangulace).

Přímky lze zapsat pomocí směrnice `k = cos θ / sin θ` (= Δy/Δx):
```
A (0,0),  azimut 60°:   y = cot(60°)·x        = 0,5774·x
B (20,5), azimut 135°:  y = 5 + cot(135°)·(x−20) = 25 − x
```

### Výpočet
Položíme přímky rovny:
```
0,5774·x = 25 − x   ⇒   1,5774·x = 25   ⇒   x = 15,85 ;  y = 9,15
```
Vzdálenosti (Pythagorova věta):
```
d_A = √(15,85² + 9,15²) ≈ 18,30 km
d_B = √((15,85−20)² + (9,15−5)²) = √(4,15² + 4,15²) ≈ 5,87 km
```

**Oblast možného výskytu (chyba ±1°)** – metoda Monte Carlo (2000 simulací):
náhodně měníme oba azimuty v rozsahu ±1° a počítáme průsečíky. Vznikne malý
kosočtverečný „mráček" (průnik dvou úhlových výsečí):
```
x ∈ [15,53 ; 16,17] km,   y ∈ [8,87 ; 9,44] km
vzdálenost od A: 18,11 – 18,48 km
vzdálenost od B:  5,51 –  6,22 km
```

### Odpověď
- **Odhadovaná poloha meteoritu:** přibližně **(15,85 ; 9,15) km**.
- **Vzdálenost od A ≈ 18,30 km**, **vzdálenost od B ≈ 5,87 km**.
- Kvůli nepřesnosti ±1° leží meteorit v malé oblasti o velikosti zhruba
  **0,6 × 0,5 km** kolem tohoto bodu (viz pravý panel grafu).

> **Poznámka (vědecká poctivost):** Při doslovném čtení vychází průsečík na
> *zpětném* azimutu observatoře B (meteorit je od B na severozápad, tj. ve směru
> 315°, zatímco B měřila 135°). Triangulace se standardně počítá jako průsečík
> dvou **přímek polohy**, což dává uvedený výsledek; program tuto přímku vykresluje
> na obě strany, aby byl průsečík názorný.
