# Reálné vědecké úlohy (matematika + Python)

Řešení čtyř reálných vědeckých a technických úloh pomocí matematiky a Pythonu.
Ke každé úloze patří samostatný okomentovaný program, který provede výpočty
a vykreslí graf. Podrobný **postup, výpočty a odpovědi** jsou v souboru
[`RESENI.md`](RESENI.md).

## Úlohy

| # | Úloha | Metoda | Program |
|---|-------|--------|---------|
| 1 | Kdy se přemnoží bakterie? | exponenciální růst, logaritmus | [`uloha1_bakterie.py`](uloha1_bakterie.py) |
| 2 | Může projít vadný výrobek kontrolou? | chyba měření, ochranné pásmo, Monte Carlo | [`uloha2_kontrola.py`](uloha2_kontrola.py) |
| 3 | Jak připravit nejlevnější chemickou směs? | soustava bilančních rovnic | [`uloha3_smes.py`](uloha3_smes.py) |
| 4 | Kde se nachází meteorit? | triangulace, Monte Carlo | [`uloha4_meteorit.py`](uloha4_meteorit.py) |

## Spuštění

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python uloha1_bakterie.py   # obdobně pro úlohy 2–4
```

Každý program vypíše výsledky do konzole a uloží graf jako PNG.

## Grafy

| | |
|---|---|
| ![Úloha 1](uloha1_graf.png) | ![Úloha 2](uloha2_graf.png) |
| ![Úloha 3](uloha3_graf.png) | ![Úloha 4](uloha4_graf.png) |
