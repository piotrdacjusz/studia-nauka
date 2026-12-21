"""Technologia informatyczna (ULT, sem. 1) — treść 10 lekcji.

Zajęcia: 18.10 (prezentacje), 8.11 (etyka w sieci, prawo autorskie), 22.11 (bezpieczeństwo, RODO, AI).
Lekcje o narzędziach mają ćwiczenia na komputerze z oczekiwanym wynikiem, lekcje teoretyczne — test ABCD
(zaliczenie to test na Teamsie). Kroki: (podpis, html); <i class="n">…</i> = to, co doszło w kroku.
Wycinki: klucz do wideo.json (Drive); YouTube: yt_dane w lekcji.
"""

META = dict(slug="ti", nazwa="Technologie informacyjne", opis="semestr 1 · zaliczenie: test 25–30 pytań na Teamsie",
            stopka="Zaliczenie: test 25–30 pytań na Teamsie, styczeń 2027 — dokładna data nie padła. Prowadzący: „przeważnie robię jakiś tam test 25–30 pytań na Teamsie”, raczej wiedza praktyczna niż techniczna (22.11, 01:22:12). Przepisanie przedmiotu możliwe: w styczniu mail ze zdjęciem suplementu, imieniem i nazwiskiem.")

ABCD = lambda q, a, b, c, d: f"{q}<br>A) {a}<br>B) {b}<br>C) {c}<br>D) {d}"
WZ = lambda s: f'<p class="wz">{s}</p>'

NARZ = dict(zadania_naglowek="Ćwiczenia na komputerze",
            zadania_opis="Zrób na komputerze (albo telefonie), potem porównaj z oczekiwanym wynikiem.")
TEST = dict(zadania_naglowek="Test ABCD — jak na Teamsie",
            zadania_opis="Wybierz odpowiedź w głowie, potem odsłoń. Zaliczenie to 25–30 takich pytań.")
CASE = dict(kroki_naglowek="Case krok po kroku", bledy_naglowek="Typowe wpadki")

LEKCJE = [
dict(
 id="t1", tytul="Slajd, który działa — zasady projektowania",
 zajecia="zajęcia 18.10",
 problem="Masz pokazać inwestorowi albo prowadzącemu projekt na slajdach. Ludzie oceniają design w <b>około 3 sekundy</b> — przeładowany slajd przegrywa, zanim zaczniesz mówić. Prowadzący sprowadził to do czterech zasad.",
 egzamin="Na koniec zajęć prowadzący wymienił rzeczy, które „mają wam utkwić”: przejrzystość i prostota („mniej to więcej”), design dobry od razu, autentyczność, dużo ćwiczyć, „narzędzie to tylko narzędzie” (18.10, 00:52:53).",
 teoria="""<p><b>Profesjonalna prezentacja</b> = treść + wizualizacja + komunikacja. Bez „wodotrysków” — ma dotrzeć do odbiorcy.</p>
<p><b>1. Prostota.</b> Jedna idea na slajd. Najwyżej 4–5 punktów; przy 8–10 dzielisz na dwa slajdy. Tekst główny minimum 24 pkt. Białe miejsca — slajd ma „oddychać”. Animacja tylko wtedy, gdy ma cel.<br>
<b>2. Spójność.</b> Jeden szablon, 2–3 kolory i neutralne tło, najwyżej 2 fonty (nagłówki + treść). Elementy wyrównane, porządek od lewej do prawej i z góry na dół.<br>
<b>3. Kontrast i hierarchia.</b> Jasny tekst na ciemnym tle albo odwrotnie; szary na szarym odpada. Ważne większe, mniej ważne mniejsze. Test: czy da się przeczytać z 3–4 m albo na rzutniku.<br>
<b>4. Obraz zamiast tekstu.</b> Zdjęcia dobrej jakości (Pixabay, Pexels, Unsplash — sprawdź licencję), wykres zamiast zdania „sprzedaż wzrosła o 30%”, ikony tak, cliparty nie.</p>""",
 zapamietaj="<ul><li>1 slajd = 1 idea, max 4–5 punktów</li><li>czcionka główna ≥ 24 pkt</li><li>2–3 kolory, max 2 fonty, jeden szablon</li><li>test czytelności z 3–4 m</li><li>4 zdjęcia etapów zamiast listy „fundamenty, ściany, dach, wykończenie”</li></ul>",
 przyklad="Popraw slajd „Etapy budowy domu”: 9 punktów tekstu, Comic Sans i Arial naprzemiennie, szary tekst na beżowym tle, 18 pkt.",
 kroki=[
  ("<b>Krok 1. Prostota.</b> 9 punktów to za dużo — dzielisz albo zamieniasz na obraz.", WZ('9 punktów → <i class="n">2 slajdy po 4–5</i>')),
  ("<b>Krok 2. Obraz zamiast tekstu</b> (przykład prowadzącego).", WZ('lista słów → <i class="n">4 zdjęcia: fundamenty · ściany · dach · wykończenie</i>')),
  ("<b>Krok 3. Spójność.</b> Dwa przypadkowe fonty zastępujesz parą z szablonu.", WZ('Comic Sans + Arial → <i class="n">1 font nagłówków + 1 font treści</i>')),
  ("<b>Krok 4. Kontrast.</b>", WZ('szary na beżowym → <i class="n">ciemny tekst na jasnym tle (albo odwrotnie)</i>')),
  ("<b>Krok 5. Rozmiar i test.</b>", WZ('18 pkt → <i class="n">≥ 24 pkt</i>, sprawdzone z 3–4 m')),
 ],
 bledy=["Czytanie slajdu słowo w słowo — skoro wszystko jest na slajdzie, slajd jest przeładowany.",
        "Każdy slajd w innym stylu — prezentacja wygląda na „posklejaną”.",
        "Animacje „bo są” — prowadzący: bez celu wyglądają niepoważnie.",
        "Zdjęcie z Google Grafiki bez sprawdzenia licencji."],
 pytania=[("Ile punktów maksymalnie na slajdzie i co robisz, gdy masz 9?", "4–5. Przy 8–10 dzielisz na dwa slajdy (np. „zasada 1a”, „zasada 1b”)."),
          ("Jaki minimalny rozmiar tekstu głównego podał prowadzący?", "24 pkt."),
          ("Jak sprawdzić czytelność przed wystąpieniem?", "Obejrzeć slajd z 3–4 m albo bezpośrednio na rzutniku.")],
 zadania=[("W PowerPoincie (albo Canvie) zrób slajd tytułowy o betonie według przykładu z zajęć.", "Na slajdzie jedno duże słowo <b>BETON</b>, nic więcej; właściwości betonu idą na kolejne slajdy. Tło neutralne, kontrast wyraźny."),
          ("Weź dowolną swoją starą prezentację. Policz na każdym slajdzie punkty i fonty.", "Każdy slajd: ≤ 5 punktów, ≤ 2 fonty w całej prezentacji. Slajdy z większą liczbą punktów — podzielone na dwa."),
          ("Ustaw w PowerPoincie jeden motyw dla całej prezentacji: Projektowanie → wybierz motyw → zastosuj do wszystkich slajdów.", "Wszystkie slajdy mają ten sam układ, kolory i fonty; zmiana motywu zmienia je naraz."),
          ("Wyszukaj na Pixabay albo Pexels zdjęcie „beton” i sprawdź licencję pod zdjęciem.", "Zdjęcie pobrane w dobrej rozdzielczości; wiesz, czy trzeba podpisać źródło — jeśli tak, dopisujesz je na slajdzie albo na końcu.")],
 **NARZ,
 wideo="ti-t1", yt_dane={"yt_id": "UkCox-_iIsM", "start_s": 0, "tytul": "Jak robić lepsze prezentacje PowerPoint #1 | Motyw, ładne tło, czcionki", "kanal": "Infast"}),

dict(
 id="t2", tytul="PowerPoint, Prezi, Canva — co do czego",
 zajecia="zajęcia 18.10",
 problem="Trzy narzędzia, trzy zastosowania. Prowadzący porównał zalety i wady, pokazał każde na żywo i polecił samemu je obejrzeć (zalecenie, nie wymóg).",
 egzamin="„Fajnie by było, jakbyście sobie zobaczyli przynajmniej te narzędzia” (18.10, 00:54:51). Ćwiczeń z tych zajęć prowadzący nie będzie wymagał.",
 teoria="""<p><b>PowerPoint</b> — standard, otworzy się wszędzie; gotowe szablony, animacje przejść. Wady: łatwo przeładować tekstem, wymaga licencji (pakiet Office). Do: biznes, raporty, uczelnia.</p>
<p><b>Prezi</b> — jedna wielka „mapa”, po której kamera najeżdża i przybliża (zoom i panning); styl bardziej opowiadający. Wady: wyższa krzywa uczenia niż PowerPoint, wymaga internetu, nie każdy lubi dynamiczne przybliżenia. W darmowej wersji prezentacja musi być <b>publiczna</b>. Do: storytelling, konferencje.</p>
<p><b>Canva</b> — przeciągnij i upuść (drag and drop), darmowa wersja, mnóstwo szablonów (także „construction”), funkcja AI, eksport do <b>PPTX</b>. Wady: słabsze animacje, wymaga internetu. Do: media społecznościowe, szybkie i ładne materiały.</p>""",
 zapamietaj="<ul><li>PowerPoint — biznes, raporty, uczelnia; licencja</li><li>Prezi — storytelling, zoom; darmowa = publiczna</li><li>Canva — social media; drag and drop; eksport do PPTX</li><li>„narzędzie to tylko narzędzie — najważniejsza jest komunikacja”</li></ul>",
 przyklad="Prezentujesz inwestorowi etapy remontu kamienicy na laptopie w jego biurze, bez pewnego internetu. Które narzędzie?",
 kroki=[
  ("<b>Krok 1. Warunek techniczny.</b> Prezi i Canva wymagają internetu.", WZ('brak pewnego Wi-Fi → <i class="n">plik lokalny</i>')),
  ("<b>Krok 2. Odbiorca.</b> Inwestor = sytuacja biznesowa.", WZ('biznes, raport → <i class="n">PowerPoint</i>')),
  ("<b>Krok 3. Jeśli projektujesz w Canvie</b> — eksportujesz.", WZ('Canva → Udostępnij → Pobierz → <i class="n">PPTX</i> → otwierasz w PowerPoincie')),
  ("<b>Odpowiedź.</b>", WZ('<i class="n">PowerPoint (albo Canva wyeksportowana do PPTX), plik na pendrivie i laptopie</i>')),
 ],
 bledy=["Prezi w darmowej wersji z poufnym projektem klienta — prezentacja będzie publiczna.",
        "Prezentacja w Canvie lub Prezi bez internetu na sali.",
        "Wybór narzędzia „bo ładniejsze” zamiast pod odbiorcę i sytuację."],
 pytania=[("Którą wadę PowerPointa wymienił prowadzący?", "Wymaga licencji (pakiet Office) i kusi przeładowaniem tekstu."),
          ("Jaki warunek ma darmowa wersja Prezi?", "Prezentacja musi być publiczna."),
          ("Do jakiego formatu Canva eksportuje prezentację dla PowerPointa?", "PPTX.")],
 zadania=[("Canva: wpisz w szablonach „construction”, wybierz szablon prezentacji, podmień tytuł na „Remont łazienki — etapy” i wyeksportuj: Udostępnij → Pobierz → PowerPoint (PPTX).", "Plik .pptx na dysku; po otwarciu w PowerPoincie układ i teksty są zachowane (część efektów Canvy może się uprościć)."),
          ("Prezi: załóż darmowe konto, Create → wybierz szablon, zmień kolor motywu.", "Prezentacja z efektem przybliżania między elementami; przy zapisie widzisz informację, że w darmowej wersji jest publiczna."),
          ("PowerPoint: dodaj przejście między dwoma slajdami (karta Przejścia) i odpal pokaz F5.", "Przejście działa po kliknięciu; jedno spokojne przejście dla całej prezentacji, nie inne na każdym slajdzie."),
          ("Zrób w dowolnym narzędziu 3 slajdy o jednym materiale budowlanym i zapisz jako PDF.", "PDF otwiera się na każdym komputerze bez programu do prezentacji — to Twoja kopia awaryjna.")],
 **NARZ,
 wideo="ti-t2"),

dict(
 id="t3", tytul="Wystąpienie: przygotowanie, głos, publiczność",
 zajecia="zajęcia 18.10",
 problem="Slajdy to połowa roboty. Druga połowa to Ty: komu mówisz, jak szybko, czy czytasz ze slajdów, jak angażujesz salę. Prowadzący: „najważniejsza jest komunikacja”.",
 egzamin="Z listy rzeczy, które „mają utkwić”: autentyczność i zaangażowanie, dużo ćwiczyć (18.10, 00:53:33).",
 teoria="""<p><b>Przygotowanie.</b> Poznaj odbiorców — projekt dla inwestora pokazujesz inaczej niż kolegom ze studiów. Struktura: wstęp — rozwinięcie — podsumowanie. Przećwicz 2–3 razy na głos. Nie czytaj slajdów — trzymasz się punktów. Sprawdź sprzęt. Przygotuj się na pytania.</p>
<p><b>Ciało i głos.</b> Kontakt wzrokowy buduje zaufanie. Ręce podkreślają punkty. Postawa — ruszasz się, ale nie chodzisz „jak lew w klatce”. Zmieniaj ton. Tempo ok. <b>120–150 słów na minutę</b>, pauza po kluczowym punkcie, wolniej na szczegółach. Pilnuj czasu: masz 90 minut — planuj 70.</p>
<p><b>Publiczność.</b> Pytania otwarte („co o tym myślicie?”, „kto już to widział?”) zamiast „czy wszyscy rozumieją?” — na to każdy odpowie „tak”. Dyskusja, quiz, przykład z życia („budynek za oknem jest zrobiony w tej technologii”), widać, że lubisz temat.</p>""",
 zapamietaj="<ul><li>tempo 120–150 słów/min</li><li>ćwicz 2–3 razy na głos</li><li>pytanie otwarte, nie „czy rozumiecie?”</li><li>90 min sali → 70 min mówienia</li><li>błędy: czytanie slajdów, przeładowanie, animacje bez celu, brak ćwiczenia</li></ul>",
 przyklad="Za tydzień 10 minut o technologii ścian z keramzytobetonu dla grupy na ćwiczeniach. Plan przygotowania.",
 kroki=[
  ("<b>Krok 1. Odbiorca.</b>", WZ('koledzy ze studiów → <i class="n">mniej sprzedaży, więcej „jak to się robi”</i>')),
  ("<b>Krok 2. Struktura i czas.</b>", WZ('wstęp 1 min · rozwinięcie 7 min · podsumowanie 1 min · <i class="n">1 min zapasu</i>')),
  ("<b>Krok 3. Tempo.</b> 8–9 minut mówienia × 120–150 słów.", WZ('<i class="n">ok. 1000–1300 słów</i> — więcej się nie zmieści')),
  ("<b>Krok 4. Zaangażowanie.</b>", WZ('start pytaniem: <i class="n">„Kto widział taką ścianę na budowie?”</i> + zdjęcie z własnej roboty')),
  ("<b>Krok 5. Próba.</b>", WZ('<i class="n">2–3 próby na głos ze stoperem</i>, sprawdzony laptop i rzutnik')),
 ],
 bledy=["„Czy wszyscy rozumieją?” — cisza i fałszywe „tak”.",
        "Brak próby ze stoperem — kończysz w połowie materiału.",
        "Szybkie mówienie z nerwów; prowadzący sam przyznał, że na początku się spieszył."],
 pytania=[(ABCD("Jakie tempo mówienia podał prowadzący?", "60–80 słów/min", "120–150 słów/min", "200–250 słów/min", "300 słów/min"), "<b>B.</b> 120–150 słów na minutę."),
          (ABCD("Które pytanie do sali prowadzący uznał za złe?", "„Co o tym myślicie?”", "„Kto ma z tym doświadczenie?”", "„Czy wszyscy rozumieją?”", "„Kto już to widział?”"), "<b>C.</b> Na nie każdy odpowie „tak”."),
          ("Ile razy przećwiczyć wystąpienie?", "2–3 razy, na głos.")],
 zadania=[(ABCD("Co według prowadzącego jest jednym z najgorszych błędów?", "pauza po kluczowym punkcie", "czytanie tekstu ze slajdów", "pytanie otwarte do sali", "zmiana tonu głosu"), "<b>B.</b>"),
          (ABCD("Masz 90 minut na sali. Ile planujesz mówić?", "90 minut", "ok. 70 minut", "45 minut", "120 minut"), "<b>B.</b> „Masz 90 minut, mów 70”."),
          (ABCD("Prezentujesz projekt inwestorowi, a nie kolegom. Co się zmienia?", "nic, treść ta sama", "tylko kolory slajdów", "sposób prezentacji dopasowany do odbiorcy", "liczba slajdów musi się podwoić"), "<b>C.</b> „Poznać grupę odbiorców”."),
          ("Na komputerze: nagraj dyktafonem 1 minutę mówienia o swoim ostatnim remoncie, przepisz (albo wrzuć do transkrypcji) i policz słowa.", "Wynik 120–150 słów = dobre tempo. Powyżej 160 — zwolnij i dodaj pauzy.")],
 **TEST, **CASE,
 wideo="ti-t3", yt_dane={"yt_id": "PxAiCOLApg8", "start_s": 0, "tytul": "Jak przygotować porządną prezentację | Kammel Czanel #12", "kanal": "Tomasz Kammel"}),

dict(
 id="t4", tytul="Netykieta, fake newsy, weryfikacja informacji",
 zajecia="zajęcia 8.11",
 problem="Jako inżynier będziesz pisać do klientów, urzędów i wykonawców, a w sieci zostawiasz ślad. Prowadzący (audytor systemu zarządzania bezpieczeństwem informacji): zachowanie w sieci działa na Twój wizerunek i autorytet — także zawodowy.",
 egzamin="„Internet nie daje anonimowości. Ja to wielokrotnie podkreślam” (8.11, 00:01:54). Pigułka: nie powielać fake newsów — weryfikować źródło i szukać drugiego potwierdzenia.",
 teoria="""<p><b>Hejt i cyberbullying</b> — dokuczanie i poniżanie w sieci. Działa jak rozwieszanie plakatów na mieście: sprawca może odpowiadać prawnie. Anonimowość jest złudna.</p>
<p><b>Fake news.</b> Łańcuszek „uniwersytet zamyka wydział inżynierii” w kilka godzin dochodzi do tysięcy osób. Słowo pisane bierzemy za prawdziwsze, niż jest. <b>Misinformacja</b> — fałsz szerzony nieświadomie; <b>dezinformacja</b> — celowo. <b>Deepfake</b> — głos albo wideo zmanipulowane przez AI. Weryfikacja: „jacy naukowcy, z jakiej publikacji?” + drugie źródło (BBC, Reuters, Nature) + narzędzia: Fact Check Tool, Snopes, PolitiFact.</p>
<p><b>Netykieta.</b> Szacunek, bez Caps Locka (to krzyk), przeczytaj dwa razy przed wysłaniem, pisz konkretnie. Mail służbowy: powitanie, przedstawienie się, podpis z telefonem, odpowiedź w ciągu 24 h (komunikatory: kilka godzin).</p>
<p><b>Bezpieczna komunikacja.</b> Nie rozmawiasz z niezweryfikowanymi osobami. Hasła, numery kont i kart nie idą przez komunikatory. Plik z danymi szyfrujesz (7-Zip z hasłem), a <b>hasło wysyłasz innym kanałem</b> — SMS-em albo telefonicznie.</p>""",
 zapamietaj="<ul><li>internet nie daje anonimowości</li><li>misinformacja = nieświadomie, dezinformacja = celowo</li><li>weryfikacja: źródło + drugie potwierdzenie</li><li>Caps Lock = krzyk; mail: odpowiedź w 24 h</li><li>plik mailem, hasło SMS-em (zasada dwóch kanałów)</li></ul>",
 przyklad="Na grupie roku ktoś wrzuca: „Naukowcy odkryli, że COVID powstał w laboratorium, wszyscy to wiedzą”. Przyklepać i udostępnić?",
 kroki=[
  ("<b>Krok 1. Pytanie o źródło</b> (pytanie prowadzącego).", WZ('<i class="n">Jacy naukowcy? Z jakiej publikacji?</i>')),
  ("<b>Krok 2. Drugie potwierdzenie.</b>", WZ('szukasz w <i class="n">BBC, Reuters, Nature</i>')),
  ("<b>Krok 3. Narzędzie do weryfikacji.</b>", WZ('<i class="n">Google Fact Check Tool</i> · Snopes · PolitiFact')),
  ("<b>Krok 4. Decyzja.</b>", WZ('brak potwierdzenia → <i class="n">nie udostępniasz</i> (nie powielamy bzdur)')),
 ],
 bledy=["Udostępnienie „bo wszyscy już wiedzą” — tak rośnie łańcuszek.",
        "Hasło do zaszyfrowanego pliku w tym samym mailu.",
        "Mail do klienta CAPS LOCKIEM albo bez podpisu i telefonu."],
 pytania=[(ABCD("Czym jest dezinformacja?", "przypadkowym błędem w artykule", "celowym szerzeniem kłamstw", "każdym filmem z AI", "synonimem misinformacji"), "<b>B.</b> Misinformacja jest nieświadoma, dezinformacja celowa."),
          (ABCD("Jak przekazać hasło do zaszyfrowanego pliku wysłanego mailem?", "w tym samym mailu", "w drugim mailu chwilę później", "innym kanałem — SMS lub telefon", "na Messengerze"), "<b>C.</b> Mało prawdopodobne, że ktoś przejmie naraz maila i SMS-y."),
          ("W jakim czasie odpowiadać na maila służbowego?", "W ciągu 24 godzin; na Slacku i Teamsie w kilka godzin.")],
 zadania=[(ABCD("Co oznacza tekst pisany Caps Lockiem?", "pośpiech", "krzyk", "ważną informację", "oficjalny ton"), "<b>B.</b>"),
          (ABCD("Który z serwisów służy do weryfikacji informacji?", "Unsplash", "Snopes", "Pixabay", "Prezi"), "<b>B.</b> Na zajęciach: Fact Check Tool, Snopes, PolitiFact."),
          (ABCD("Deepfake to:", "fałszywy mail z banku", "głos lub wideo zmanipulowane przez AI", "piracki film", "wirus szyfrujący dane"), "<b>B.</b>"),
          ("Na komputerze: zainstaluj 7-Zip, kliknij plik prawym → 7-Zip → Dodaj do archiwum, format 7z, wpisz hasło (Szyfrowanie). Wyślij plik sobie mailem, hasło SMS-em do siebie.", "Plik .7z otwiera się dopiero po podaniu hasła; bez hasła nie widać zawartości. Hasło nie leży w tej samej skrzynce co plik."),
          ("Wejdź na Google Fact Check Tool (toolbox.google.com/factcheck/explorer) i wyszukaj dowolny głośny temat z ostatnich dni.", "Lista weryfikacji z redakcji fact-checkingowych z oceną (np. fałsz, prawda, wprowadza w błąd) i linkiem do źródła.")],
 **TEST, **CASE,
 wideo="ti-t4", yt_dane={"yt_id": "zp40mcpOPjQ", "start_s": 0, "tytul": "Jak zweryfikować fake news - krótki poradnik", "kanal": "Kacper Szurek"}),

dict(
 id="t5", tytul="Prawo autorskie i licencje",
 zajecia="zajęcia 8.11",
 problem="Zdjęcie kuchni do oferty, muzyka pod film z realizacji, fragment cudzego tekstu w pracy zaliczeniowej — wszystko to cudza twórczość. Za zdjęcie bez licencji przychodzi wezwanie „zapłać albo usuń”.",
 egzamin="Prowadzący: prawa autorskie istnieją automatycznie, nie trzeba ich rejestrować — „bardzo ważna kwestia” (8.11, 00:21:16).",
 teoria="""<p><b>Prawo autorskie</b> — prawo do kontroli nad własną twórczością. Powstaje <b>automatycznie</b>, w chwili stworzenia, bez rejestracji i bez znaczka ©. Trwa przez <b>całe życie autora + 70 lat</b> (Polska, UE). Przykład z zajęć: Żeromski zmarł w 1925, więc ochrona do 1995.</p>
<p><b>Typowe naruszenia:</b> pobieranie filmów z pirackich serwisów (identyfikacja po IP), rozsyłanie muzyki, kopiowanie artykułu bez źródła (<b>plagiat</b> — 0 pkt za pracę i dalsze konsekwencje), zdjęcie na stronie bez licencji (wezwanie do zapłaty — na zajęciach padło 2000 zł).</p>
<p><b>Licencje.</b> CC0 / domena publiczna — wolno wszystko. Licencja niekomercyjna — tylko prywatnie, nie na stronie firmy. <b>Unsplash</b> — wolno pobierać i używać za darmo, także komercyjnie, ale nie wolno zdjęć sprzedawać ani wrzucać na podobny portal. Pixabay, Pexels — sprawdź licencję konkretnego pliku. Muzyka: Pixabay, YouTube Audio Library, Free Music Archive. Kod: GitHub (sprawdź licencję, np. GPL), Stack Overflow.</p>""",
 zapamietaj="<ul><li>ochrona powstaje automatycznie</li><li>życie autora + 70 lat</li><li>CC0 = wolno wszystko; niekomercyjna = nie dla firmy</li><li>Unsplash: komercyjnie tak, sprzedaż zdjęć nie</li><li>plagiat = cudzy tekst bez źródła</li></ul>",
 przyklad="Robisz stronę firmy remontowej. Potrzebujesz zdjęcia kuchni do sekcji „Realizacje” i muzyki do filmu na Facebooku.",
 kroki=[
  ("<b>Krok 1. Najpierw własne.</b> Twoje zdjęcia z realizacji — prawa masz od chwili zrobienia.", WZ('zdjęcie z własnej budowy → <i class="n">wolno, bez rejestracji</i>')),
  ("<b>Krok 2. Bank zdjęć</b> (pokaz z zajęć: Unsplash, „kitchen”).", WZ('Unsplash → <i class="n">użycie komercyjne dozwolone</i>')),
  ("<b>Krok 3. Uczciwość wobec klienta.</b> Zdjęcie z banku to nie Twoja realizacja.", WZ('w „Realizacjach” <i class="n">tylko własne</i>; z banku — np. w tle strony')),
  ("<b>Krok 4. Muzyka.</b>", WZ('<i class="n">YouTube Audio Library / Pixabay / Free Music Archive</i> + sprawdzona licencja')),
 ],
 bledy=["„W internecie, czyli za darmo” — dostępne nie znaczy wolne.",
        "Zdjęcie z licencją niekomercyjną na stronie firmowej.",
        "Myślenie, że brak znaczka © oznacza brak praw autorskich."],
 pytania=[(ABCD("Kiedy powstaje prawo autorskie do artykułu?", "po rejestracji", "po publikacji w internecie", "automatycznie, w chwili stworzenia", "po oznaczeniu ©"), "<b>C.</b>"),
          (ABCD("Jak długo trwają autorskie prawa majątkowe w Polsce i UE?", "50 lat od powstania", "życie autora + 70 lat", "70 lat od publikacji", "do śmierci autora"), "<b>B.</b>"),
          ("Czego nie wolno robić ze zdjęciami z Unsplash?", "Sprzedawać ich ani wrzucać na podobny portal ze zdjęciami.")],
 zadania=[(ABCD("Licencja niekomercyjna pozwala:", "użyć na stronie firmy", "sprzedawać utwór", "użyć prywatnie", "przypisać sobie autorstwo"), "<b>C.</b>"),
          (ABCD("Wklejasz do pracy akapit z cudzego artykułu bez źródła. To:", "cytat", "plagiat", "licencja CC0", "parafraza"), "<b>B.</b> Prowadzący: 0 pkt i dalsze konsekwencje."),
          (ABCD("Gdzie szukać darmowej muzyki do filmu?", "Spotify", "YouTube Audio Library", "dowolny film z YouTube", "radio internetowe"), "<b>B.</b> Na zajęciach także Pixabay i Free Music Archive."),
          (ABCD("Autor zmarł w 1925 roku. Do kiedy chronione są jego utwory?", "1975", "1995", "2025", "bezterminowo"), "<b>B.</b> 1925 + 70 = 1995 (przykład Żeromskiego).")],
 **TEST, **CASE,
 wideo="ti-t5", yt_dane={"yt_id": "ouQowkWRlmA", "start_s": 0, "tytul": "Czym są licencje Creative Commons?", "kanal": "Centrum Cyfrowe"}),

dict(
 id="t6", tytul="Hasła, menedżer haseł i 2FA",
 zajecia="zajęcia 8.11 · 22.11",
 problem="Przez skrzynkę mailową resetuje się hasła do wszystkiego innego, a jedno hasło do sklepu i uczelni oznacza, że wyciek ze sklepu otwiera konto na uczelni. Prowadzący kazał to ogarnąć „dzisiaj, wieczorem, czy jutro najpóźniej”.",
 egzamin="„Co warto zapamiętać? Mocne hasła, osobne hasła, podwójna autentykacja. Dzisiaj to zróbcie… Dostęp awaryjny — to sobie posprawdzajcie” (22.11, 02:06:59).",
 teoria="""<p><b>Hasło.</b> Standard to minimum <b>12 znaków</b>: duże i małe litery, cyfry, znaki specjalne, bez danych osobowych. NIST zaleca 15 — liczy się losowość. Łamanie: <b>metoda słownikowa</b> (słowo ze słownika + dopiski: drukarka01, drukarka02) i <b>brute force</b> (wszystkie kombinacje po kolei). Każda usługa — osobne hasło.</p>
<p><b>Menedżer haseł</b> (KeePassXC, Bitwarden, LastPass) — zaszyfrowany sejf z generatorem. Pamiętasz jedno mocne hasło do sejfu; sejf też zabezpieczasz (najlepiej 2FA).</p>
<p><b>2FA / MFA</b> — drugi składnik oprócz hasła: coś, co masz (telefon, klucz), albo coś, czym jesteś (biometria). Włączasz wszędzie, gdzie się da: poczta, Google, Facebook. Kod z SMS-a lub aplikacji da się wyłudzić fałszywą stroną — dlatego adres wpisujesz sam. Powiadomienie zatwierdzasz <b>tylko przy własnym logowaniu</b>. Mocniej: passkey, klucz YubiKey.</p>
<p><b>Dostęp awaryjny.</b> Kody odzyskiwania (wydrukowane albo w zaszyfrowanym miejscu), dodatkowy e-mail i telefon. Pytanie kontrolne: co by się stało, gdybyś dziś stracił telefon? <b>Sesje:</b> wylogowanie na cudzym komputerze, blokada ekranu Win+L, automatyczna blokada po ok. 5 minutach.</p>""",
 zapamietaj="<ul><li>≥ 12 znaków (NIST: 15), losowo, osobne do każdej usługi</li><li>słownikowa = słowa z dopiskami; brute force = wszystkie kombinacje</li><li>menedżer haseł = standard</li><li>2FA wszędzie; zatwierdzasz tylko własne logowanie</li><li>kody zapasowe + Win+L</li></ul>",
 przyklad="Zabezpiecz Gmaila, na który przychodzą maile od klientów i reset haseł do hurtowni i banku.",
 kroki=[
  ("<b>Krok 1. Nowe hasło z generatora</b> menedżera.", WZ('„Kowalski1980” → <i class="n">losowe 16+ znaków, zapisane w sejfie</i>')),
  ("<b>Krok 2. Drugi składnik.</b>", WZ('Konto Google → Bezpieczeństwo → <i class="n">weryfikacja dwuetapowa: aplikacja uwierzytelniająca</i>')),
  ("<b>Krok 3. Dostęp awaryjny.</b>", WZ('<i class="n">kody zapasowe wydrukowane</i> + dodatkowy e-mail i telefon')),
  ("<b>Krok 4. Przegląd sesji.</b>", WZ('lista urządzeń → <i class="n">wyloguj nieznane</i>')),
 ],
 bledy=["Jedno hasło do poczty, sklepu i uczelni — jeden wyciek otwiera wszystko.",
        "Zatwierdzenie powiadomienia logowania, którego sam nie zaczynałeś.",
        "2FA bez kodów zapasowych — po zgubieniu telefonu zostajesz bez konta."],
 pytania=[(ABCD("Metoda łamania sprawdzająca wszystkie kombinacje to:", "metoda słownikowa", "brute force", "phishing", "smishing"), "<b>B.</b>"),
          (ABCD("Jaką minimalną długość hasła prowadzący nazwał standardem?", "6 znaków", "8 znaków", "12 znaków", "20 znaków"), "<b>C.</b> 12 to minimum, 15 zaleca NIST."),
          ("Jaki skrót blokuje ekran w Windows?", "Win + L. Do tego automatyczna blokada po ok. 5 minutach.")],
 zadania=[("Zainstaluj Bitwarden albo KeePassXC, ustaw hasło główne i wygeneruj hasło 16 znaków z cyframi i znakami specjalnymi.", "W sejfie jest wpis z losowym hasłem typu <code>k7#Qm2…</code>; hasła nie musisz pamiętać — kopiujesz je z sejfu."),
          ("Włącz weryfikację dwuetapową w Google: myaccount.google.com → Bezpieczeństwo → Weryfikacja dwuetapowa. Wygeneruj kody zapasowe.", "Przy logowaniu na nowym urządzeniu Google pyta o drugi składnik; masz 10 kodów zapasowych wydrukowanych albo w sejfie."),
          ("Sprawdź w Google i na Facebooku listę zalogowanych urządzeń.", "Widzisz tylko swoje urządzenia; nieznane — wylogowane, hasło zmienione."),
          ("Ustaw automatyczną blokadę ekranu po 5 minutach (Windows: Ustawienia → Konta → Opcje logowania; Mac: Ustawienia → Ekran blokady) i sprawdź Win+L.", "Po 5 minutach bezczynności komputer prosi o hasło; Win+L blokuje od razu.")],
 **NARZ,
 wideo="ti-t6", yt_dane={"yt_id": "pKaBytaLwMY", "start_s": 47, "tytul": "Weryfikacja dwuetapowa - dlaczego warto ją włączyć?", "kanal": "Komputer Świat"}),

dict(
 id="t7", tytul="Phishing i socjotechnika",
 zajecia="zajęcia 8.11 · 22.11",
 problem="Ataki rzadko wyglądają jak filmowy haker. To SMS „dopłać do paczki”, telefon „z banku”, mail „od nowego prezesa” z fakturą na ok. 12 000 euro. Przestępca gra na stresie, pośpiechu albo chęci pomocy — i robisz wszystko sam.",
 egzamin="Z listy „co warto zapamiętać”: niezależne potwierdzanie nietypowych próśb — „bank dzwoni do nas, zadzwońmy do banku” (22.11, 02:07:15).",
 teoria="""<p><b>Socjotechnika</b> — manipulacja ofiarą (stres, pośpiech, chęć pomocy), żeby sama wykonała ruch korzystny dla przestępcy. Dane z Twojej skrzynki (PESEL, nazwisko panieńskie matki) służą do uwiarygodnienia.</p>
<p><b>Phishing</b> — wiadomość podszywająca się pod bank, kuriera, urząd, szefa. Nazwa od łowienia: z tysięcy maili „wyławia się” kilka osób. Sprawdzasz <b>pełny adres nadawcy i domenę</b> (nazwa wyświetlana kłamie), adres odpowiedzi. Stronę banku czy poczty otwierasz sam — z zakładki albo wpisując adres, <b>nie z linku</b>.</p>
<p><b>Kłódka (HTTPS)</b> szyfruje połączenie — jak zaklejona koperta — ale <b>nie potwierdza</b>, że strona jest prawdziwa.</p>
<p><b>Odmiany:</b> <b>smishing</b> (SMS), fałszywe <b>kody QR</b> (np. fałszywe mandaty za parkowanie), <b>vishing</b> (telefon — rozłączasz się i dzwonisz sam na numer z aplikacji banku), prośba o BLIK od „znajomego” z przejętego konta. <b>Grooming</b> — dorosły podszywa się pod rówieśnika dziecka.</p>""",
 zapamietaj="<ul><li>sprawdź pełny adres nadawcy, nie nazwę</li><li>nie klikasz linków z maila/SMS-a — adres wpisujesz sam</li><li>kłódka = szyfrowanie, nie prawdziwość</li><li>smishing = SMS, vishing = telefon</li><li>nietypowa prośba → oddzwaniasz sam</li></ul>",
 przyklad="Przychodzi mail od „Prezesa” (nowy prezes od 3 dni): „Pilnie opłać załączoną fakturę, jestem na spotkaniu, nie dzwoń”.",
 kroki=[
  ("<b>Krok 1. Sygnały socjotechniki.</b>", WZ('<i class="n">pośpiech + autorytet + „nie dzwoń”</i>')),
  ("<b>Krok 2. Adres nadawcy.</b> Rozwiń pełny adres i adres odpowiedzi.", WZ('„Prezes” &lt;prezes@<i class="n">firrma-pl.com</i>&gt; — domena nie ta')),
  ("<b>Krok 3. Niezależne potwierdzenie.</b>", WZ('<i class="n">dzwonisz sam na znany numer prezesa</i> (nie z maila)')),
  ("<b>Krok 4. Zgłoszenie.</b>", WZ('<i class="n">IT / przełożony</i>; strona phishingowa → incydent.cert.pl')),
 ],
 bledy=["„Jest kłódka, więc bezpiecznie” — kłódkę ma też fałszywa strona.",
        "Instalacja TeamViewera na prośbę „pracownika banku” (scenariusz oszustwa „na OLX”).",
        "Przelew BLIK dla „kolegi” bez telefonu do niego."],
 pytania=[(ABCD("Co gwarantuje kłódka HTTPS?", "że strona należy do prawdziwej firmy", "brak wirusów", "szyfrowanie połączenia przeglądarka–serwer", "anonimowość"), "<b>C.</b>"),
          (ABCD("Dzwoni „pracownik banku”, zna Twój PESEL. Co robisz?", "potwierdzasz dane", "instalujesz TeamViewera", "rozłączasz się i dzwonisz sam na numer z aplikacji banku", "podajesz BLIK"), "<b>C.</b>"),
          ("Czym jest smishing, a czym vishing?", "Smishing — phishing SMS-em. Vishing — wyłudzenie w rozmowie telefonicznej.")],
 zadania=[(ABCD("Grooming to:", "mail „dopłać do paczki”", "dorosły podszywający się pod nastolatka, by zdobyć zaufanie dziecka", "hejt w komentarzach", "deepfake"), "<b>B.</b>"),
          (ABCD("Skąd otwierać stronę banku?", "z linku w SMS-ie", "z linku w mailu", "z zakładki albo wpisując adres samemu", "z kodu QR na ulotce"), "<b>C.</b>"),
          (ABCD("Na co patrzysz najpierw w podejrzanym mailu?", "na logo", "na pełny adres nadawcy i domenę", "na podpis", "na godzinę wysłania"), "<b>B.</b> Logo i język można skopiować."),
          (ABCD("Fałszywy mandat za parkowanie z kodem QR to przykład:", "vishingu", "ataku przez podmieniony kod QR", "ransomware", "brute force"), "<b>B.</b>")],
 **TEST, **CASE,
 wideo="ti-t7", yt_dane={"yt_id": "LYYyyY-zJLc", "start_s": 0, "tytul": "Fałszywy mail lub SMS? Jak rozpoznać phishing i nie stracić pieniędzy", "kanal": "Zdobywcy Sieci"}),

dict(
 id="t8", tytul="Malware, kopie zapasowe, reagowanie na incydent",
 zajecia="zajęcia 22.11",
 problem="Hurtownia 20–30 lat na rynku i biuro księgowe bez żadnej kopii — przykłady prowadzącego. Pożar, zalanie, kradzież laptopa albo ransomware i firma traci wszystko. A gdy już coś klikniesz, liczy się, co zrobisz w pierwszych minutach.",
 egzamin="Pigułka 22.11, „co warto zapamiętać”: szybkie zgłaszanie pomyłek i incydentów. Podejrzane SMS-y — CERT Polska, 8080 (02:06:33).",
 teoria="""<p><b>Malware</b> — wspólna nazwa złośliwego oprogramowania. <b>Spyware</b> czyta dane i śledzi. <b>Ransomware</b> szyfruje dane i żąda okupu (zapłata nie gwarantuje odszyfrowania). <b>Keylogger</b> przechwytuje wpisywane znaki — częsty dodatek do pirackich programów. Wolny komputer sam w sobie nie dowodzi infekcji.</p>
<p><b>Skąd się bierze:</b> fałszywe aktualizacje i „odtwarzacze” na przypadkowych stronach, załączniki z prośbą o włączenie funkcji, pirackie oprogramowanie. <b>Aktualizacje</b> łatają dziury — włącz automatyczne; program bez wsparcia producenta to ryzyko.</p>
<p><b>Kopie zapasowe</b> — rzeczy, nad którymi pracujesz, kopiowane regularnie, także poza komputerem; historia wersji i <b>próbne odtworzenie</b> (kopia, której nie da się odtworzyć, nie istnieje).</p>
<p><b>Incydent.</b> Hasło wpisane na fałszywej stronie → zmieniasz hasło (z innego urządzenia), unieważniasz obce sesje. Uruchomiony podejrzany program → <b>odłączasz od sieci</b>, zawiadamiasz IT, zapisujesz czas i nazwę pliku. Zgłoszenia: SMS-y na <b>8080</b>, strony przez <b>incydent.cert.pl</b>. Też: ostrzeżenia przeglądarki, publiczne Wi-Fi, zgubiony telefon (zablokuj, sprawdź sesje i karty).</p>""",
 zapamietaj="<ul><li>ransomware = szyfruje i żąda okupu</li><li>keylogger = przechwytuje klawisze (piraty!)</li><li>podejrzany program → odłącz od sieci</li><li>SMS → 8080; strona → incydent.cert.pl</li><li>kopia + próbne odtworzenie</li></ul>",
 przyklad="Pobrałeś „darmowy” program do kosztorysów z forum, uruchomiłeś, pokazało się okno i zniknęło. Co teraz?",
 kroki=[
  ("<b>Krok 1. Odetnij.</b>", WZ('<i class="n">Wi-Fi off / kabel wyjęty</i> — żeby program nie wysyłał danych')),
  ("<b>Krok 2. Zapisz fakty.</b>", WZ('<i class="n">godzina + nazwa pliku + skąd pobrany</i>')),
  ("<b>Krok 3. Zgłoś.</b>", WZ('IT uczelni / firmy, <i class="n">od razu</i>')),
  ("<b>Krok 4. Hasła z innego urządzenia.</b>", WZ('<i class="n">zmiana haseł + wylogowanie obcych sesji</i>; skan antywirusem')),
 ],
 bledy=["„Nic się nie dzieje, to pewnie nic” — spyware i keylogger działają po cichu.",
        "Zmiana haseł na zainfekowanym komputerze — keylogger je przechwyci.",
        "Kopia na tym samym dysku co oryginał."],
 pytania=[(ABCD("Który malware szyfruje dane i żąda okupu?", "spyware", "ransomware", "keylogger", "adware"), "<b>B.</b>"),
          (ABCD("Na jaki numer przekazujesz podejrzane SMS-y do CERT Polska?", "112", "997", "8080", "7726"), "<b>C.</b>"),
          ("Co robisz najpierw z komputerem, na którym uruchomiono podejrzany program?", "Odłączasz od sieci, potem zgłaszasz do IT i zapisujesz czas oraz nazwę pliku.")],
 zadania=[(ABCD("Keylogger najczęściej trafia na komputer:", "z aktualizacją systemu", "z pirackim oprogramowaniem", "przez HTTPS", "z kopii zapasowej"), "<b>B.</b>"),
          (ABCD("Po co próbne odtworzenie kopii?", "żeby przyspieszyć komputer", "żeby sprawdzić, że kopia naprawdę działa", "żeby usunąć wirusy", "wymaga tego RODO"), "<b>B.</b>"),
          (ABCD("Wpisałeś hasło do banku na fałszywej stronie. Pierwszy ruch:", "czekasz na SMS z banku", "zmieniasz hasło i unieważniasz obce sesje", "formatujesz dysk", "nic, bo była kłódka"), "<b>B.</b> Plus telefon do banku."),
          (ABCD("Gdzie zgłaszasz podejrzaną stronę?", "incydent.cert.pl", "UODO", "na policję drogową", "do dostawcy internetu"), "<b>A.</b>")],
 **TEST, **CASE,
 wideo="ti-t8", yt_dane={"yt_id": "_9nOVeIzbPw", "start_s": 190, "tytul": "Jak nie tracić danych? 3-2-1, backup!", "kanal": "Mateusz Chrobok"}),

dict(
 id="t9", tytul="RODO i prywatność",
 zajecia="zajęcia 8.11 · 22.11",
 problem="Prowadzisz firmę — zbierasz telefony, adresy i maile klientów. Jesteś też klientem: student z sali dostał już dwa maile o wycieku swoich danych medycznych. RODO mówi, co wolno firmie i co możesz Ty.",
 egzamin="Pigułka 22.11, „co warto zapamiętać”: udostępniać tylko potrzebne dane — „nie udostępniamy danych, które są niepotrzebne do przetwarzania” (02:07:35).",
 teoria="""<p><b>RODO</b> — ogólne rozporządzenie o ochronie danych, stosowane od 25 maja 2018. Idea: „twoje dane to twoja własność”. <b>Dane osobowe</b> — informacje o osobie zidentyfikowanej lub możliwej do zidentyfikowania: imienny e-mail, wizerunek, numer albumu.</p>
<p><b>Zasady dla firmy:</b> <b>celowość</b> (zbierasz w konkretnym celu), <b>minimalizacja</b> (tylko to, co potrzebne), ograniczony czas przechowywania, podstawa przetwarzania (zgoda, umowa, obowiązek prawny). Newsletter i profilowanie — tylko za zgodą. Pytania i zgłoszenia — do administratora danych albo <b>IOD</b> (inspektora ochrony danych).</p>
<p><b>Twoje prawa:</b> <b>dostępu</b> (pytasz, jakie dane o Tobie mają), <b>do usunięcia</b> („do zapomnienia” — z wyjątkami, np. nieopłacone faktury), <b>do przenoszenia</b> (eksport z Google Drive do Dropboxa). Naruszenie zgłaszasz do <b>UODO</b>, możesz też żądać zadośćuczynienia.</p>
<p><b>Prywatność na co dzień:</b> HTTPS, czyszczenie cookies i cache (Ctrl+Shift+Delete), tryb incognito — nie zapisuje historii na komputerze i nic więcej, nie daje anonimowości. Mail do wielu osób — UDW zamiast jawnej listy adresów. Nie wklejasz danych klientów do czatów AI.</p>""",
 zapamietaj="<ul><li>dane osobowe: też e-mail imienny, wizerunek, nr albumu</li><li>celowość + minimalizacja + czas</li><li>prawa: dostępu, do usunięcia, do przenoszenia</li><li>IOD — pytania; UODO — skargi</li><li>incognito ≠ anonimowość</li></ul>",
 przyklad="Firma remontowa zbiera w formularzu kontaktowym: imię, telefon, adres inwestycji, PESEL i datę urodzenia. Co jest nie tak?",
 kroki=[
  ("<b>Krok 1. Cel.</b>", WZ('cel = <i class="n">kontakt i wycena</i>')),
  ("<b>Krok 2. Minimalizacja.</b> PESEL i data urodzenia do wyceny niepotrzebne.", WZ('zostaje: <i class="n">imię, telefon, adres inwestycji</i>')),
  ("<b>Krok 3. Podstawa i informacja.</b>", WZ('przy formularzu: <i class="n">kto przetwarza, w jakim celu, jak długo, kontakt w sprawie danych</i>')),
  ("<b>Krok 4. Newsletter osobno.</b>", WZ('<i class="n">osobny, niezaznaczony checkbox zgody</i>')),
 ],
 bledy=["„Zbieram na wszelki wypadek” — sprzeczne z minimalizacją.",
        "Mail do 40 klientów z adresami w polu „Do” — każdy widzi cudze adresy.",
        "Wiara, że incognito ukrywa Cię przed stronami i pracodawcą."],
 pytania=[(ABCD("Które prawo z RODO pozwala przenieść pliki z Google Drive do Dropboxa?", "prawo dostępu", "prawo do usunięcia", "prawo do przenoszenia danych", "prawo do sprzeciwu"), "<b>C.</b>"),
          (ABCD("Co robi tryb incognito?", "ukrywa całkowicie w internecie", "nie zapisuje lokalnej historii i cache", "szyfruje połączenie", "blokuje phishing"), "<b>B.</b>"),
          ("Do kogo zgłaszasz naruszenie ochrony danych?", "Do UODO; pytania do firmy — do administratora danych albo IOD.")],
 zadania=[(ABCD("Czy numer albumu jest daną osobową?", "nie, to tylko numer", "tak — pozwala zidentyfikować studenta", "tylko z imieniem", "tylko na papierze"), "<b>B.</b>"),
          (ABCD("Minimalizacja danych oznacza:", "zbieranie jak najwięcej", "zbieranie tylko danych potrzebnych do celu", "szyfrowanie wszystkiego", "usuwanie po roku"), "<b>B.</b>"),
          (ABCD("Kiedy firma może odmówić usunięcia danych?", "nigdy", "gdy ma ważny interes, np. nieopłacone faktury", "zawsze", "gdy klient jest nowy"), "<b>B.</b>"),
          (ABCD("IOD to:", "urząd ochrony danych", "inspektor ochrony danych w firmie", "dyrektywa UE", "rodzaj szyfrowania"), "<b>B.</b>"),
          ("Na komputerze: Ctrl+Shift+Delete w przeglądarce, wyczyść cookies i cache z ostatniej godziny.", "Strony, na które byłeś zalogowany, proszą o ponowne logowanie; „witaj ponownie” znika.")],
 **TEST, **CASE,
 wideo="ti-t9", yt_dane={"yt_id": "_tjl7pvePro", "start_s": 0, "tytul": "RODO w praktyce, czyli jak zrozumieć RODO w 15 minut", "kanal": "Czas na RODO"}),

dict(
 id="t10", tytul="Sztuczna inteligencja: jak działa i jakie narzędzia",
 zajecia="zajęcia 22.11",
 problem="Filtr spamu, automatyczne napisy, ChatGPT — AI już pracuje za Ciebie. Prowadzący pokazał, skąd się wzięła, czemu brzmi przekonująco i trzy narzędzia: ChatGPT, NotebookLM, Perplexity. Temat ma być dokończony na kolejnych zajęciach.",
 egzamin="Temat AI zaczęty 22.11, dokończenie (narzędzia, pokaz projektu) zapowiedziane na następne zajęcia (02:49:31). Część początku tematu przepadła w nagraniu.",
 teoria="""<p><b>Historia:</b> 1956 — badacze pytają, które czynności „inteligentne” da się opisać dla maszyny. 1997 — <b>Deep Blue</b> pokonuje Kasparowa (szachy: jasne reguły, mały świat). 2012 — <b>AlexNet</b>: zamiast ręcznie wypisywać cechy kota, trenujesz na oznaczonych przykładach. 2017 — <b>Transformer</b> z mechanizmem uwagi (które fragmenty wejścia są ważne dla siebie). 2022 — publiczny ChatGPT.</p>
<p><b>Trenowanie</b> — dopasowanie modelu do przykładów. Filtr spamu nauczył się, że „wygrać” to podejrzane słowo — i prawdziwe zaproszenie z tym słowem może trafić do spamu (błędne rozpoznanie). <b>Model językowy</b> dobiera kolejne fragmenty tekstu według wzorców z treningu: „Zajęcia odbędą się w…” dokończy gładko, ale salę musisz podać albo potwierdzić Ty. Dlatego odpowiedzi <b>brzmią</b> przekonująco, nawet gdy są błędne.</p>
<p><b>Narzędzia:</b> ChatGPT / Gemini / Claude / Copilot — rozmowa, redakcja, wyjaśnienia (pokaz: mail do biblioteki). <b>NotebookLM</b> (Google) — wrzucasz własne źródła (np. PDF podręcznika) i pytasz o nie; fiszki, mapy myśli, podsumowania audio i wideo. <b>Perplexity</b> — AI + wyszukiwarka, <b>podaje źródła</b>. Danych osobowych klientów do czatów nie wklejasz.</p>""",
 zapamietaj="<ul><li>1997 Deep Blue · 2012 AlexNet · 2017 Transformer · 2022 ChatGPT</li><li>model językowy = dobiera kolejne fragmenty tekstu</li><li>brzmi pewnie ≠ jest prawdą — fakty sprawdzasz</li><li>NotebookLM = Twoje źródła; Perplexity = źródła z sieci</li></ul>",
 przyklad="Masz 300-stronicowy PDF podręcznika i chcesz z niego wyciągnąć, jak działa jedno polecenie (pokaz prowadzącego: książka o bazach danych, polecenie SELECT).",
 kroki=[
  ("<b>Krok 1. Notatnik.</b>", WZ('notebooklm.google.com → <i class="n">Nowy notatnik</i>')),
  ("<b>Krok 2. Źródło.</b>", WZ('<i class="n">Dodaj źródło → PDF</i>, czekasz na przetworzenie')),
  ("<b>Krok 3. Pytanie do materiału.</b>", WZ('„Jak użyć polecenia SELECT? Podaj przykład.” → <i class="n">odpowiedź z odnośnikami do stron PDF</i>')),
  ("<b>Krok 4. Nauka.</b>", WZ('<i class="n">fiszki / test / podsumowanie audio</i> z tego samego źródła')),
 ],
 bledy=["Branie odpowiedzi czatu za fakt bez sprawdzenia — model dobiera tekst, który pasuje, nie który jest prawdziwy.",
        "Wklejanie do czatu danych klienta albo poufnego projektu.",
        "NotebookLM bez źródeł — jego siła to praca na Twoim materiale."],
 pytania=[(ABCD("Który komputer pokonał Kasparowa w 1997 r.?", "AlexNet", "Watson", "Deep Blue", "Transformer"), "<b>C.</b>"),
          (ABCD("Czym Perplexity różni się od zwykłego czatu według prowadzącego?", "jest tylko po angielsku", "łączy AI z wyszukiwarką i podaje źródła", "nie wymaga internetu", "generuje tylko obrazy"), "<b>B.</b>"),
          ("Dlaczego odpowiedzi modelu językowego brzmią przekonująco?", "Bo model dobiera kolejne fragmenty tekstu według wzorców z treningu — tekst jest gładki, ale fakty trzeba sprawdzić.")],
 zadania=[("ChatGPT (albo inny czat): poproś o krótki mail do biblioteki z pytaniem o dostępność konkretnej książki i prośbą o kontakt telefoniczny.", "Uprzejmy, gotowy mail; wstawiasz prawdziwy tytuł, swoje dane i sprawdzasz, czy nic nie zostało zmyślone."),
          ("NotebookLM: wrzuć PDF z dowolnego przedmiotu (np. skrypt z matematyki) i zadaj pytanie o konkretny temat.", "Odpowiedź z przypisami prowadzącymi do fragmentów Twojego PDF-a; możesz wygenerować fiszki."),
          ("Perplexity: zapytaj o termin najbliższego meczu reprezentacji Polski.", "Odpowiedź z listą źródeł (linki do serwisów) — klikasz jedno i sprawdzasz datę."),
          ("Zapytaj czat o coś, co dobrze znasz z remontów (np. czas schnięcia wylewki przed parkietem). Oceń odpowiedź.", "Widzisz, gdzie odpowiedź jest ogólnikowa albo nietrafiona — to samo dzieje się w tematach, których nie znasz.")],
 **NARZ,
 wideo="ti-t10", yt_dane={"yt_id": "UW6NW_UhASE", "start_s": 44, "tytul": "NotebookLM - Naucz Się WSZYSTKIEGO w 15 MINUT", "kanal": "Startuj AI"}),
]
