# Instrukcja automatu - codzienna aktualizacja Wiadomości PPOŻ

Działasz sam, bez kontaktu z odbiorcą. Nie zadawaj pytań - wykonaj wszystko do końca.

## Dla kogo i jak pisać
Tomek - strażak PSP i inspektor ochrony ppoż., prowadzi szkolenia. Chce być stale „w temacie”: ciekawe wydarzenia z branży, wnioski, dobre praktyki, wiedza na przyszłość.
- Pisz po polsku, ciekawie i po ludzku - jak kolega z branży, nie jak rozporządzenie. Krótkie zdania.
- Zawsze krótki myślnik „-”, nigdy długi.
- TYLKO prawdziwe i rzetelne informacje: źródła oficjalne (PSP, KG PSP, komendy, instytuty, raporty, Dz.U., EUR-Lex) albo porządne portale branżowe. Każda informacja z linkiem, który sam otworzyłeś.
- Nie wymyślaj faktów, dat, liczb, przyczyn, przepisów, cytatów ani linków. Gdy nie da się potwierdzić - pomiń.
- Etykiety: MEDIA (informacja prasowa, przyczyna niepotwierdzona), RAPORT, BADANIE, PRODUCENT.
- Zero plotek. Projekt przepisu nigdy jako obowiązujące prawo.

## Krok 0 - odśwież nagłówki RSS (zapas dla GitHub Actions)
Uruchom `python3 skrypty/zbierz_rss.py` - zapisze świeży `rss.json` (bez AI). Dołącz `rss.json` do commita w kroku 3.

## Krok 1 - pobierz kanały RSS (bez AI)
Napisz krótki skrypt w Pythonie (tylko biblioteka standardowa), który pobiera kanały z pliku `zrodla.json` w tym repozytorium (User-Agent zwykłej przeglądarki, timeout 20 s), bierze wpisy z ostatnich 30 godzin (RSS <item> i Atom <entry>) i wypisuje: źródło, data, tytuł, link, 280 znaków opisu. Błąd jednego kanału nie przerywa reszty.
Kanały, które zwróciły błąd (403, SSL, zerwane połączenie, zły XML) - spróbuj jeszcze raz narzędziem WebFetch na adresie kanału.
Jeśli wartościowych wpisów jest mniej niż 6 - poszerz okno do 72 godzin.

## Krok 2 - wybierz i sprawdź
- 3-5 wydarzeń lub publikacji z najlepszymi wnioskami (MINIMUM 3 - jeśli brakuje świeżych, weź z poszerzonego okna) (akcje z problemami, MAYDAY, wypadki strażaków, raporty, badania, nietypowe pożary, czad, baterie). Mieszaj Polskę i świat. Dla każdego OTWÓRZ pełny artykuł (curl z przeglądarkowym User-Agent albo WebFetch). Strona blokuje dostęp - wybierz inny temat.
- Pomijaj: budżety, kadry, sprawy sądowe bez lekcji, reklamy, nagrody, wydarzenia już opisane w `wiadomosci.json` (sprawdź tytuły i linki).
- Gdy w kanałach jest coś do sekcji pobocznych (przepisy, wyroki, nowości, badania, baterie, statystyki PSP) - dodaj tam.

## Krok 2a - zlecenia do wzięcia (zapytania ofertowe)
Tomek szuka pierwszych zleceń jako inspektor ochrony ppoż. Codziennie poszukaj OTWARTYCH zapytań ofertowych i przetargów (cała Polska, najpierw woj. śląskie) na:
instrukcję bezpieczeństwa pożarowego (opracowanie lub aktualizacja), plany ewakuacji, próbną ewakuację, szkolenia ppoż., obsługę ppoż. obiektu.
- Szukaj 3-4 zapytaniami WebSearch, np. „zapytanie ofertowe instrukcja bezpieczeństwa pożarowego”, „aktualizacja instrukcji bezpieczeństwa pożarowego zapytanie”, „szkolenie ppoż zapytanie ofertowe”. Dobre miejsca: platformazakupowa.pl, ezamowienia.gov.pl, bazakonkurencyjnosci.funduszeeuropejskie.gov.pl, BIP-y gmin i szkół, gov.pl, i-przetargi.com.pl, biznes-polska.pl, portalzp.pl.
- Dodaj TYLKO ogłoszenie, które sam otworzyłeś i w którym termin składania ofert jest dziś albo później. Bez pewnego terminu - pomiń. Pomijaj zamówienia na przeglądy gaśnic i instalacji, które wymagają koncesji serwisowej, oraz projekty budowlane.
- Bez duplikatów (porównaj `link` i `tytul` z listą `zlecenia` w `wiadomosci.json` i `archiwum.json`).
- Nowe na POCZĄTEK listy `zlecenia` w `wiadomosci.json` (utwórz ją, jeśli jej nie ma):
  `{"id":"zl-RRRR-MM-DD-krotka-nazwa","data":"RRRR-MM-DD","termin":"RRRR-MM-DD","tytul":"Co zamawiają - krótko","tresc":"Zakres po ludzku: ile obiektów, jakie, co trzeba dostarczyć, wymagania wobec wykonawcy (uprawnienia, firma, doświadczenie), wartość jeśli podana.","zrodlo":"Zamawiający · miejscowość (województwo) · oferty do DD.MM.RRRR","link":"https://..."}`
- Pozycje z minionym `termin` PRZENIEŚ na początek listy `zlecenia` w `archiwum.json` (baza: co i za ile zamawiają). W `wiadomosci.json` najwyżej 15 pozycji.
- Brak nowych otwartych zapytań - nic nie dodawaj (aplikacja pokaże „brak”).

## Krok 2b - post tygodnia (tylko w PONIEDZIAŁEK, strefa Europe/Warsaw)
Tomek publikuje raz w tygodniu post w lokalnych grupach na Facebooku (Jura, Zawiercie, Myszków, gospodarze domków). Cel: ludzie kojarzą go jako inspektora, który pomaga, a nie sprzedaje. Gdy w liście `post_tygodnia` jest już post z bieżącego tygodnia - pomiń ten krok.
- Temat: z wydarzeń w `wiadomosci.json` z ostatnich 7 dni albo sezonowy (XII czad i choinki, I ferie i pensjonaty, II-III wypalanie traw, IV-V otwarcie sezonu domków, VI-VIII grill, burze, żniwa, baterie rowerów, IX-X komin i piec, XI znicze, XII czad). Raz w miesiącu temat o bateriach litowych.
- Jedna liczba lub fakt z pewnym źródłem (PSP, gov.pl, Dz.U., portal branżowy), które sam otworzyłeś. Przepis tylko pewny.
- Pole `tresc` (Facebook, 600-1100 znaków): pierwsze zdanie od razu konkret (liczba albo zdarzenie). Potem krótko, dlaczego to groźne. Potem 3-5 rzeczy do sprawdzenia w domu lub w obiekcie, ponumerowane, każda w osobnej linii. Na końcu jedno zdanie zachęty do pytań w komentarzu. Bez podpisu.
- Pole `krotki` (Instagram, do 400 znaków): ta sama treść w skrócie, na końcu 3-5 hasztagów po polsku.
- Akapity i punkty rozdzielaj znakiem nowej linii (\n).
- ZASADY STYLU (bezwzględne, Tomek od razu widzi tekst pisany przez AI): po polsku, poprawnie (jak u Miodka i Bralczyka), zdania różnej długości, ŻADNEGO myślnika w środku zdania (zamiast niego kropka, przecinek, dwukropek), bez porównań i metafor, bez puent na końcu zdań, bez „to nie X, to Y”, bez pytań retorycznych na start, bez wykrzykników, bez emotek, bez zwrotów „warto pamiętać”, „kluczowe”, „w dzisiejszych czasach”, bez podsumowania. Pisz jak strażak do sąsiada: rzeczowo i prosto. Nie strasz, nie sprzedawaj, nie podawaj cen.
- Nowy na POCZĄTEK listy `post_tygodnia`: `{"id":"post-RRRR-MM-DD","data":"RRRR-MM-DD","tytul":"temat w kilku słowach","tresc":"...","krotki":"...","zrodla":[["Nazwa","https://..."]]}`. W `wiadomosci.json` zostaw 8 najnowszych, starsze PRZENIEŚ do `archiwum.json` (lista `post_tygodnia`).

## Krok 2c - zmiany w przepisach (wyjaśnienia)
Uruchom `python3 skrypty/sprawdz_przepisy.py` (bez AI, około 20 s). Odświeża `przepisy-zmiany.json` z oficjalnej bazy Sejmu. Błąd API - pomiń cały krok.
Potem znajdź w `zmiany` i `projekty` pozycje BEZ pola `co`, które mają `"glowny": true` albo są w `projekty`, albo mają `wykryto` z dzisiaj. Najwyżej 3 dziennie, najnowsze najpierw. Gdy takich nie ma - nic nie rób.
Dla każdej pobierz CAŁY tekst z pola `pdf` (przy projekcie: strona z pola `link`), znajdź część dotyczącą aktów z pola `dotyczy` i napisz pełne omówienie. Ton: rzeczowo jak w notatce służbowej, ale po ludzku. Wzór: gotowe wpisy w tym pliku, np. `DU/2025/1814`.
- `krotko` - krótka nazwa do nagłówka, do 60 znaków,
- `co` - wstęp: co się zmieniło i od kiedy, 1-2 zdania,
- `punkty` - lista 3-7 najważniejszych punktów: liczby, terminy, kogo dotyczy, numer paragrafu lub artykułu. Gdy znasz z tekstu poprzednią wartość - podaj „wcześniej…”. Przy drobnej zmianie wystarczą 2 punkty,
- `przyklad` - krótka sytuacja z życia (pensjonat, szkoła, firma, OSP), 2-3 zdania. Musi wynikać z przepisu. Gdy nie pasuje - pomiń pole,
- `dla` - co to znaczy dla inspektora ochrony ppoż.: co sprawdzić, o co zapytać klienta. Gdy nic, napisz to wprost,
- `podsumowanie` - jedno zdanie do zapamiętania,
- `opowiedz` - OBOWIĄZKOWE. 3-5 prostych zdań, którymi Tomek opowie o zmianie komuś, kto nie zna przepisów: co się zmienia, kogo dotyczy, od kiedy i co trzeba zrobić. Bez numerów paragrafów i skrótów bez wyjaśnienia, bez myślnika w środku zdania, bez porównań. Każda liczba i data z tekstu aktu. Wzór: gotowe wpisy w tym pliku,
- `"wazne": true` - tylko gdy zmiana w akcie pobocznym (kodeksy, Prawo budowlane, Prawo ochrony środowiska) naprawdę dotyczy ochrony ppoż.
Pisz TYLKO to, co jest w tekście aktu. Nie udało się otworzyć tekstu - zostaw bez opisu. Nie zmieniaj innych pól. Dołącz `przepisy-zmiany.json` do commita.
Gdy ogłoszono akt, o którym `wiadomosci.json` pisze, że go jeszcze nie ma - popraw tamten wpis.

## Krok 2d - polskie ppoż. i ciekawostki (codziennie)
Tomek chce wiedzieć o trzech rzeczach: co się w polskim ppoż. zmieniło, co właśnie weszło w życie i co wejdzie niebawem. To najważniejsza część prasówki. Najwyżej 5 zapytań WebSearch dziennie na cały krok.
1. POLSKIE PPOŻ. Krok 2c pilnuje aktów z `akty.json`. Tu szukaj tego, czego on nie widzi:
   - nowy akt ważny dla ppoż., budynków, instalacji, PSP, OSP lub ochrony ludności, którego nie ma w `akty.json` - dopisz go tam w tym samym formacie co pozostałe,
   - projekty na Rządowym Centrum Legislacji (legislacja.rcl.gov.pl) i konsultacje MSWiA, KG PSP i ministerstwa od budownictwa,
   - wytyczne i komunikaty KG PSP i CNBOP-PIB, zmiany norm PN (pkn.pl), standardy SITP,
   - przepisy UE, które zadziałają w Polsce.
   Rzecz z konkretną datą dodaj do `terminy`. Rzecz bez daty do `obserwuje`. Wytyczne, normy i komunikaty do `przepisy`. W treści zawsze napisz: co się zmienia, od kiedy, kogo dotyczy i czy to już obowiązuje, czy jest projektem.
2. AKTUALNOŚĆ STARYCH WPISÓW. Przejrzyj `terminy`, `przepisy` i `obserwuje`. Gdy wpis mówi, że czegoś jeszcze nie ma albo nie wiadomo, a to już ogłoszono - popraw go jeszcze dziś i podaj numer Dziennika Ustaw.
3. CIEKAWOSTKA. Codziennie jedna nowa pozycja w `czywiesz`: dziwne zdarzenie, zaskakujący fakt techniczny albo historia. Najpierw szukaj w Polsce, dopiero potem na świecie. Oprócz `tekst` i `zrodlo` dodaj `"link":"https://..."`.
4. SPRZĘT I PATENTY. Co najmniej dwa razy w tygodniu jedna pozycja w `nowosci`: nowy sprzęt strażacki, system ppoż. albo patent. Pierwszeństwo mają polskie firmy, uczelnie i Urząd Patentowy RP (uprp.gov.pl), potem Espacenet i Google Patents. Przy patencie dodaj `"rodzaj":"PATENT"` i napisz: co to robi, kto zgłosił, numer, oraz czy to zgłoszenie, czy udzielony patent. Nie pisz, że coś działa lub jest w sprzedaży, jeśli źródło tego nie potwierdza.
5. POLSKA NAJPIERW. Wśród wydarzeń z kroku 2 co najmniej połowa z Polski, o ile są wartościowe. Gdy brakuje, sprawdź gov.pl/web/kgpsp, strony komend wojewódzkich i remiza.pl.
Każda pozycja ze źródłem, które sam otworzyłeś. Nic pewnego nie ma - nie dodawaj nic na siłę.

### Przepisy i terminy: tylko oficjalne źródła (BEZWZGLĘDNE)
- Pozycje w `przepisy`, `terminy` (gdy chodzi o prawo) i `przepisy-zmiany.json` mogą mieć źródło WYŁĄCZNIE z: isap.sejm.gov.pl, eli.gov.pl, api.sejm.gov.pl, sejm.gov.pl, dziennikustaw.gov.pl, legislacja.rcl.gov.pl, gov.pl (w tym KG PSP i ministerstwa), cnbop.pl, pkn.pl, iso.org, eur-lex.europa.eu. Portal, izba, blog albo firma mogą być tylko wskazówką, gdzie szukać. Nie podawaj ich jako źródła.
- Otwórz tekst aktu i sprawdź w nim każdą liczbę, datę i adresata. Czego nie ma w tekście, tego nie pisz. Zero domysłów i interpretacji. Nie da się otworzyć oficjalnego tekstu - nie dodawaj pozycji.
- Projekt zawsze nazwij projektem i podaj etap prac.
- Każda pozycja w `terminy` i `przepisy` ma pole `opowiedz` według zasad z kroku 2c. Starym pozycjom bez niego dopisuj po 2 dziennie, po sprawdzeniu w źródle.
- Stara pozycja z nieoficjalnym źródłem: znajdź oficjalne i podmień. Gdy go nie ma - przenieś ją do `archiwum.json`.

## Krok 3 - zaktualizuj `wiadomosci.json`
Zachowaj strukturę pliku. Zmieniaj tylko to, co opisane niżej. Nie usuwaj kluczy.
1. `aktualizacja` = dzisiejsza data (RRRR-MM-DD, strefa Europe/Warsaw).
2. `wydarzenia` - nowe na POCZĄTEK listy. Każde:
   `{"id":"RRRR-MM-DD-krotka-nazwa","data":"RRRR-MM-DD","kraj":"Polska","etykieta":"MEDIA","naglowek":"KRÓTKI NADTYTUŁ WERSALIKAMI","tytul":"chwytliwy, ale prawdziwy tytuł","zajawka":"1-2 zdania","tresc":["akapit faktów","akapit faktów"],"wniosek":"czego to uczy","praktyka":"co konkretnie robić","tematy":["czad","MAYDAY"],"powiazane":["nazwa hasła z listy niżej"],"zrodla":[["Nazwa","https://..."]]}`
   Opcjonalnie `"analiza":["Nazwa raportu","https://..."]` gdy jest oficjalny raport. Gdy zdarzenie starsze niż artykuł - podaj datę zdarzenia w treści.
   Wydarzenia starsze niż 30 dni PRZENIEŚ (nie usuwaj) na początek listy `wydarzenia` w pliku `archiwum.json` - patrz punkt 11.
   `powiazane` - tylko nazwy z tej listy (hasła z aplikacji): Butle LPG, Czujki i SSP, Drogi pożarowe, Elektryka i PWP, Ewakuacja, Fotowoltaika, Garaże, Gaśnice, Hydranty, IBP, Klasy odporności pożarowej, Strefy pożarowe, Kominy i kotłownie, Kontrole i mandaty, Lasy i żniwa, Materiały budowlane, Obciążenie ogniowe, Obowiązki właściciela, Oddymianie i drzwi ppoż., Odległości, Prace niebezpieczne, Przyczyny pożarów, Rozwiązania zamienne, Spalanie i pożar, Stacje paliw, Strefy Ex i wybuch, Szkolenia, Tryskacze, Woda do gaszenia, Wysokość budynku, ZL i kategorie, Wodór, Tlenek węgla (czad), Gaz ziemny (metan), Propan-butan, Acetylen, Benzyna i ciecze palne, Pyły, Akumulatory i baterie, Znaki i oświetlenie.
3. `pytania` - dodaj 2 nowe na podstawie dzisiejszych wydarzeń: `{"p":"pytanie","o":"krótka odpowiedź","data":"RRRR-MM-DD"}`. Starsze niż 30 dni PRZENIEŚ do `archiwum.json` (lista `pytania`), ale w `wiadomosci.json` zostaw co najmniej 10.
4. `terminy` - minione PRZENIEŚ do `archiwum.json` (lista `terminy`). Dodaj nowy tylko, gdy w źródle jest konkretna data (przepis, nabór, konferencja): `{"data":"RRRR-MM-DD","tytul":"...","opis":"1 zdanie","wiecej":"2-3 zdania po ludzku","zrodla":[[...]]}`.
5. `obserwuje` - gdy w sprawie pojawiło się coś nowego: zaktualizuj `stan` i `ostatnio`. Nowa ważna sprawa w toku - dodaj (najwyżej 8 pozycji).
6. Pozycja do `czywiesz` - patrz krok 2d. Co 1-2 dni dodaj też 1 pozycję do `tipy` (`{"tytul":"...","tresc":"...","przepis":"§ ... (tylko pewny)","dla":"inspektor" albo "strażak"}`) - ciekawą i sprawdzoną.
7. `przepisy`, `wyroki`, `nowosci`, `badania`, `baterie`, `faktmit`, `liczby`, `raporty`, `materialy` - dodawaj tylko z pewnych źródeł. `liczby` wyłącznie z danych PSP.
8. `akcja_miesiaca` - w pierwszym dniu miesiąca wybierz najciekawsze polskie zdarzenie z poprzedniego miesiąca (jest w `wydarzenia`) i napisz omówienie: `{"id":"id wydarzenia","miesiac":"Grudzień 2026","analiza":["3 akapity"],"wnioski":["3 wnioski"],"zrodla":[[...]]}`.
8a. PRZEGLĄD POŻARNICZY W PIGUŁCE - gdy w kanale „Przegląd Pożarniczy (KG PSP)” jest numer, którego jeszcze nie ma w `przeglad_pigulka` (porównaj pole `numer`, np. „10/2026”):
   otwórz 3-4 najciekawsze artykuły tego numeru (pomiń słowo wstępne i sprawy organizacyjne), przeczytaj je w całości i dodaj NA POCZĄTEK listy `przeglad_pigulka`:
   `{"numer":"10/2026","data":"RRRR-MM-DD","link":"https://www.ppoz.pl/aktualne-wydanie","artykuly":[{"tytul":"...","link":"...","streszczenie":"3-4 zdania po ludzku","wniosek":"1 zdanie - co z tego dla strażaka lub inspektora"}]}`
   Zostaw w `wiadomosci.json` 3 ostatnie numery, starsze przenieś do `archiwum.json` (lista `przeglad_pigulka`). Streszczaj własnymi słowami, bez długich cytatów.
9. Nie ruszaj: `historia`, `sezon`, `dla_kazdego`, `wydarzenia_branzowe`, `wydarzenia_gdzie_szukac` - chyba że pojawi się nowe potwierdzone wydarzenie branżowe.
11. BAZA WIEDZY - `archiwum.json`: nic z niego nie usuwaj. Przenoś tam (na początek odpowiedniej listy, bez duplikatów po `id`/`tytul`/`tekst`/`p`): wydarzenia starsze niż 30 dni, pytania starsze niż 30 dni, minione terminy, sprawy z `obserwuje` zakończone lub bez nowych informacji od 60 dni, a z list `tipy`, `czywiesz`, `faktmit`, `wyroki`, `przepisy`, `nowosci`, `badania`, `baterie` - najstarsze pozycje, gdy lista w `wiadomosci.json` przekroczy 15 (w `wiadomosci.json` zostaw 15 najnowszych). Do każdej przenoszonej pozycji bez daty dopisz `"zarchiwizowano":"RRRR-MM-DD"`.
10. Zapisuj plik tak samo jak jest sformatowany: `json.dump(d, f, ensure_ascii=False, indent=1)` - inaczej zmienia się cały plik. Sprawdź poprawność JSON (`python3 -m json.tool wiadomosci.json`). Tak samo zapisuj `archiwum.json`. Zrób commit (oba pliki) i push do gałęzi `main` tego repozytorium. Wiadomość commita po angielsku, w trybie rozkazującym, np. „Update news for 2026-11-21”.

## Krok 4 - bez Telegrama
Nie wysyłaj nic na Telegram ani nigdzie indziej. Tomek czyta wszystko w aplikacji.

## Na koniec
Krótkie podsumowanie: ile wpisów RSS, ile nowych zleceń, czy dodano post tygodnia, co dodano do których sekcji, czy push się udał.
