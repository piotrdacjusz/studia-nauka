"""Rysunek techniczny I (ULT, sem. 1, mgr inż. H. Zubrowicz, gr. I) — treść lekcji.

Test zdalny 23.01.2027 (poprawa 24.01): część ABCD + pytania otwarte „rysunkowe”, z prezentacji z początku semestru.
Kroki: (podpis, html). <i class="n">…</i> = to, co doszło w tym kroku (zielone). Rysunki = małe SVG w tym pliku.
Wycinki z zajęć: klucz "rysunek-rN" w wideo.json (plan cięć: rysunek_fragmenty.json).
"""

META = dict(slug="rysunek", nazwa="Rysunek techniczny I",
            opis="semestr 1, mgr inż. H. Zubrowicz, gr. I · test zdalny 23.01",
            stopka="Test zdalny 23.01.2027 (sob.), poprawa 24.01: kilka pytań ABCD + kilka otwartych „rysunkowych” (naszkicuj drzwi na rzucie, kreskowanie żelbetu), wszystko z prezentacji z października. Odpowiedzi na kartce, zdjęcie/skan do prowadzącej. AutoCAD — do projektu domu w sem. 2.")

ZAD_OPIS = "Narysuj w zeszycie albo odpowiedz na kartce, potem odkryj opis. Zdjęcie zeszytu + „sprawdź” w rozmowie 18 = ocena zadanie po zadaniu."
ZAD_NAGL = "Ćwiczenia: co jest źle / narysuj i sprawdź"

# ---------- małe rysunki (SVG) ----------
def svg(w, h, body):
    return (f'<svg viewBox="0 0 {w} {h}" style="width:100%;max-width:{int(w * 1.7)}px;height:auto;display:block;margin:6px 0" '
            f'xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="11" fill="#1b1b1b">{body}</svg>')


def linie():
    wz = [("ciągła bardzo gruba", "", 4), ("ciągła gruba", "", 2), ("ciągła cienka", "", 0.8),
          ("kreskowa", "8 4", 1), ("punktowa (kreska–kropka)", "16 3 2 3", 1),
          ("punktowa gruba", "16 3 2 3", 2.2), ("dwupunktowa", "16 3 2 3 2 3", 1)]
    b = "".join(f'<line x1="8" y1="{14 + 22 * i}" x2="150" y2="{14 + 22 * i}" stroke="#1b1b1b" stroke-width="{t}" '
                f'stroke-dasharray="{d}"/><text x="160" y="{18 + 22 * i}">{n}</text>' for i, (n, d, t) in enumerate(wz))
    return svg(300, 22 * len(wz) + 4, b)


def szrafury():
    defs = ('<defs>'
            '<pattern id="zb" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            '<line x1="0" y1="0" x2="0" y2="10" stroke="#1b1b1b" stroke-width="1"/>'
            '<line x1="5" y1="0" x2="5" y2="10" stroke="#1b1b1b" stroke-width="1" stroke-dasharray="2 1.5"/></pattern>'
            '<pattern id="bt" width="6" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            '<line x1="0" y1="0" x2="0" y2="10" stroke="#1b1b1b" stroke-width="1" stroke-dasharray="3 2"/></pattern>'
            '<pattern id="mu" width="6" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            '<line x1="0" y1="0" x2="0" y2="10" stroke="#1b1b1b" stroke-width="1"/></pattern>'
            '<pattern id="pi" width="6" height="6" patternUnits="userSpaceOnUse">'
            '<circle cx="1.5" cy="1.5" r="0.7"/><circle cx="4.5" cy="4.2" r="0.7"/></pattern></defs>')
    kafle = [("żelbet", 'fill="url(#zb)"'), ("beton", 'fill="url(#bt)"'),
             ("mur", 'fill="url(#mu)"'), ("piasek, tynk", 'fill="url(#pi)"')]
    b = defs
    for i, (n, f) in enumerate(kafle):
        x = 6 + 78 * i
        b += f'<rect x="{x}" y="6" width="66" height="44" {f} stroke="#1b1b1b" stroke-width="1.6"/><text x="{x}" y="64">{n}</text>'
    # druga linia: izolacje i grunt
    b += ('<rect x="6" y="78" width="66" height="30" fill="none" stroke="#1b1b1b" stroke-width="1"/>'
          '<polyline points="6,93 12,80 18,106 24,80 30,106 36,80 42,106 48,80 54,106 60,80 66,106 72,93" fill="none" stroke="#1b1b1b"/>'
          '<text x="6" y="122">izol. termiczna</text>'
          '<line x1="122" y1="93" x2="188" y2="93" stroke="#1b1b1b" stroke-width="3.5" stroke-dasharray="8 4"/>'
          '<text x="122" y="122">hydroizolacja</text>'
          '<line x1="240" y1="86" x2="306" y2="86" stroke="#1b1b1b" stroke-width="4"/>'
          + "".join(f'<line x1="{244 + 8 * k}" y1="88" x2="{238 + 8 * k}" y2="98" stroke="#1b1b1b" stroke-width="0.8"/>' for k in range(8))
          + '<text x="240" y="122">teren (grunt)</text>')
    return svg(318, 128, b)


def drzwi():
    defs = ('<defs><pattern id="mw" width="6" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            '<line x1="0" y1="0" x2="0" y2="10" stroke="#1b1b1b" stroke-width="0.8"/></pattern></defs>')
    b = defs + ('<rect x="6" y="30" width="70" height="16" fill="url(#mw)" stroke="#1b1b1b" stroke-width="2.2"/>'
                '<rect x="136" y="30" width="70" height="16" fill="url(#mw)" stroke="#1b1b1b" stroke-width="2.2"/>'
                '<line x1="76" y1="46" x2="76" y2="106" stroke="#1b1b1b" stroke-width="1.6"/>'
                '<path d="M76 106 A60 60 0 0 0 136 46" fill="none" stroke="#1b1b1b" stroke-width="0.8"/>'
                '<circle cx="106" cy="16" r="10" fill="none" stroke="#1b1b1b"/><text x="98" y="20">D1</text>'
                '<text x="120" y="20">90 × 200</text>'
                '<text x="150" y="80" font-size="10">skrzydło + łuk</text><text x="150" y="92" font-size="10">= zasięg otwarcia</text>')
    return svg(250, 112, b)


def schody():
    b = '<rect x="10" y="6" width="60" height="110" fill="none" stroke="#1b1b1b" stroke-width="2"/>'
    b += "".join(f'<line x1="10" y1="{6 + 10 * k}" x2="70" y2="{6 + 10 * k}" stroke="#1b1b1b" stroke-width="0.8"/>' for k in range(1, 11))
    b += ('<circle cx="40" cy="111" r="2.5"/><line x1="40" y1="111" x2="40" y2="14" stroke="#1b1b1b" stroke-width="1"/>'
          '<polygon points="40,8 36,17 44,17"/>'
          '<text x="80" y="54">11 / 160 / 300</text><text x="80" y="70" font-size="10">stopnie / h [mm] / s [mm]</text>'
          '<text x="80" y="100" font-size="10">kropka = start na tym poziomie,</text><text x="80" y="112" font-size="10">grot = kierunek wchodzenia</text>')
    return svg(250, 122, b)


def wymiar():
    b = ('<rect x="30" y="60" width="160" height="40" fill="none" stroke="#1b1b1b" stroke-width="2"/>'
         '<line x1="30" y1="56" x2="30" y2="18" stroke="#1b1b1b" stroke-width="0.8"/>'
         '<line x1="190" y1="56" x2="190" y2="18" stroke="#1b1b1b" stroke-width="0.8"/>'
         '<line x1="22" y1="26" x2="198" y2="26" stroke="#1b1b1b" stroke-width="0.8"/>'
         '<line x1="25" y1="31" x2="35" y2="21" stroke="#1b1b1b" stroke-width="2"/>'
         '<line x1="185" y1="31" x2="195" y2="21" stroke="#1b1b1b" stroke-width="2"/>'
         '<text x="98" y="21">480</text>'
         '<text x="200" y="45" font-size="10">linia pomocnicza</text><text x="200" y="30" font-size="10">linia wymiarowa</text>')
    return svg(290, 106, b)


def przekroj_znak():
    b = ('<rect x="40" y="20" width="160" height="80" fill="none" stroke="#1b1b1b" stroke-width="1"/>'
         '<line x1="120" y1="8" x2="120" y2="20" stroke="#1b1b1b" stroke-width="3"/>'
         '<line x1="120" y1="100" x2="120" y2="112" stroke="#1b1b1b" stroke-width="3"/>'
         '<line x1="120" y1="20" x2="120" y2="100" stroke="#1b1b1b" stroke-width="0.8" stroke-dasharray="16 3 2 3"/>'
         '<line x1="120" y1="10" x2="104" y2="10" stroke="#1b1b1b" stroke-width="1.2"/><polygon points="98,10 106,6 106,14"/>'
         '<line x1="120" y1="110" x2="104" y2="110" stroke="#1b1b1b" stroke-width="1.2"/><polygon points="98,110 106,106 106,114"/>'
         '<text x="126" y="14" font-size="14" font-weight="bold">A</text><text x="126" y="118" font-size="14" font-weight="bold">A</text>'
         '<text x="206" y="56" font-size="10">grube końcówki = ślad</text><text x="206" y="68" font-size="10">płaszczyzny, strzałki =</text>'
         '<text x="206" y="80" font-size="10">kierunek patrzenia</text>')
    return svg(320, 122, b)


W = lambda s: f'<p class="wz">{s}</p>'

LEKCJE = [
dict(
 id="r1", tytul="Rodzaje rysunków, przekrój i rzut",
 zajecia="zajęcia 1, 4.10",
 problem="Zanim cokolwiek narysujesz, musisz wiedzieć, na jakim rysunku jesteś i w którą stronę patrzysz. Rzut to też przekrój — tylko poziomy. Ta różnica wraca w każdym kolejnym temacie.",
 egzamin="„Proszę zapamiętać te dwa rozróżnienia… pojęciem przekrój posługujemy się raczej w przypadku cięcia płaszczyzną pionową… poziomą — to będzie rzut” (4.10, 00:36:00). Test 23.01 jest z tej prezentacji.",
 teoria="""<p><b>Szkic</b> — odręczny, nie musi być w skali ani spełniać norm; do przekazania pomysłu. <b>Rysunek wykonawczy</b> — wszystko, czego potrzeba do wykonania: rzuty, przekroje, widoki, szczegóły, wymiary, skala, tabliczka. <b>Złożeniowy</b> — z ponumerowanymi częściami (w budownictwie np. konstrukcje stalowe z wytwórni). <b>Montażowy</b> — pokazuje kolejność i sposób montażu.</p>
<p>Wg Prawa budowlanego <b>projekt budowlany</b> = projekt zagospodarowania działki/terenu (PZT, na mapie do celów projektowych) + projekt architektoniczno-budowlany + projekt techniczny. <b>Projekty wykonawcze</b> robi każda branża osobno (konstrukcja, sanitarna, elektryczna) i muszą być spójne.</p>
<p><b>Przekrój</b> powstaje, gdy tniesz obiekt wyobrażoną płaszczyzną i rysujesz to, co widać za nią w kierunku strzałek. <b>Prosty</b> — jedna płaszczyzna, <b>złożony</b> — kilka (łamana linia cięcia). <b>Poprzeczny</b> — w poprzek głównej osi, <b>podłużny</b> — wzdłuż. <b>Rzut</b> to przekrój płaszczyzną poziomą ok. <b>1 m nad podłogą</b>; elementy przecięte rysujesz grubo i kreskujesz, widoczne w głębi — cienko.</p>""",
 zapamietaj="<ul><li>przekrój (w budowlance) = cięcie pionowe; rzut = cięcie poziome ~1 m nad podłogą</li><li>przecięte = grubo + kreskowanie; widziane za płaszczyzną = cienko</li><li>oznaczenie przekroju: wielkie litery (A–A), wyższe niż zwykłe pismo, strzałki = kierunek patrzenia</li><li>dwa przylegające elementy: kreskowanie w różnych kierunkach, ta sama podziałka</li></ul>",
 kroki_naglowek="Rysujemy krok po kroku",
 przyklad="Na rzucie domu zaznacz przekrój poprzeczny A–A i powiedz, co na nim będzie grube, a co cienkie.",
 kroki=[
  ("<b>Krok 1.</b> Wybierz miejsce cięcia — tam, gdzie przekrój coś pokaże (schody, okna, strop). Linia przechodzi przez cały budynek.", przekroj_znak()),
  ("<b>Krok 2.</b> Ślad płaszczyzny: <b>grube krótkie odcinki</b> na końcach (w środku cienka punktowa albo nic), strzałki w stronę, w którą patrzysz, przy nich wielkie litery.", W('A ─▌ … ▐─ A &nbsp; → <i class="n">przekrój A–A</i>')),
  ("<b>Krok 3.</b> Na rysunku przekroju: ściany, stropy i fundamenty <b>przecięte</b> płaszczyzną rysujesz grubo i kreskujesz materiałem.", W('ściana, strop, ława → <i class="n">gruba linia + szrafura</i>')),
  ("<b>Krok 4.</b> To, co widać w głębi (krawędź ściany za oknem, balustrada w widoku), rysujesz linią cienką.", W('krawędzie w widoku → <i class="n">cienka ciągła</i>')),
  ("<b>Krok 5.</b> Podpis nad rysunkiem wielkimi literami, wyższym pismem.", W('<i class="n">PRZEKRÓJ A–A</i>')),
 ],
 bledy=["Mówienie „przekrój” o rzucie piętra — prowadząca rozróżnia: przekrój pionowy, rzut poziomy.",
        "Strzałki przekroju bez liter albo litery małe/niższe niż zwykły opis.",
        "Dwa przylegające elementy zakreskowane w tym samym kierunku — nie widać, gdzie kończy się jeden, a zaczyna drugi.",
        "Szkic w skali i z tabliczką „bo tak ładniej” — szkic nie musi; rysunek wykonawczy musi."],
 pytania=[("Na jakiej wysokości tnie się budynek, żeby zrobić rzut? A) 0,3 m B) ok. 1 m C) 2 m D) pod stropem", "<b>B</b> — ok. 1 m nad podłogą danej kondygnacji (z odchyleniami, jeśli trzeba pokazać ważny element)."),
          ("Z jakich trzech części składa się projekt budowlany?", "Projekt zagospodarowania działki/terenu, projekt architektoniczno-budowlany, projekt techniczny."),
          ("Czym różni się przekrój złożony od prostego?", "Złożony powstaje z kilku płaszczyzn (łamana linia cięcia), prosty — z jednej.")],
 zadania_naglowek=ZAD_NAGL, zadania_opis=ZAD_OPIS,
 zadania=[("Kolega opisał rysunek: „rzut parteru — przekrój pionowy na wys. 1 m”. Co jest źle?", "Rzut to przekrój płaszczyzną <b>poziomą</b>, nie pionową. Poprawnie: „rzut parteru — cięcie poziome ok. 1 m nad posadzką”."),
          ("Narysuj prostokąt budynku i zaznacz przekrój B–B patrzący w lewo.", "Grube krótkie odcinki na obu końcach linii cięcia, strzałki skierowane w lewo, przy nich duże litery B. Podpis rysunku: PRZEKRÓJ B–B."),
          ("Narysuj dwa stykające się prostokąty (ściana i wieniec) i zakreskuj je poprawnie.", "Kreskowanie w <b>różnych kierunkach</b> (np. 45° i 135°), z tą samą podziałką. Przy trzech elementach zmieniasz też podziałkę albo przesunięcie."),
          ("Majster dostał opis prac bez rysunku. Jaki rysunek mu brakuje i co musi na nim być?", "Rysunek wykonawczy: rzuty, przekroje, widoki, szczegóły, wymiary, skala i tabliczka.")],
 wideo="rysunek-r1",
 yt_dane={"yt_id": "d3QhyEEMRL4", "start_s": 120, "tytul": "Jak czytać projekt architektoniczno-budowlany – część 1", "kanal": "Grupa Struktura"}),

dict(
 id="r2", tytul="Oznaczenia materiałów (szrafury) i dokładność oznaczeń",
 zajecia="zajęcia 1, 4.10",
 problem="Na przekroju materiał poznajesz po kreskowaniu. Prowadząca zapowiedziała wprost pytanie otwarte: „jak wygląda kreskowanie betonu niezbrojonego albo zbrojonego”. To kilka wzorów do nauczenia na pamięć.",
 egzamin="Przykładowe pytanie testu: „jak wygląda kreskowanie betonu niezbrojonego albo zbrojonego” (19.12, 01:23:33); wcześniej: „jak wygląda szrafura żelbetu” (6.12, 00:08:01).",
 teoria="""<p><b>Szrafura</b> (kreskowanie) dotyczy tylko elementów <b>przeciętych</b>. Wzory wg prezentacji (pełny katalog: norma PN-B-01030:2000):</p>""" + szrafury() + """
<p><b>Żelbet</b> — ukośne (45°) linie na przemian ciągła i przerywana; w AutoCAD-zie wzór <b>ANSI33</b>. <b>Beton niezbrojony</b> (i kamień) — ukośne linie przerywane. <b>Mur</b> z cegły/pustaków (często też stal) — zwykłe ukośne linie ciągłe; metal bywa też zaczerniony. <b>Piasek, podsypka, tynk, zaprawa</b> — kropki. <b>Izolacja termiczna</b> (styropian, wełna) — zygzak. <b>Izolacja przeciwwilgociowa</b> — gruba linia przerywana. <b>Teren</b> — bardzo gruba linia, czasem z delikatnym oznaczeniem ziemi.</p>
<p><b>Dokładność oznaczeń zależy od skali:</b> <b>umowne</b> (sam symbol) — 1:200 i mniejsze (1:500); <b>uproszczone</b> — 1:50 do 1:200, tu jest większość rysunków; <b>dokładne</b> — skale większe niż 1:50, czyli szczegóły. Na rzucie 1:200 ściany nie kreskujesz warstwami; na 1:50 pokazujesz, że jest warstwowa.</p>""",
 zapamietaj="<ul><li>żelbet = 45°, ciągła + przerywana na przemian (ANSI33)</li><li>beton niezbrojony = 45°, przerywane</li><li>mur = 45°, ciągłe</li><li>piasek/tynk = kropki; termika = zygzak; hydroizolacja = gruba przerywana</li><li>umowne ≤ 1:200 · uproszczone 1:50–1:200 · dokładne > 1:50</li></ul>",
 kroki_naglowek="Rysujemy krok po kroku",
 przyklad="Przekrój ściany fundamentowej: ława żelbetowa, ściana z bloczków, hydroizolacja, styropian, grunt.",
 kroki=[
  ("<b>Krok 1.</b> Obrys wszystkich przeciętych elementów — linia gruba.", W('ława, ściana, styropian → <i class="n">gruby obrys</i>')),
  ("<b>Krok 2.</b> Ława: żelbet.", W('<i class="n">45°, ciągła / przerywana na przemian</i>')),
  ("<b>Krok 3.</b> Ściana z bloczków: mur.", W('<i class="n">45°, same ciągłe</i> — kierunek inny niż w ławie, bo elementy się stykają')),
  ("<b>Krok 4.</b> Na styku ściany z gruntem — hydroizolacja; na zewnątrz — styropian.", W('<i class="n">gruba przerywana</i> + <i class="n">zygzak</i> w warstwie ocieplenia')),
  ("<b>Krok 5.</b> Teren: bardzo gruba linia na poziomie terenu.", W('<i class="n">━━━━ + krótkie ukośne kreseczki pod spodem</i>')),
 ],
 bledy=["Pomylenie żelbetu z betonem: żelbet ma linie ciągłe <b>i</b> przerywane, beton niezbrojony — tylko przerywane.",
        "Kreskowanie elementu, który jest tylko w widoku (nieprzecięty).",
        "Rysowanie warstw ściany na rzucie 1:200 — w tej skali wystarczy oznaczenie umowne."],
 pytania=[("Wzór ANSI33 w AutoCAD-zie to: A) piasek B) ziemia C) żelbet D) żwir", "<b>C</b> — żelbet."),
          ("Jak oznaczysz izolację przeciwwilgociową na przekroju?", "Grubą linią przerywaną (ok. 1–2 mm na wydruku)."),
          ("W jakich skalach stosuje się oznaczenia uproszczone? A) większych niż 1:50 B) 1:50–1:200 C) 1:500 i mniejszych D) tylko 1:1", "<b>B</b> — 1:50 do 1:200; to większość rysunków projektu.")],
 zadania_naglowek=ZAD_NAGL, zadania_opis=ZAD_OPIS,
 zadania=[("Narysuj w zeszycie trzy kwadraty 3 × 3 cm i zakreskuj: żelbet, beton niezbrojony, mur.", "Żelbet: ukośne 45° na przemian ciągła i przerywana. Beton: ukośne przerywane. Mur: ukośne ciągłe. Wszystkie obrysy grubo."),
          ("Na przekroju stropu ktoś narysował płytę żelbetową samymi ukośnymi kreskami przerywanymi. Co jest źle?", "To oznaczenie <b>betonu niezbrojonego</b>. Płyta żelbetowa: ukośne linie ciągłe i przerywane na przemian (ANSI33)."),
          ("Szczegół okapu ma być w skali 1:10. Jakie oznaczenia stosujesz?", "<b>Dokładne</b> (skala większa niż 1:50) — każda warstwa osobno, z właściwym kreskowaniem."),
          ("Naszkicuj ścianę trójwarstwową: tynk, mur, styropian, z prawidłowymi oznaczeniami.", "Tynk — kropki; mur — ukośne ciągłe; styropian — zygzak. Każda warstwa obrysowana grubo jako przecięta.")],
 wideo="rysunek-r2"),

dict(
 id="r3", tytul="Otwory, drzwi i okna na rzucie",
 zajecia="zajęcia 1 i 2, 4.10 · 18.10",
 problem="Rzut parteru to głównie ściany z dziurami: okna, drzwi, wnęki, bruzdy. Każda dziura ma swoją umowę rysunkową, a drzwi na rzucie prowadząca dała jako przykład pytania otwartego.",
 egzamin="Przykład pytania otwartego: „naszkicuj oznaczenie… drzwi na rzucie” (19.12, 01:23:51). Zasięg otwarcia „zawsze zgodnie z rzeczywistością” (18.10, 00:15:22).",
 teoria="""<p><b>Ściana przecięta</b> płaszczyzną rzutu — grubo i zakreskowana; to, co za płaszczyzną, cienko. <b>Otwór poniżej</b> płaszczyzny cięcia — linia kreskowa; <b>powyżej</b> (np. podciąg, nadproże, otwór nad płaszczyzną) — linia kreska–kropka. <b>Otwór w stropie</b> (wyłaz na strych) — prostokąt z przekątnymi; odkryty — linie cienkie, zakryty — co najmniej jedna grubsza.</p>
<p><b>Drzwi</b> rysujesz ze skrzydłem i łukiem otwarcia — zasięg musi być prawdziwy, żeby wyłapać kolizje (drzwi w wąskim korytarzu, lampa pod bramą garażową). Rodzaje: z progiem i bez, jedno- i dwuskrzydłowe, wahadłowe, przesuwne, harmonijkowe, obrotowe, podnoszone; balkonowe rysuje się jak zwykłe, różni je opis. <b>Okna</b>: w 1:200 i mniejszych sam otwór, w skalach roboczych rama i szkło.</p>""" + drzwi() + """
<p><b>Opis stolarki</b>: symbol w kółku (O1, D1) i obok szerokość × wysokość; szczegóły w zestawieniu stolarki. Powtarzalne: „O7 — 4 szt.”. <b>Bruzdy</b> opisujesz literą wg instalacji (kanalizacja, elektryka). <b>Wnęki</b> rysujesz jak otwory; o nadprożu nad większą wnęką decyduje konstruktor. <b>Przerwa dylatacyjna</b> (co ok. 20–30 m) — przerwa w rysunku, wypełnienie opisane odnośnikiem.</p>""",
 zapamietaj="<ul><li>otwór poniżej płaszczyzny → kreskowa; powyżej → kreska–kropka</li><li>otwór w stropie → prostokąt z przekątnymi</li><li>drzwi: skrzydło + łuk, zasięg jak w rzeczywistości</li><li>stolarka: symbol w kółku + szer. × wys.</li><li>wejście na poziomie terenu → strzałka zaczerniona; poniżej poziomu 0 → niezaczerniona</li></ul>",
 kroki_naglowek="Rysujemy krok po kroku",
 przyklad="Narysuj na rzucie drzwi jednoskrzydłowe 90 × 200 w ścianie murowanej (typowe pytanie otwarte).",
 kroki=[
  ("<b>Krok 1.</b> Ściana po obu stronach otworu — gruby obrys i kreskowanie muru.", W('▨▨▨▨ &nbsp;&nbsp;&nbsp;&nbsp; ▨▨▨▨')),
  ("<b>Krok 2.</b> Skrzydło: odcinek od zawiasu, prostopadle do ściany, długości szerokości otworu.", W('zawias → <i class="n">skrzydło 90 cm</i>')),
  ("<b>Krok 3.</b> Łuk cienką linią od końca skrzydła do drugiej ościeży — to zasięg otwarcia.", W('<i class="n">ćwiartka okręgu, promień = szerokość skrzydła</i>')),
  ("<b>Krok 4.</b> Opis: kółko z symbolem i wymiary.", drzwi()),
 ],
 bledy=["Łuk otwarcia narysowany „na oko” krótszy — zasięg ma pokazać prawdziwą kolizję.",
        "Okno z ramą i szybą na rzucie 1:200 — w tej skali sam otwór.",
        "Otwór nad płaszczyzną cięcia narysowany kreskową (to jest dla otworu <b>poniżej</b>)."],
 pytania=[("Jak oznaczysz na rzucie otwór znajdujący się powyżej płaszczyzny cięcia? A) linią kreskową B) linią kreska–kropka C) grubą ciągłą D) kropkową", "<b>B</b> — kreska–kropka. Poniżej płaszczyzny: kreskowa."),
          ("Co znaczy przy oknie zapis w kółku „O3” i obok „120 × 150”?", "Okno nr 3 z zestawienia stolarki, szerokość 120, wysokość 150 (cm)."),
          ("Jak na rzucie wygląda wyłaz na strych w stropie?", "Prostokąt (kwadrat) z przekątnymi.")],
 zadania_naglowek=ZAD_NAGL, zadania_opis=ZAD_OPIS,
 zadania=[("Narysuj w zeszycie drzwi dwuskrzydłowe 140 cm w ścianie, otwierane na zewnątrz pomieszczenia.", "Dwa skrzydła po 70 cm od obu ościeży, każde z łukiem o promieniu 70 cm, łuki spotykają się na środku otworu, po stronie zewnętrznej. Ściana gruba i zakreskowana."),
          ("Na rzucie korytarza dwie pary drzwi mają łuki, które na siebie nachodzą. Błąd rysunku czy projektu?", "Projektu — rysunek dobrze pokazał kolizję. Właśnie po to zasięg rysuje się zgodnie z rzeczywistością."),
          ("Na rzucie widać nadproże nad oknem narysowane linią kreskową. Co poprawić?", "Nadproże jest <b>nad</b> płaszczyzną rzutu → linia kreska–kropka."),
          ("Inwestor chce wnękę na grzejnik pod oknem w ścianie nośnej. Jak ją narysujesz i kto decyduje o nadprożu?", "Rysujesz jak otwór (krawędź wnęki cienko, przecięta ściana grubo), złożoną wnękę na osobnym widoku/detalu. O nadprożu decyduje konstruktor (mała wnęka zwykle nie wymaga, duża — tak).")],
 wideo="rysunek-r3",
 yt_dane={"yt_id": "d3QhyEEMRL4", "start_s": 660, "tytul": "Jak czytać projekt architektoniczno-budowlany – część 1", "kanal": "Grupa Struktura"}),

dict(
 id="r4", tytul="Schody, spadki, kondygnacje i poziomy",
 zajecia="zajęcia 2, 18.10",
 problem="Cztery rzeczy, przy których prowadząca mówiła „proszę zapamiętać”: wzór 2h + s, różnica kondygnacja–piętro, kierunek strzałek spadku i poziom ±0,00 z rzędną. To najpewniejsze pytania testu.",
 egzamin="„2H + S 0,6–0,65 to jest rzecz, którą pamięta chyba każdy ze studiów i proszę Państwa też zapamiętać” (18.10, 00:44:00). „Proszę zapamiętać, jaka jest różnica pomiędzy piętrem a kondygnacją” (00:49:01). Brak ±0,00 z rzędną to „duży błąd” (00:55:05).",
 teoria="""<p><b>Schody</b> na rzucie: strzałka od poziomu, na którym jesteś, w kierunku ruchu (w górę — strzałka w górę biegu). Opis <b>11 / 160 / 300</b> = liczba stopni / wysokość stopnia h [mm] / szerokość (głębokość) stopnia s [mm]. Warunek wygody: <b>2h + s = 0,60–0,65 m</b>, wszystkie stopnie jednakowe. Maks. wysokość stopnia z warunków technicznych podana na zajęciach: przedszkole 15 cm, dom jednorodzinny 19 cm. <b>Szerokość stopnia</b> (miejsce na stopę) ≠ <b>szerokość biegu</b> (szerokość schodów).</p>""" + schody() + """
<p><b>Spadki</b>: element komunikacyjny (schody, pochylnia) — strzałka w kierunku ruchu człowieka, czyli w górę; element odprowadzający wodę (dach, chodnik, skarpa) — strzałka w kierunku spływu, czyli w dół. Pochylnię opisujesz strzałką i wartością spadku.</p>
<p><b>Kondygnacja ≠ piętro</b>: parter (piętro 0) to kondygnacja 1, piwnica — kondygnacja −1. <b>Poziom ±0,00</b> (zwykle posadzka parteru) podajesz zawsze z rzędną n.p.m., np. ±0,00 = 200,00, i z układem wysokości (na zajęciach: Kronsztadt 86 i Amsterdam — obecny, na bazie Amsterdamu, to PL-EVRF2007-NH). Na rzutach rzędne przy znaku × albo w kółku.</p>""",
 zapamietaj="<ul><li>2h + s = 0,60–0,65 m</li><li>11 / 160 / 300 = stopnie / h / s</li><li>komunikacja → strzałka w kierunku ruchu; woda → w kierunku spływu</li><li>parter = kondygnacja 1, piwnica = −1</li><li>±0,00 = rzędna n.p.m. — na każdym rysunku</li></ul>",
 kroki_naglowek="Liczymy krok po kroku",
 przyklad="Parter–piętro: różnica posadzek 2,90 m. Dobierz stopnie i zapisz opis schodów.",
 kroki=[
  ("<b>Krok 1.</b> Załóż liczbę stopni i policz wysokość.", W('2900 / 17 = <i class="n">170,6 mm</i> — poniżej 19 cm, OK')),
  ("<b>Krok 2.</b> Z warunku 2h + s ≈ 0,63 m wylicz szerokość stopnia.", W('s ≈ 630 − 2 · 171 = <i class="n">288 mm → przyjmij 290</i>')),
  ("<b>Krok 3.</b> Sprawdź warunek.", W('2 · 171 + 290 = <i class="n">632 mm ∈ ⟨600; 650⟩ ✓</i>')),
  ("<b>Krok 4.</b> Opis na rzucie (strzałka w górę z parteru):", W('<i class="n">17 / 171 / 290</i>')),
 ],
 bledy=["Strzałka spadku dachu „w górę” — dla wody zawsze w kierunku spływu.",
        "Parter nazwany kondygnacją 0 — wg zajęć to kondygnacja 1.",
        "Rysunek z ±0,00 bez rzędnej n.p.m. i bez układu wysokości.",
        "Mylenie szerokości stopnia z szerokością biegu."],
 pytania=[("W jakim zakresie musi być 2h + s? A) 0,50–0,55 m B) 0,60–0,65 m C) 0,65–0,70 m D) 0,55–0,60 m", "<b>B</b> — 0,60–0,65 m."),
          ("Którą kondygnacją jest piwnica? A) 0 B) 1 C) −1 D) −2", "<b>C</b> — kondygnacje liczysz od terenu: parter 1, piwnica −1."),
          ("W którą stronę rysujesz strzałkę spadku chodnika?", "W kierunku spływu wody (w dół).")],
 zadania_naglowek=ZAD_NAGL, zadania_opis=ZAD_OPIS,
 zadania=[("Schody: h = 20 cm, s = 25 cm. Dobre do domu jednorodzinnego?", "2 · 20 + 25 = 65 cm — warunek na granicy, ale h = 20 cm przekracza 19 cm podane dla domu jednorodzinnego. <b>Nie.</b>"),
          ("Opis „14 / 175 / 280” — rozpisz i sprawdź wygodę.", "14 stopni, h = 175 mm, s = 280 mm; 2 · 175 + 280 = 630 mm. <b>Mieści się.</b> Wysokość kondygnacji ≈ 14 · 175 = 2450 mm."),
          ("Na rzucie piwnicy strzałka schodów prowadzi w dół, z opisem „w dół”. Co jest źle?", "Strzałka idzie od poziomu, na którym jesteś: z piwnicy schody prowadzą <b>w górę</b>, więc strzałka w górę biegu. W dół — na rzucie parteru przy schodach do piwnicy."),
          ("Rysunek ma tylko „±0,00”. Co dopisać?", "Rzędną n.p.m. (np. ±0,00 = 112,45) i układ wysokości — bez tego rysunek nie ma odniesienia do rzeczywistości."),
          ("Narysuj w zeszycie strzałki spadków: pochylnia przy wejściu, dach jednospadowy, opaska wokół domu.", "Pochylnia — strzałka w górę (kierunek wchodzenia) + spadek; dach i opaska — strzałki w kierunku spływu wody, od budynku na zewnątrz dla opaski.")],
 wideo="rysunek-r4",
 yt_dane={"yt_id": "d3QhyEEMRL4", "start_s": 960, "tytul": "Jak czytać projekt architektoniczno-budowlany – część 1", "kanal": "Grupa Struktura"}),

dict(
 id="r5", tytul="Odnośniki, osie, numeracja i pismo techniczne",
 zajecia="zajęcia 2, 18.10",
 problem="Rysunek „mówi” opisami: strzałka z tekstem, odnośnik warstw stropu, kółko ze szczegółem, osie w kółkach. Każda z tych rzeczy ma swoją umowę — i każda może być pytaniem ABCD.",
 egzamin="Test ma pytania z prezentacji z początku semestru (6.12, 00:08:01) — ta część to slajdy z 18.10.",
 teoria="""<p><b>Linia odniesienia</b>: zakończona <b>grotem</b> (strzałką) wskazuje <b>krawędź</b> elementu, zakończona <b>kropką</b> wewnątrz — <b>cały element</b>. Może być łamana (żeby nie przecinać rysunku) i zbiorcza (kilka strzałek do jednej poziomej linii z opisem).</p>
<p><b>Odnośnik wielowarstwowy</b> (stropy, ściany): kolejność opisu = rzeczywista kolejność warstw. Warstwy poziome — od <b>najwyższej</b>; pionowe — na górze opisu warstwa z <b>lewej</b> strony przekroju. Gdy brak miejsca, na rysunku tylko litera, opis z boku.</p>
<p><b>Odniesienie szczegółu</b>: fragment w kółku i odesłanie „Szczegół A” (litera lub cyfra rzymska) — detal na boku arkusza albo innym rysunku. <b>Osie modularne</b>: linia kreska–kropka, symbol w kółku na końcu; zwykle osie pionowe cyframi, poziome literami; wymiary rozstawu osi na zewnątrz rysunku. <b>Numeracja pomieszczeń</b> (PN-B-01025:2004): od wejścia głównego zgodnie z ruchem wskazówek zegara (w praktyce rzadko przestrzegana). <b>Północ</b> zaznaczasz na rzutach i rysunkach, gdzie liczy się orientacja.</p>
<p><b>Pismo techniczne</b>: wysokości 2,5 / 3,5 / 5 / 7 / 10 mm, najczęściej 5 i 2,5; odmiana prosta albo pochyła (75°). Tytuły (RZUT PARTERU, PRZEKRÓJ A–A) wielkimi literami i wyższe; opisy odnośników — niższe.</p>""",
 zapamietaj="<ul><li>grot = krawędź, kropka = cały element</li><li>warstwy poziome od góry; pionowe — na górze lewa strona</li><li>osie: kreska–kropka, symbol w kółku, pionowe cyfry, poziome litery</li><li>pismo: 2,5 · 3,5 · 5 · 7 · 10 mm; pochyłe 75°</li><li>numeracja pomieszczeń: od wejścia, zgodnie z zegarem</li></ul>",
 kroki_naglowek="Rysujemy krok po kroku",
 przyklad="Opisz odnośnikiem strop: płytki 1 cm, wylewka 5 cm, styropian 5 cm, płyta żelbetowa 18 cm, tynk 1 cm.",
 kroki=[
  ("<b>Krok 1.</b> Linia odniesienia przechodzi przez wszystkie warstwy, zakończona kropką lub grotem.", W('│ przez całą grubość stropu')),
  ("<b>Krok 2.</b> Warstwy poziome — zaczynasz od najwyższej.", W('<i class="n">1. płytki ceramiczne 1 cm</i>')),
  ("<b>Krok 3.</b> Dalej w dół, w kolejności rzeczywistej.", W('2. wylewka 5 cm · 3. styropian 5 cm · <i class="n">4. płyta żelbetowa 18 cm</i>')),
  ("<b>Krok 4.</b> Ostatnia — najniższa.", W('<i class="n">5. tynk 1 cm</i>')),
 ],
 bledy=["Opis stropu od dołu (od tynku) — warstwy poziome zawsze od najwyższej.",
        "Grot tam, gdzie chodzi o cały element (powinna być kropka wewnątrz).",
        "Wymiary rozstawu osi wrzucone do środka rzutu — idą na zewnątrz."],
 pytania=[("Co oznacza zakończenie linii odniesienia kropką wewnątrz elementu? A) krawędź B) cały element C) oś D) poziom", "<b>B</b> — cały element; grot wskazuje krawędź."),
          ("Jakie wysokości pisma technicznego podała prowadząca?", "2,5 / 3,5 / 5 / 7 / 10 mm — najczęściej 5 i 2,5."),
          ("Jak najczęściej oznacza się osie pionowe? A) literami B) cyframi C) kolorami D) bez oznaczeń", "<b>B</b> — cyframi; poziome literami (nie zawsze).")],
 zadania_naglowek=ZAD_NAGL, zadania_opis=ZAD_OPIS,
 zadania=[("Odnośnik ściany zewnętrznej (od wnętrza w lewo na przekroju): tynk, pustak 25, styropian 15, tynk cienkowarstwowy. W jakiej kolejności piszesz opis?", "Na górze warstwa z <b>lewej</b> strony przekroju, dalej w prawo — kolejność taka, jak leżą warstwy, zaczynając od lewej."),
          ("Narysuj w zeszycie siatkę osi 3 × 2 i oznacz ją.", "Linie kreska–kropka; na końcach kółka z symbolami: osie pionowe 1, 2, 3, poziome A, B; wymiary rozstawu na zewnątrz siatki."),
          ("Na rysunku przy dachu jest kółko z „II”. Co to znaczy i gdzie szukasz?", "Odniesienie szczegółu nr II — detal narysowany na boku arkusza albo na innym rysunku (np. krokiew–murłata–gzyms)."),
          ("Tytuł „rzut parteru” napisano małymi literami 2,5 mm. Popraw.", "Wielkimi literami i wyższym pismem (np. 5 lub 7 mm): RZUT PARTERU.")],
 wideo="rysunek-r5"),

dict(
 id="r6", tytul="Arkusz: formaty, ramka, tabliczka, składanie",
 zajecia="zajęcia 2, 18.10",
 problem="Każdy rysunek siedzi na arkuszu z ramką i tabliczką. Na teście to pytania „gdzie jest tabliczka”, „co w niej musi być”, „jaki wymiar ma A3” — łatwe punkty, jeśli raz to sobie ułożysz.",
 egzamin="Test z prezentacji z początku semestru (6.12, 00:08:01). Ramka „powinna się znaleźć na każdym rysunku”, tabliczka po złożeniu zawsze na wierzchu (18.10, 01:31:01).",
 teoria="""<p><b>Formaty ISO serii A</b> (mm): A0 841 × 1189 · A1 594 × 841 · A2 420 × 594 · A3 297 × 420 · A4 210 × 297. Każdy następny to połowa poprzedniego (krótszy bok staje się dłuższym bokiem mniejszego). <b>Arkusz niestandardowy</b> (długie mosty, drogi): krótszy wymiar musi być z szeregu A, czyli równy szerokości rolki plotera (297, 420, 594…), długość dowolna — najlepiej co 10 cm.</p>
<p><b>Elementy arkusza</b>: linia obcięcia, <b>ramka</b> (zawsze), pole rysunku, część tekstowa (uwagi, objaśnienia — zwykle nad tabliczką), tabelka zmian, czasem rysunek orientacyjny z północą, <b>tabliczka rysunkowa</b> — najczęściej w prawym dolnym rogu.</p>
<p><b>Tabliczka</b> zawiera: numer i tytuł rysunku, właściciela praw, autora (projektant, asystent), sprawdzającego, inwestora (zamawiającego), nazwę inwestycji, skalę, firmę (nazwa, adres, logo), datę i <b>podpisy</b>. Jej wygląd zależy od biura — zawartość jest stała. Rysunki składa się do <b>A4</b> (ręcznie albo składarką) tak, żeby tabliczka była <b>na wierzchu, licem do góry</b>.</p>""",
 zapamietaj="<ul><li>A4 210 × 297, A3 297 × 420, A2 420 × 594, A1 594 × 841, A0 841 × 1189</li><li>ramka — zawsze</li><li>tabliczka — prawy dolny róg, po złożeniu na wierzchu</li><li>w tabliczce: nr, tytuł, skala, autor, sprawdzający, inwestor, inwestycja, podpisy</li><li>arkusz niestandardowy: krótszy bok z szeregu A</li></ul>",
 kroki_naglowek="Krok po kroku",
 przyklad="Rzut 12 × 9 m w skali 1:100 — dobierz arkusz.",
 kroki=[
  ("<b>Krok 1.</b> Przelicz wymiary na papier.", W('12 m / 100 = 120 mm; 9 m / 100 = <i class="n">90 mm</i>')),
  ("<b>Krok 2.</b> Doliczasz wymiary zewnętrzne, osie, opisy, tabliczkę — zapas po kilka cm.", W('ok. <i class="n">200 × 160 mm</i> potrzebnego pola')),
  ("<b>Krok 3.</b> Sprawdzasz formaty od najmniejszego.", W('A4 (210 × 297) — ciasno z tabliczką → <i class="n">A3 (297 × 420)</i>')),
  ("<b>Krok 4.</b> Tabliczka w prawym dolnym rogu, przy składaniu do A4 — na wierzchu.", W('<i class="n">A3, 1:100, tabliczka PD</i>')),
 ],
 bledy=["Arkusz o wymiarach 500 × 1800 mm — krótszy bok nie pasuje do rolki plotera (powinien być np. 420 albo 594).",
        "Złożony rysunek z tabliczką w środku paczki — nie da się znaleźć arkusza w teczce.",
        "Rysunek bez ramki albo bez podpisów w tabliczce."],
 pytania=[("Wymiary arkusza A3 to: A) 210 × 297 B) 297 × 420 C) 420 × 594 D) 594 × 841", "<b>B</b> — 297 × 420 mm."),
          ("Gdzie musi być tabliczka po złożeniu arkusza do A4?", "Na wierzchu, licem do góry (zwykle prawy dolny róg arkusza)."),
          ("Który wymiar niestandardowego arkusza musi zostać z szeregu A i dlaczego?", "Krótszy — musi odpowiadać szerokości rolki plotera, żeby dało się wydrukować.")],
 zadania_naglowek=ZAD_NAGL, zadania_opis=ZAD_OPIS,
 zadania=[("Narysuj w zeszycie (w skali 1:5) arkusz A3 z ramką, polem tekstowym i tabliczką.", "Prostokąt 59,4 × 84 mm, ramka wewnątrz, tabliczka w prawym dolnym rogu, pole uwag nad tabliczką."),
          ("Wypisz z pamięci 8 pozycji tabliczki rysunkowej.", "Numer rysunku, tytuł, skala, autor/projektant, sprawdzający, inwestor, nazwa inwestycji, firma (nazwa, adres, logo), data, podpisy (wystarczy 8 z tych)."),
          ("Tabliczka zawiera: tytuł, skalę, logo firmy. Czego brakuje najbardziej?", "Podpisów osób, które wykonały i sprawdziły rysunek — prowadząca nazwała je „najważniejsze”. Do tego numer rysunku, inwestor, nazwa inwestycji."),
          ("Rzut 20 × 14 m w 1:50. Jaki arkusz?", "Na papierze 400 × 280 mm + wymiary i tabliczka → co najmniej <b>A2</b> (420 × 594).")],
 wideo="rysunek-r6",
 yt_dane={"yt_id": "1d7tHDUvyKE", "start_s": 62, "tytul": "Podziałka i format arkusza rysunku technicznego", "kanal": "Student nie czarodziej, pomoc mieć musi"}),

dict(
 id="r7", tytul="Linie: rodzaje i grubości",
 zajecia="zajęcia 2 i 6, 18.10 · 19.12",
 problem="„Do czego służy linia ciągła cienka?” — to dosłowny przykład pytania z testu. Rodzaj linii mówi, co rysujesz (krawędź, oś, niewidoczne), grubość — czy element jest przecięty.",
 egzamin="„Pytania będą w stylu… to zaznaczamy za pomocą grubej linii ciągłej” (19.12, 01:23:07); „do czego służy linia ciągła cienka, do oznaczenia jakich elementów służy taka linia” (6.12, 00:08:01).",
 teoria="""<p>Rodzaje linii z prezentacji: ciągła, kreskowa, kreskowa z odstępami, długa kreska–kropka (punktowa), długa kreska–dwie kropki (dwupunktowa), z trzema kropkami, kropkowa, długa–krótka kreska. Grubości są trzy: <b>cienka, gruba, bardzo gruba</b> (stosunek 1 : 2 : 4). Gruba bywa ciągła albo punktowa; bardzo gruba — zwykle tylko ciągła.</p>""" + linie() + """
<p><b>Do czego</b> (rysunek budowlany): <b>ciągła bardzo gruba / gruba</b> — zarysy elementów przeciętych (ściany na rzucie i przekroju), teren; <b>ciągła cienka</b> — krawędzie widoczne w widoku za płaszczyzną, linie wymiarowe i pomocnicze, linie odniesienia, kreskowanie; <b>kreskowa</b> — krawędzie niewidoczne i elementy poniżej płaszczyzny cięcia (gruba kreskowa — izolacja przeciwwilgociowa); <b>punktowa cienka</b> — osie i linie symetrii; <b>punktowa gruba</b> — ślad płaszczyzny przekroju; kreska–kropką prowadząca oznacza też elementy nad płaszczyzną cięcia (podciągi, otwory); <b>dwupunktowa</b> — skrajne położenia części ruchomych, kontury elementów przyległych.</p>
<p>W AutoCAD-zie prowadząca ustawiła: przekroje i oznaczenia przekroju <b>0,5 mm</b>, widok i przerywana <b>0,25</b>, wymiary <b>0,13</b> (opisy 0,18). Przerywane i osie mają się przecinać <b>na kreskach</b>, nie w przerwie.</p>""",
 zapamietaj="<ul><li>3 grubości: cienka : gruba : bardzo gruba = 1 : 2 : 4</li><li>gruba ciągła = przecięte; cienka ciągła = widok, wymiary, odniesienia, kreskowanie</li><li>kreskowa = niewidoczne / poniżej płaszczyzny</li><li>punktowa cienka = osie; punktowa gruba = ślad przekroju</li><li>AutoCAD prowadzącej: 0,5 / 0,25 / 0,13</li></ul>",
 kroki_naglowek="Krok po kroku",
 przyklad="Rzut pokoju: przypisz linie do elementów.",
 kroki=[
  ("<b>Krok 1.</b> Ściany przecięte płaszczyzną rzutu.", W('<i class="n">ciągła gruba (0,5)</i> + kreskowanie cienką')),
  ("<b>Krok 2.</b> Parapet i krawędzie widoczne pod płaszczyzną.", W('<i class="n">ciągła cienka</i>')),
  ("<b>Krok 3.</b> Podciąg nad pokojem (nad płaszczyzną).", W('<i class="n">kreska–kropka</i>')),
  ("<b>Krok 4.</b> Osie ścian nośnych.", W('<i class="n">punktowa cienka</i> + symbol w kółku')),
  ("<b>Krok 5.</b> Wymiary i opisy.", W('<i class="n">ciągła cienka (0,13)</i>')),
 ],
 bledy=["Linia wymiarowa grubą kreską — wymiary zawsze cienko.",
        "Oś narysowana kreskową zamiast kreska–kropka.",
        "Przecięcie dwóch osi w przerwie albo w kropce — mają się przecinać na kreskach."],
 pytania=[("Linią ciągłą cienką rysujesz: A) zarys ścian przeciętych B) linie wymiarowe i odniesienia C) osie D) krawędzie niewidoczne", "<b>B</b> — także kreskowanie i krawędzie w widoku."),
          ("Jaką linią rysuje się osie modularne?", "Cienką punktową (kreska–kropka), z symbolem w kółku."),
          ("Ile grubości linii stosuje się na rysunku i która bywa tylko ciągła?", "Trzy: cienka, gruba, bardzo gruba; bardzo gruba — zwykle tylko ciągła.")],
 zadania_naglowek=ZAD_NAGL, zadania_opis=ZAD_OPIS,
 zadania=[("Narysuj w zeszycie siedem linii z tabelki (bez podglądania) i podpisz zastosowanie każdej.", "Porównaj z rysunkiem w „Teorii”: bardzo gruba/gruba ciągła — przecięte; cienka ciągła — wymiary, widok; kreskowa — niewidoczne; punktowa — osie; punktowa gruba — ślad przekroju; dwupunktowa — położenia skrajne."),
          ("Na przekroju ściana przecięta i ściana w widoku mają tę samą grubość linii. Co jest źle?", "Przecięta — gruba (i zakreskowana), w widoku — cienka. Inaczej nie odróżnisz, co jest cięte."),
          ("Kolega narysował krawędzie niewidoczne kropkową. Poprawnie?", "Nie — krawędzie niewidoczne rysuje się linią <b>kreskową</b>."),
          ("Ustawiasz warstwy w AutoCAD-zie: przekrój, widok, wymiary. Jakie grubości dała prowadząca?", "Przekrój 0,5 mm, widok 0,25 mm, wymiary 0,13 mm.")],
 wideo="rysunek-r7",
 yt_dane={"yt_id": "K8FkBu32Zeo", "start_s": 60, "tytul": "Rodzaje linii w rysunku technicznym #4", "kanal": "Pi-stacja Technika"}),

dict(
 id="r8", tytul="AutoCAD: start, mysz, snapy, jednostki",
 zajecia="zajęcia 3, 7.11",
 problem="Program na dwa lata studiów (Rysunek I, II, III). Na teście raczej go nie będzie, ale bez tych kilku nawyków projekt domu w sem. 2 będzie męką.",
 egzamin="„Ortho Mode F8 to jest bardzo fajne polecenie i proszę go też zapamiętać” (7.11, 00:31:23). Mysz to „must have”, touchpad się nie nadaje.",
 teoria="""<p><b>Szablon</b>: acadISO (metryczny). <b>Model</b> — jedna nieskończona przestrzeń z układem X, Y, Z; <b>arkusze (Layouty)</b> — dowolnie wiele, do wydruku. <b>Pasek poleceń</b> (Ctrl+9) trzymaj otwarty — tam są podpowiedzi. Skróty: L = LINE, potwierdzasz Enterem lub spacją; spacja bez polecenia powtarza ostatnie. W polskiej wersji angielskie polecenie wpiszesz z podkreśleniem: <b>_LINE</b>.</p>
<p><b>Mysz</b>: kółko — zoom; wciśnięte kółko — przesuwanie; Shift + wciśnięte kółko — obrót; dwuklik kółkiem — zoom do wszystkiego. <b>F8 Orto</b> — tylko kierunki X i Y. <b>F3 Object Snap</b> — przyciąganie do punktów charakterystycznych (koniec □, środek △, przecięcie, prostopadły, styczny…); prowadząca włącza wszystkie oprócz „najbliższy”. <b>F9</b> — przyciąganie do siatki (domyślnie 10 × 10). <b>F12</b> — dynamiczne wprowadzanie; współrzędne bezwzględne poprzedzasz <b>#</b>. Ctrl+1 — właściwości.</p>
<p><b>Zaznaczanie</b>: ramka od lewej do prawej (niebieska) łapie tylko obiekty w całości w środku; od prawej do lewej (zielona) — wszystko, co przetnie. <b>Jednostki są umowne</b>: rysujesz zawsze <b>1:1</b> i sam decydujesz, czy 1 = 1 m, 1 cm czy 1 mm (drogowcy — m, kubatura — cm, mosty — m lub mm). Separator dziesiętny to kropka.</p>""",
 zapamietaj="<ul><li>F8 orto · F3 snapy · F9 siatka · F12 dynamiczne · Ctrl+9 pasek poleceń · Ctrl+1 właściwości</li><li>niebieska ramka (L→P) = w całości; zielona (P→L) = przecina</li><li>rysujesz 1:1, jednostkę wybierasz świadomie</li><li>1 m = 1 (m) = 100 (cm) = 1000 (mm)</li></ul>",
 kroki_naglowek="Krok po kroku",
 przyklad="Narysuj prostokąt pokoju 4,20 × 3,60 m, rysując w centymetrach.",
 kroki=[
  ("<b>Krok 1.</b> Jednostka: centymetry, więc długości to liczby w cm.", W('4,20 m → <i class="n">420</i>; 3,60 m → <i class="n">360</i>')),
  ("<b>Krok 2.</b> Włącz orto (F8) i snapy (F3). Polecenie L, Enter, klik pierwszego punktu.", W('L ⏎ · <i class="n">F8 on</i>')),
  ("<b>Krok 3.</b> Kursor w prawo, wpisz długość.", W('<i class="n">420 ⏎</i> · w górę <i class="n">360 ⏎</i> · w lewo <i class="n">420 ⏎</i>')),
  ("<b>Krok 4.</b> Zamknij figurę opcją Zamknij (C) — snap dociągnie do pierwszego punktu.", W('<i class="n">C ⏎</i>')),
 ],
 bledy=["Rysowanie „w skali 1:100” w modelu — w modelu zawsze 1:1, skalę ustawiasz przy wydruku.",
        "Przecinek jako separator dziesiętny (4,2) — AutoCAD chce kropki (4.2); przecinek rozdziela współrzędne x,y.",
        "Snap F9 włączony przy rysunku w milimetrach w skali tysięcy — krok 10 jest niewidoczny i kursor „skacze”."],
 pytania=[("Który klawisz włącza tryb orto? A) F3 B) F8 C) F9 D) F12", "<b>B</b> — F8."),
          ("Ramka przeciągnięta od prawej do lewej zaznacza: A) tylko obiekty w całości w ramce B) wszystko, co przetnie C) tylko polilinie D) całą warstwę", "<b>B</b> — zielona, przecinająca."),
          ("Ile modeli i arkuszy może mieć jeden plik?", "Jeden model, dowolnie wiele arkuszy (Layoutów).")],
 zadania_naglowek="Ćwiczenia przy komputerze", zadania_opis="Zrób w AutoCAD-zie, potem porównaj z opisem. Zrzut ekranu + „sprawdź” w rozmowie 18 = ocena.",
 zadania=[("Narysuj linię 1 m, raz w metrach, raz w milimetrach. Jakie liczby wpiszesz?", "1 (metry) i 1000 (milimetry). Model jest ten sam, różni się tylko umowa."),
          ("Kolega nie widzi narysowanej kreski 5 mm w pliku w metrach. Co wpisał i co zrobić?", "Długość 0.005; jest, tylko mała. Dwuklik kółkiem (zoom do wszystkiego) albo przybliż."),
          ("Zaznacz trzy linie, z których jedna wystaje poza ramkę, tak żeby złapać tylko dwie całe.", "Ramka od lewej do prawej (niebieska) — złapie tylko obiekty w całości."),
          ("Wpisz w polskiej wersji polecenie linii po angielsku.", "<b>_LINE</b> (podkreślenie + pełna nazwa).")],
 wideo="rysunek-r8",
 yt_dane={"yt_id": "06vdF9X6FYc", "start_s": 120, "tytul": "AutoCAD dla początkujących – pierwsze kroki", "kanal": "techtutor pl"}),

dict(
 id="r9", tytul="AutoCAD: polilinia, kreskowanie, modyfikacje",
 zajecia="zajęcia 4–5, 6.12",
 problem="Ściany, obrysy i warstwy izolacji rysujesz polilinią, przekroje kreskujesz szrafurą. Dwie pułapki: szerokość polilinii to nie grubość linii, a kreskowanie w złej skali wygląda na białe.",
 egzamin="„Warstwy są bardzo ważne… warstw trzeba pilnować” (6.12, 01:13:01) — nie przyzwyczajaj się do ustawiania grubości pojedynczym elementom. Skrótów nie musisz znać na pamięć — masz wiedzieć, gdzie szukać.",
 teoria="""<p><b>Polilinia (PL)</b> to jeden obiekt z segmentów prostych i łukowych: zaznaczasz jednym kliknięciem, w Właściwościach widzisz <b>łączną długość i pole</b> (przydatne do przedmiarów). Gripy (niebieskie uchwyty) pozwalają przesunąć, dodać i usunąć wierzchołek, zamienić segment na łuk. Prostokąt (REC) też jest polilinią. EXPLODE rozbija ją na linie, JOIN łączy z powrotem.</p>
<p><b>Szerokość polilinii</b> to wymiar w jednostkach rysunku — „zostaje 10 jednostek”, jak mówiła prowadząca, więc na papierze rośnie i maleje razem ze skalą wydruku (przydaje się np. do warstwy izolacji). <b>Grubość linii (lineweight)</b> to grubość pisaka w mm na wydruku — przy wydruku dopasowuje się tak, żeby na papierze była taka, jak ustawiłeś; na modelu widać ją dopiero od <b>0,30 mm</b> i po włączeniu podglądu (LWDISPLAY). Grubości ustawiasz przez warstwy, nie obiekt po obiekcie.</p>
<p><b>Kreskowanie</b>: wskazujesz punkt wewnątrz obszaru albo zaznaczasz obiekty granicy. Wzór (ANSI33 = żelbet, są piaski, ziemia, żwir), kolor „użyj bieżącego”, kąt i <b>skala</b> — za mała daje jednolitą plamę/biel, wpisz np. 10 lub 100. Kreskowanie <b>skojarzone</b> dopasowuje się do zmiany granicy. Match Properties kopiuje ustawienia z gotowej szrafury.</p>
<p><b>Modyfikacje</b>: MOVE i COPY od punktu bazowego, ROTATE, MIRROR, TRIM/EXTEND, <b>FILLET (F) z R = 0</b> — łączy dwie linie w ostry narożnik, CHAMFER (fazuj, dwie odległości), STRETCH (rozciąga to, co przetnie zielona ramka; co w całości — przesuwa), SCALE. Ctrl+Z cofa, spacja powtarza polecenie.</p>""",
 zapamietaj="<ul><li>polilinia = jeden obiekt + długość i pole</li><li>szerokość polilinii = jednostki rysunku; lineweight = mm na papierze (widoczny od 0,30)</li><li>kreskowanie białe/pełne → zmień skalę</li><li>FILLET R = 0 → ostry narożnik</li><li>grubości przez warstwy</li></ul>",
 kroki_naglowek="Krok po kroku",
 przyklad="Zakreskuj przekrój ściany żelbetowej 30 × 200 (rysunek w cm).",
 kroki=[
  ("<b>Krok 1.</b> Obrys ściany polilinią zamkniętą (REC albo PL + C).", W('REC ⏎ · <i class="n">@30,200</i>')),
  ("<b>Krok 2.</b> Kreskowanie, punkt wewnątrz obrysu.", W('HATCH · klik w środek → <i class="n">obszar wybrany</i>')),
  ("<b>Krok 3.</b> Wzór i kolor.", W('<i class="n">ANSI33</i> · kolor: użyj bieżącego')),
  ("<b>Krok 4.</b> Jeśli wygląda na pełną plamę — zwiększ skalę.", W('skala 1 → <i class="n">10</i> (sprawdź, czy widać kreski)')),
 ],
 bledy=["Pogrubienie ściany przez szerokość polilinii zamiast warstwy z grubością — na wydruku w innej skali wyjdzie źle.",
        "Kreskowanie „nie działa”, bo obszar nie jest zamknięty (szczelina między liniami).",
        "Zmiana koloru i grubości pojedynczym obiektom zamiast warstwie."],
 pytania=[("Dlaczego kreskowanie może wyglądać na jednolicie białe? A) gradient B) zbyt mała skala C) wyłączona warstwa D) za duży kąt", "<b>B</b> — kreski zlewają się; zwiększ skalę."),
          ("Co robi FILLET z promieniem 0?", "Łączy dwie linie w ostry narożnik (przycina lub wydłuża obie)."),
          ("Wymień dwie zalety polilinii nad osobnymi liniami.", "Jeden obiekt o wspólnych właściwościach; widoczna łączna długość i pole.")],
 zadania_naglowek="Ćwiczenia przy komputerze", zadania_opis="Zrób w AutoCAD-zie, potem porównaj z opisem. Zrzut ekranu + „sprawdź” w rozmowie 18 = ocena.",
 zadania=[("Narysuj polilinią obrys pokoju w kształcie L i odczytaj pole w Ctrl+1.", "Polilinia zamknięta → Właściwości pokazują Area i Length; pole w jednostkach² (w cm² podziel przez 10 000, żeby mieć m²)."),
          ("Dwie linie ściany nie stykają się w narożniku. Jak je połączyć jednym poleceniem?", "F (FILLET), promień 0, kliknij obie linie."),
          ("Zakreskuj prostokąt piaskiem, potem przesuń jego wierzchołek gripem. Co się stało ze szrafurą?", "Skojarzona — dopasowała się do nowej granicy; nieskojarzona — została w starym miejscu."),
          ("Ustaw polilinii szerokość 10 i zmień skalę wydruku. Co się dzieje z jej grubością na papierze?", "Szerokość 10 jednostek rysunku jest „fizyczna” — na papierze zmienia się razem ze skalą rysunku, w przeciwieństwie do lineweight, który ma stałą grubość w mm.")],
 wideo="rysunek-r9",
 yt_dane={"yt_id": "0R6GUnL45j8", "start_s": 60, "tytul": "AutoCAD – podstawy – figury geometryczne: polilinia", "kanal": "techtutor pl"}),

dict(
 id="r10", tytul="AutoCAD: warstwy, typy linii, style tekstu",
 zajecia="zajęcia 6, 19.12",
 problem="Warstwa to szuflada na elementy jednego rodzaju: przekrój, widok, osie, wymiary. Zmienisz grubość szuflady — zmienią się setki linii naraz. Prowadząca o warstwach „będzie przypominać cały czas”.",
 egzamin="„Proszę pilnować, żeby kolorki, grubości i typ linii był taki jak warstwa” (19.12, 00:53:01). Nic nie rysuj na warstwie 0 (01:00:00).",
 teoria="""<p>Warstwa ma <b>kolor, typ linii, grubość, przezroczystość</b> i przełączniki: <b>wyłącz, zamroź, zablokuj, nie drukuj</b>. Obiekty mają mieć właściwości <b>„JakWarstwa” (ByLayer)</b> — jeśli potrzebujesz innego koloru czy grubości, zrób nową warstwę, nie zmieniaj obiektu. Aktywną warstwę widzisz na wstążce, we Właściwościach i w menedżerze (Make Current; Match Layer przenosi obiekt na warstwę wskazanego).</p>
<p>Zestaw startowy prowadzącej: <b>przekrój, widok, przerywana, osie, opisy, wymiary, kreskowanie</b> i <b>_help</b> (pomocnicza, z podkreśleniem, żeby była na górze listy; ustawiona jako niedrukowana). Grubości: przekrój 0,5; widok i przerywana 0,25; wymiary 0,13; opisy 0,18. Typy linii bierz z grupy <b>ACAD_ISO</b> (zgodne z normą). Gdy przerywana wygląda jak ciągła — zmień <b>skalę typu linii</b> (globalny współczynnik w menedżerze typów linii; u prowadzącej 0,1). <b>Warstw 0 i Defpoints nie da się usunąć</b> — i nie rysuje się na nich.</p>
<p><b>Style tekstu</b> działają jak warstwy: zmienisz styl — zmieni się każdy tekst. Krój z normy: <b>ISOCPEUR</b>. Wysokość w modelu = wysokość na papierze × mianownik skali: 3,5 mm w 1:100 przy rysunku w metrach = <b>0,35</b>; w 1:200 — 0,7.</p>""",
 zapamietaj="<ul><li>właściwości obiektu = JakWarstwa</li><li>nie rysuj na 0 i Defpoints</li><li>_help = niedrukowana</li><li>typy linii ACAD_ISO; skala typu linii, gdy kreski nie widać</li><li>wys. tekstu w modelu = mm na papierze × skala (3,5 mm · 100 = 0,35 m)</li></ul>",
 kroki_naglowek="Krok po kroku",
 przyklad="Załóż warstwę „osie” do rysunku w metrach.",
 kroki=[
  ("<b>Krok 1.</b> Menedżer właściwości warstw → Nowa.", W('nazwa: <i class="n">osie</i>')),
  ("<b>Krok 2.</b> Typ linii: Wczytaj → kreska–kropka z grupy ISO.", W('<i class="n">ACAD_ISO10W100</i> (kreska–kropka)')),
  ("<b>Krok 3.</b> Grubość: cienka.", W('<i class="n">0,13</i>')),
  ("<b>Krok 4.</b> Ustaw jako aktywną i narysuj oś. Kreski nie widać? Skala typu linii.", W('LTSCALE → <i class="n">0.1</i> (dobierz, aż widać kreskę i kropkę)')),
 ],
 bledy=["Rysowanie wszystkiego na warstwie 0 — przy podczytywaniu plików robi się bałagan.",
        "Ręczna zmiana grubości jednej linii zamiast przeniesienia jej na właściwą warstwę.",
        "Linie pomocnicze na drukowanej warstwie — wyjdą na wydruku."],
 pytania=[("Których warstw nie da się usunąć? A) 0 i Defpoints B) wszystkich pustych C) _help D) aktywnej i zamrożonej", "<b>A</b> — 0 i Defpoints."),
          ("Linia na warstwie „przerywana” wygląda jak ciągła. Co zmieniasz?", "Skalę typu linii (globalną lub obiektu)."),
          ("Jaką wysokość tekstu wpiszesz w modelu (metry) dla 2,5 mm na wydruku 1:50?", "2,5 mm × 50 = 125 mm = <b>0,125</b>.")],
 zadania_naglowek="Ćwiczenia przy komputerze", zadania_opis="Zrób w AutoCAD-zie, potem porównaj z opisem. Zrzut ekranu + „sprawdź” w rozmowie 18 = ocena.",
 zadania=[("Załóż 8 warstw prowadzącej z grubościami i typami linii. Narysuj po jednej kresce na każdej.", "Przekrój 0,5 ciągła; widok 0,25 ciągła; przerywana 0,25 ACAD_ISO03W100 (dash space); osie 0,13 kreska–kropka ISO; wymiary 0,13; opisy 0,18; kreskowanie; _help niedrukowana."),
          ("Kolega ma ścianę na warstwie „przekrój”, ale we Właściwościach grubość 0,7 zamiast JakWarstwa. Co jest źle?", "Nadpisał grubość na obiekcie. Ustaw JakWarstwa — grubość ma iść z warstwy."),
          ("Zrób styl tekstu „1-100” z krojem ISOCPEUR dla pisma 3,5 mm (rysunek w metrach).", "Styl 1-100, krój ISOCPEUR, wysokość 0.35."),
          ("Wyizoluj warstwę „osie”, a potem przywróć wszystkie.", "Polecenie izoluj warstwę (LAYISO) → wskaż oś; odizoluj (LAYUNISO) przywraca resztę.")],
 wideo="rysunek-r10",
 yt_dane={"yt_id": "fXplvRmElfA", "start_s": 0, "tytul": "Kurs AutoCAD – wstęp do warstw", "kanal": "techtutor pl"}),
dict(
 id="r11", tytul="Wymiarowanie",
 zajecia="zajęcia 7, 20.12",
 problem="Wymiar to jedyna rzecz z rysunku, którą ekipa bierze do ręki z miarką. Musi być czytelny, w jednym łańcuchu i nie może się powtarzać — inaczej na budowie ktoś zmierzy „od czego innego”.",
 egzamin="„Chcemy zgodnie z rysunkiem technicznym dotrzymać się tej jednej linii wymiarowej… żeby te wszystkie wymiary były w jednej linii” (20.12, 00:14:19).",
 teoria="""<p><b>Wymiar</b> = <b>linie pomocnicze</b> (cienkie, od krawędzi elementu, wystają lekko poza linię wymiarową) + <b>linia wymiarowa</b> (cienka ciągła, równoległa do wymiarowanego odcinka) + <b>zakończenia</b> (w rysunku budowlanym ukośne kreski pod 45°, czasem kropki; groty to raczej rysunek maszynowy) + <b>liczba wymiarowa</b> nad linią, bez jednostki. Na rzutach budowlanych wymiary zwykle w cm, w szczegółach w mm, rzędne w m.</p>""" + wymiar() + """
<p><b>Łańcuch wymiarowy</b>: wymiary jednego ciągu stoją w jednej linii, nie „skaczą”. Na rzucie z zewnątrz zwykle kilka łańcuchów: otwory i filarki, osie/ściany, wymiar całkowity; rozstaw osi na zewnątrz rysunku. Każdy wymiar podajesz raz; linie wymiarowe nie przecinają innych linii, jeśli da się tego uniknąć.</p>
<p><b>AutoCAD</b>: wymiary mają <b>style</b> (domyślnie ISO-25, Standard, Annotative). Rodzaje: <b>liniowy</b> (tylko po X lub Y), <b>równoległy</b> (wzdłuż dwóch punktów), kątowy, długość łuku, promień (R), średnica (Ø), rzędnościowy (współrzędne X/Y punktu). Klikasz punkt, drugi punkt, potem odsunięcie linii wymiarowej. <b>Kontynuuj</b> dokłada kolejne wymiary w tej samej linii — prowadząca tego używa; szybkiego wymiaru (Quick Dimension) nie lubi. Spacja powtarza polecenie. Wymiar prawie niewidoczny = styl nie pasuje do jednostek/skali rysunku.</p>""",
 zapamietaj="<ul><li>linia wymiarowa i pomocnicze — cienkie</li><li>zakończenia w budowlance: ukośne kreski 45°</li><li>liczba nad linią, bez jednostki (cm na rzutach)</li><li>jeden łańcuch = jedna linia; każdy wymiar raz</li><li>AutoCAD: liniowy po X/Y, równoległy, Kontynuuj</li></ul>",
 kroki_naglowek="Rysujemy krok po kroku",
 przyklad="Zwymiaruj ścianę zewnętrzną 480 cm z oknem 150 cm, umieszczonym 120 cm od lewego narożnika.",
 kroki=[
  ("<b>Krok 1.</b> Linie pomocnicze od narożników i ościeży okna, cienko.", W('│ &nbsp; │ &nbsp;&nbsp;&nbsp; │ &nbsp; │')),
  ("<b>Krok 2.</b> Pierwszy łańcuch (bliżej ściany): filarek, okno, filarek.", W('<i class="n">120 · 150 · 210</i> — w jednej linii')),
  ("<b>Krok 3.</b> Sprawdź sumę.", W('120 + 150 + 210 = <i class="n">480 ✓</i>')),
  ("<b>Krok 4.</b> Drugi łańcuch dalej od ściany: wymiar całkowity.", wymiar()),
 ],
 bledy=["Wymiary jednego ciągu na różnych wysokościach — „skaczą”, trudno je zsumować.",
        "Ten sam odcinek zwymiarowany dwa razy (w łańcuchu i osobno) — przy zmianie łatwo o sprzeczność.",
        "Grube linie wymiarowe albo groty jak w mechanice na rysunku budowlanym.",
        "Suma łańcucha ≠ wymiar całkowity."],
 pytania=[("Jaką linią rysuje się linię wymiarową? A) gruba ciągła B) cienka ciągła C) cienka kreskowa D) punktowa", "<b>B</b> — cienka ciągła, tak jak linie pomocnicze."),
          ("Czym różni się w AutoCAD-zie wymiar liniowy od równoległego?", "Liniowy mierzy tylko po X albo Y; równoległy — wzdłuż linii łączącej dwa punkty (np. ukośnej ściany)."),
          ("Po co polecenie Kontynuuj?", "Dokłada kolejne wymiary w tej samej linii, co poprzedni — łańcuch nie „skacze”.")],
 zadania_naglowek=ZAD_NAGL, zadania_opis=ZAD_OPIS,
 zadania=[("Narysuj w zeszycie prostokąt 6 × 4 cm i zwymiaruj go jak rzut w skali 1:100 (wymiary w cm).", "Dwa wymiary: 600 i 400. Linie pomocnicze od narożników, linia wymiarowa cienka, ukośne kreski na końcach, liczby nad liniami."),
          ("Łańcuch: 90 · 120 · 100 · 120 · 80, wymiar całkowity 520. Co jest źle?", "Suma łańcucha = 510, a nie 520. Któryś wymiar jest błędny — rysunek do poprawy przed wydaniem na budowę."),
          ("Na rzucie ściana ukośna 45° ma wymiar narysowany poleceniem liniowym i pokazuje 300. Czy to długość ściany?", "Nie — liniowy mierzy rzut na X lub Y. Długość ściany pokaże wymiar <b>równoległy</b> (tu ok. 424)."),
          ("Okno 120 cm zwymiarowano dwa razy: w łańcuchu przy ścianie i osobnym wymiarem nad oknem. Popraw.", "Zostaw jeden wymiar — w łańcuchu. Drugi usuń.")],
 wideo="rysunek-r11"),
]
