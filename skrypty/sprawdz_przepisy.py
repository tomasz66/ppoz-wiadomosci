"""Pilnuje zmian w przepisach ppoż. - oficjalne API Sejmu (ELI), bez AI i bez kosztów.

akty.json ─► API Sejmu ─► przepisy-zmiany.json ─► aplikacja Inspektor PPOŻ, „Zmiany w przepisach”

Pola „co”, „dla” (wyjaśnienie po ludzku) i „wazne” dopisuje automat Claude - skrypt ich nie nadpisuje.
"""

import json
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import date, timedelta
from pathlib import Path

API = "https://api.sejm.gov.pl/"
KADENCJA = "term10"
POLA_OPISU = ("krotko", "co", "punkty", "przyklad", "dla", "podsumowanie", "opowiedz", "wazne")  # pisze automat Claude
DNI_WSTECZ = 365
TIMEOUT_S = 40
PROB = 3
PRZERWA_S = 5
KATALOG = Path(__file__).resolve().parent.parent
PLIK = KATALOG / "przepisy-zmiany.json"

ZMIANA, NOWY, JEDNOLITY, UCHYLONY = "ZMIANA", "NOWY AKT", "TEKST JEDNOLITY", "UCHYLONY"

# Nowe akty szukane po słowach z tytułu; drugi element zawęża zbyt szerokie wyniki
SZUKANE_AKTY = [
    ("przeciwpożarow", ""),
    ("ratowniczo-gaśnicz", ""),
    ("warunków technicznych, jakim", r"budynki|paliw|gazow"),
    ("hotelarskich", ""),
]
SZUKANE_PROJEKTY = ["ochronie przeciwpożarowej", "Państwowej Straży Pożarnej", "Prawo budowlane", "usługach hotelarskich", "ochronie ludności"]
POMIJAJ = re.compile(r"środków finansowych|ubezpieczeniach obowiązkowych|uposażeni|zaopatrzeniu emerytalnym|upoważnienia|modernizacji|zakwaterowania", re.I)


def pobierz(sciezka, **parametry):
    adres = API + sciezka + ("?" + urllib.parse.urlencode(parametry) if parametry else "")
    zadanie = urllib.request.Request(adres, headers={"User-Agent": "Mozilla/5.0"})
    for proba in range(1, PROB + 1):
        try:
            return json.load(urllib.request.urlopen(zadanie, timeout=TIMEOUT_S))
        except OSError:  # API Sejmu bywa przeciążone - chwila przerwy i ponownie
            if proba == PROB:
                raise
            time.sleep(PRZERWA_S * proba)


def link_isap(adres):
    return f"https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id={adres}"


def wpis(akt, rodzaj):
    return {
        "id": akt["ELI"], "rodzaj": rodzaj, "data": akt.get("promulgation", ""), "od": akt.get("entryIntoForce", ""),
        "tytul": akt["title"], "dotyczy": [], "glowny": False, "link": link_isap(akt["address"]),
        "pdf": f"{API}eli/acts/{akt['ELI']}/text.pdf",
    }


def zbierz_akty(akty, od_dnia):
    zmiany = {}

    def dodaj(eli, rodzaj, zrodlo):
        if eli not in zmiany:
            akt = pobierz(f"eli/acts/{eli}")
            if akt.get("promulgation", "") < od_dnia:
                return
            zmiany[eli] = wpis(akt, rodzaj)
        z = zmiany[eli]
        if zrodlo["eli"] not in [d["eli"] for d in z["dotyczy"]]:
            # Data z listy nowelizacji dotyczy tego konkretnego aktu, data „od” wpisu - całej nowelizacji
            z["dotyczy"].append({"eli": zrodlo["eli"], "nazwa": zrodlo["nazwa"], "od": zrodlo.get("od", "")})
        z["glowny"] = z["glowny"] or zrodlo["glowny"]

    for a in akty:
        dane = pobierz(f"eli/acts/{a['eli']}")
        powiazane = dane.get("references", {})
        rok = int(od_dnia[:4])
        for klucz, rodzaj in (("Akty zmieniające", ZMIANA), ("Inf. o tekście jednolitym", JEDNOLITY)):
            for r in powiazane.get(klucz, []):
                if int(r["id"].split("/")[1]) >= rok:
                    dodaj(r["id"], rodzaj, {**a, "od": r.get("date", "")})

        if dane.get("repealDate", "") >= od_dnia:
            z = wpis(dane, UCHYLONY)
            z.update(id=a["eli"] + "#uchylony", data=dane["repealDate"], od=dane["repealDate"], glowny=a["glowny"],
                     dotyczy=[{"eli": a["eli"], "nazwa": a["nazwa"], "od": dane["repealDate"]}])
            zmiany[z["id"]] = z
    return zmiany


def zbierz_nowe(zmiany, od_dnia):
    for rok in range(int(od_dnia[:4]), date.today().year + 1):
        for fraza, zawezenie in SZUKANE_AKTY:
            for akt in pobierz("eli/acts/search", publisher="DU", year=rok, title=fraza, limit=100).get("items", []):
                pomin = akt["ELI"] in zmiany or akt["promulgation"] < od_dnia
                if pomin or POMIJAJ.search(akt["title"]) or not re.search(zawezenie, akt["title"], re.I):
                    continue
                tytul = akt["title"]
                rodzaj = JEDNOLITY if tytul.startswith("Obwieszczenie") else ZMIANA if "zmieniając" in tytul else NOWY
                zmiany[akt["ELI"]] = {**wpis(akt, rodzaj), "glowny": rodzaj != JEDNOLITY}


def zbierz_projekty(od_dnia):
    projekty = {}
    for fraza in SZUKANE_PROJEKTY:
        for p in pobierz(f"sejm/{KADENCJA}/processes", title=fraza, limit=100):
            if p.get("documentType") != "projekt ustawy" or POMIJAJ.search(p["title"]) or p["number"] in projekty:
                continue
            if p.get("changeDate", "") < od_dnia:
                continue
            szczegoly = pobierz(f"sejm/{KADENCJA}/processes/{p['number']}")
            if szczegoly.get("ELI"):
                continue  # już ogłoszona - jest na liście aktów
            etapy = [e for e in szczegoly.get("stages", []) if e.get("date")]
            ostatni = etapy[-1] if etapy else {}
            projekty[p["number"]] = {
                "id": f"druk-{p['number']}", "tytul": p["title"], "etap": ostatni.get("stageName", ""), "data": ostatni.get("date", ""),
                "link": f"https://www.sejm.gov.pl/sejm10.nsf/PrzebiegProc.xsp?nr={p['number']}",
            }
    return sorted(projekty.values(), key=lambda p: p["data"], reverse=True)


def main():
    od_dnia = (date.today() - timedelta(days=DNI_WSTECZ)).isoformat()
    akty = json.loads((KATALOG / "akty.json").read_text(encoding="utf-8"))
    stare = json.loads(PLIK.read_text(encoding="utf-8")) if PLIK.exists() else {}

    # Błąd API kończy skrypt bez zapisu - lepiej wczorajsza lista niż niepełna
    zmiany = zbierz_akty(akty, od_dnia)
    zbierz_nowe(zmiany, od_dnia)
    projekty = zbierz_projekty(od_dnia)

    # Wyjaśnienia i dzień wykrycia zostają z poprzedniego pliku
    for nowe, dawne in ((zmiany.values(), stare.get("zmiany", [])), (projekty, stare.get("projekty", []))):
        poprzednie = {z["id"]: z for z in dawne}
        for z in nowe:
            s = poprzednie.get(z["id"], {})
            z["wykryto"] = s.get("wykryto", date.today().isoformat())
            z.update({k: s[k] for k in POLA_OPISU if k in s})

    wynik = {
        "sprawdzono": date.today().isoformat(), "ile_aktow": len(akty),
        "zmiany": sorted(zmiany.values(), key=lambda z: z["data"], reverse=True), "projekty": projekty,
    }
    PLIK.write_text(json.dumps(wynik, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Akty: {len(akty)}, zmiany: {len(zmiany)}, projekty: {len(projekty)}")


if __name__ == "__main__":
    sys.exit(main())
