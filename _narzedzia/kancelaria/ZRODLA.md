# /przyklad-kancelaria: skąd co pochodzi

Strona pokazowa wymyślonej kancelarii „Przykładna”. Nazwa, osoby, adres, telefon i e-mail są zmyślone.

## Obrazy

Wszystkie `img/kancelaria-*` pochodzą z sześciu obrazów, które dostarczył Jakub. Zostały **wygenerowane w ChatGPT**. To nie są prawdziwe wnętrza ani dokumenty, a stopka strony mówi o tym wprost.

| `img/kancelaria-…` | Plik źródłowy | Co to jest |
|---|---|---|
| `gabinet`, `fotel`, `blat`, `lamele`, `sciana` | `gabinet.jpg` (2000 × 1125) | całość, zbliżenia i tła sekcji |
| `gabinet-tel`, `lampa-tel` | `gabinet-pion.jpg` (1125 × 2000) | wejście i asystent na telefonie |
| `noc`, `noc-tel`, `noc-pion` | te same | gabinet zgaszony (`zgas` w `zdjecia.py`) |
| `rodzina`, `spadek`, `umowa`, `faktura` (+ `-tel`) | `rodzina.jpg`, `spadek.jpg`, `umowa.jpg`, `faktura.jpg` (2000 × 2000) | przedmioty przy czterech sprawach |

W `umowa` i `faktura` rozmyte są angielskie i zniekształcone napisy (`rozmyj` w `kadry.json`), a jasność czterech zdjęć jest zbliżona do siebie (`jasnosc`).

### Podmiana zdjęcia

1. Włóż nowy plik pod tą samą nazwą do folderu z pozostałymi.
2. Jeśli przedmioty leżą gdzie indziej, popraw `kadr` i `rozmyj` w `kadry.json` (piksele oryginału).
3. Gdy zmieniasz gabinet, popraw też położenie lampy: `data-lampa` w `strona.html` (szerokość i wysokość kadru, potem wysokość klosza). Od tego zależy, kiedy zapala się światło u asystenta.
4. Uruchom oba polecenia z „Budowanie”. Gdy zdjęcia sprawy nie ma, pozycja pokazuje się bez niego.

### Światło

Na zapalonym gabinecie leży warstwa `.noc` z gabinetem zgaszonym i zmienia się tylko jej przezroczystość. Lampa zapala się sama i zostaje zapalona: na wejściu 0,7 s po wczytaniu obrazów, u asystenta, gdy klosz jest na ekranie. Gdy obrazy się spóźniają, światło i tak włącza się po ok. 3 s; na wejściu pilnuje tego sam CSS.

## Reszta

- **Czcionki** (z własnego serwera, `/fonts`): Marcellus i Instrument Sans, licencja SIL Open Font License 1.1, pełny tekst i autorzy w `fonts/OFL.txt`.
- **Skrypty**: własne, w samej stronie. Nic z zewnątrz, bez statystyk i ciasteczek.

## Budowanie

    python3 _narzedzia/kancelaria/zdjecia.py FOLDER_ZE_ZDJECIAMI   # tylko gdy zmieniasz zdjęcia
    python3 _narzedzia/kancelaria/buduj.py

Treść zmieniaj w `strona.html`, nie w gotowym pliku.
