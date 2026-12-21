"""Matematyka I (ULT, sem. 1, dr Krasińska) — treść 9 lekcji.

Kroki przykładu: (podpis, wzór_html). W wzorze <i class="n">…</i> = to, co doszło w tym kroku (zielone).
Wycinki: klucz do wideo.json (Drive), YouTube: klucz do yt.json.
"""

META = dict(slug="matematyka", nazwa="Matematyka I", opis="semestr 1, dr Krasińska · egzamin stacjonarny",
            stopka="Egzamin stacjonarny: pochodne 3–4 funkcji, wzory wolno mieć, kartka A4 z obu stron. Kolokwium online: tautologia (p, q).")

T = lambda wiersze, nowa=None: (  # tabela prawdy; nowa = indeks zielonej kolumny
    '<table class="tab">' + "".join(
        "<tr>" + "".join(
            (f'<th{" class=n" if j == nowa else ""}>{c}</th>' if i == 0 else f'<td{" class=n" if j == nowa else ""}>{c}</td>')
            for j, c in enumerate(w)) + "</tr>" for i, w in enumerate(wiersze)) + "</table>")

LEKCJE = [
dict(
 id="m1", tytul="Tautologia — metoda zero-jedynkowa",
 zajecia="ćwiczenia 1, 17.10",
 problem="„Sprawdź, czy formuła jest tautologią” — prowadząca dwa razy powiedziała, że takie zadanie <b>na pewno będzie na kolokwium</b>, i to tylko ze zmiennymi p i q. To najpewniejsze punkty semestru.",
 egzamin="„Na kolokwium skupiamy się na tych, które składają się tylko z dwóch zdań… P, Q, R nie będzie” (ćw. 1, 00:31:36). Zawsze kończysz zdaniem słownym: „Formuła jest / nie jest tautologią”.",
 teoria="""<p><b>Zdanie logiczne</b> to zdanie, które ma wartość: prawda (1) albo fałsz (0). „Czy dziś sobota?” nie jest zdaniem. Zdania łączysz spójnikami: ¬ (nie), ∧ (i), ∨ (lub), ⇒ (jeżeli… to), ⇔ (wtedy i tylko wtedy).</p>
<p><b>Tautologia</b> to formuła prawdziwa przy każdych wartościach zmiennych. Dla p i q są cztery możliwości (11, 10, 01, 00), więc tabela ma 4 wiersze. Liczysz kolumnę po kolumnie, od najmniejszych nawiasów do <b>spójnika głównego</b> — ten jest liczony ostatni. Same jedynki w ostatniej kolumnie = tautologia. Choć jedno zero = nie jest.</p>""",
 zapamietaj="<ul><li>∧ prawdziwa <b>tylko</b> dla 1 i 1</li><li>∨ fałszywa <b>tylko</b> dla 0 i 0</li><li>⇒ fałszywa <b>tylko</b> gdy z 1 wynika 0</li><li>⇔ prawdziwa, gdy obie strony mają tę samą wartość</li><li>p, q → 4 wiersze; p, q, r → 8 (na kolokwium nie będzie)</li></ul>",
 przyklad="Sprawdź, czy [(p ⇒ q) ∧ p] ⇒ q jest tautologią.",
 kroki=[
  ("<b>Dane.</b> Wypisz cztery układy wartości p i q — zawsze w tej samej kolejności.", T([["p", "q"], [1, 1], [1, 0], [0, 1], [0, 0]])),
  ("<b>Krok 1.</b> Najmniejszy nawias: p ⇒ q. Zero tylko tam, gdzie z 1 wynika 0 (wiersz 2).", T([["p", "q", "p⇒q"], [1, 1, 1], [1, 0, 0], [0, 1, 1], [0, 0, 1]], 2)),
  ("<b>Krok 2.</b> (p ⇒ q) ∧ p — jedynka tylko tam, gdzie obie kolumny mają 1.", T([["p", "q", "p⇒q", "(p⇒q)∧p"], [1, 1, 1, 1], [1, 0, 0, 0], [0, 1, 1, 0], [0, 0, 1, 0]], 3)),
  ("<b>Krok 3.</b> Spójnik główny: [(p ⇒ q) ∧ p] ⇒ q. Bierzesz kolumnę z kroku 2 i kolumnę q.", T([["(p⇒q)∧p", "q", "całość"], [1, 1, 1], [0, 0, 1], [0, 1, 1], [0, 0, 1]], 2)),
  ("<b>Odpowiedź.</b> W ostatniej kolumnie same jedynki.", '<p class="wz"><i class="n">Formuła jest tautologią.</i></p>'),
 ],
 bledy=["Liczenie spójnika głównego za wcześnie — zawsze idzie ostatni.",
        "Implikacja 0 ⇒ 1 wpisana jako 0. Z fałszu wynika wszystko: 0 ⇒ cokolwiek = 1.",
        "Brak zdania na końcu. Prowadząca: „zawsze zapisać słowną odpowiedź”."],
 pytania=[("Kiedy implikacja p ⇒ q jest fałszywa?", "Tylko gdy p = 1, a q = 0."),
          ("Ile wierszy ma tabela dla p, q i r?", "8 (2³). Na kolokwium tylko p i q, więc 4."),
          ("W ostatniej kolumnie wyszło 1, 1, 0, 1. Co piszesz?", "„Formuła nie jest tautologią” — wystarczy jedno zero.")],
 zadania=[("(p ∧ q) ⇒ p", "p∧q: 1,0,0,0 → całość 1,1,1,1. <b>Tautologia.</b>"),
          ("(p ⇒ q) ⇒ (q ⇒ p)", "p⇒q: 1,0,1,1; q⇒p: 1,1,0,1; całość: 1,1,0,1. <b>Nie jest tautologią</b> (wiersz p = 0, q = 1)."),
          ("¬(p ∧ q) ⇔ (¬p ∨ ¬q) — prawo de Morgana", "Lewa: 0,1,1,1; prawa: 0,1,1,1; ⇔ daje 1,1,1,1. <b>Tautologia.</b>")],
 wideo="m1", yt="M1"),

dict(
 id="m2", tytul="Skrócona metoda zero-jedynkowa",
 zajecia="ćwiczenia 1, 17.10",
 problem="Ta sama prośba „sprawdź, czy tautologia”, tylko bez tabeli. Prowadząca dopuszcza obie metody. Skrócona jest szybsza, gdy spójnikiem głównym jest implikacja — bo implikacja ma tylko jeden przypadek fałszu.",
 egzamin="Na kolokwium wolno wybrać: metoda zero-jedynkowa <b>lub</b> skrócona (zapowiedź zadania, ćw. 1, 00:00:39).",
 teoria="""<p>To dowód nie wprost. <b>Zakładasz, że formuła NIE jest tautologią</b>, czyli że da się dostać 0. Dla implikacji A ⇒ B zero jest tylko wtedy, gdy A = 1 i B = 0. Z tego wyciągasz wartości p i q i schodzisz w głąb formuły.</p>
<p>Dwa możliwe końce: <b>sprzeczność</b> (jakaś zmienna musiałaby być jednocześnie 0 i 1, albo podformuła wychodzi inna, niż założono) → założenie było złe → <b>formuła jest tautologią</b>. <b>Brak sprzeczności</b> → znalazłeś wartości, dla których formuła daje 0 → <b>nie jest tautologią</b>, a te wartości to kontrprzykład.</p>""",
 zapamietaj="<ol><li>Zakładam: całość = 0.</li><li>Implikacja = 0 ⇒ poprzednik 1, następnik 0.</li><li>Schodzę w głąb, wpisuję wymuszone wartości.</li><li>Sprzeczność → tautologia. Brak sprzeczności → nie jest (podaj p, q).</li></ol>",
 przyklad="Sprawdź skróconą metodą: [(p ⇒ q) ∧ ¬q] ⇒ ¬p.",
 kroki=[
  ("<b>Krok 1.</b> Zakładam, że całość jest fałszywa. Główny spójnik to ⇒, więc:", '<p class="wz">[(p ⇒ q) ∧ ¬q] = <i class="n">1</i> &nbsp; i &nbsp; ¬p = <i class="n">0</i></p>'),
  ("<b>Krok 2.</b> ¬p = 0, więc:", '<p class="wz"><i class="n">p = 1</i></p>'),
  ("<b>Krok 3.</b> Koniunkcja = 1 tylko wtedy, gdy oba człony są 1:", '<p class="wz">p ⇒ q = 1 &nbsp; i &nbsp; ¬q = 1, czyli <i class="n">q = 0</i></p>'),
  ("<b>Krok 4.</b> Sprawdzam p ⇒ q dla p = 1, q = 0:", '<p class="wz">1 ⇒ 0 = <i class="n">0</i>, a miało być 1 — <i class="n">sprzeczność</i></p>'),
  ("<b>Odpowiedź.</b> Założenie, że formuła może być fałszywa, prowadzi do sprzeczności.", '<p class="wz"><i class="n">Formuła jest tautologią.</i></p>'),
 ],
 bledy=["Zakładanie 1 zamiast 0 — w tej metodzie szukasz fałszu.",
        "Brak sprzeczności uznany za dowód tautologii. Jest odwrotnie: brak sprzeczności = kontrprzykład = nie tautologia.",
        "Skrócona metoda przy ⇔ lub ∧ jako spójniku głównym — wtedy przypadków zera jest kilka; łatwiej zrobić tabelę."],
 pytania=[("Co zakładasz na starcie skróconej metody?", "Że formuła ma wartość 0 (nie jest tautologią)."),
          ("Implikacja A ⇒ B ma wartość 0. Jakie są A i B?", "A = 1, B = 0 — jedyny taki przypadek."),
          ("Doszedłeś do p = 0, q = 1 bez sprzeczności. Wniosek?", "Formuła nie jest tautologią; dla p = 0, q = 1 jest fałszywa.")],
 zadania=[("p ⇒ (q ⇒ p)", "Zakładam 0: p = 1 i q ⇒ p = 0, czyli q = 1, p = 0. A p już jest 1 — sprzeczność. <b>Tautologia.</b>"),
          ("(p ⇒ q) ⇒ (q ⇒ p)", "Zakładam 0: p ⇒ q = 1 i q ⇒ p = 0, czyli q = 1, p = 0. Sprawdzam p ⇒ q = 0 ⇒ 1 = 1 — zgadza się, brak sprzeczności. <b>Nie jest tautologią</b> (p = 0, q = 1)."),
          ("[(p ∨ q) ∧ ¬p] ⇒ q", "Zakładam 0: q = 0, a lewa strona = 1, więc ¬p = 1, czyli p = 0. Wtedy p ∨ q = 0 ∨ 0 = 0, a miało być 1 — sprzeczność. <b>Tautologia.</b>")],
 wideo="m2", yt="M2"),

dict(
 id="m3", tytul="Działania na zbiorach i przedziałach",
 zajecia="wykład 17.10, zadanie 7",
 problem="Dwa przedziały na osi i cztery polecenia: A ∪ B, A ∩ B, A \\ B, B \\ A. Cały kłopot to końce: kółko zamalowane czy puste, nawias ⟨ czy (.",
 egzamin="Prowadząca podsumowała temat jednym zdaniem: spójniki „i” / „lub” są kluczowe — dają zupełnie inne zbiory rozwiązań. To wraca przy dziedzinach i nierównościach.",
 teoria="""<p><b>A ∪ B</b> (suma) — elementy z A <b>lub</b> z B. <b>A ∩ B</b> (iloczyn, część wspólna) — z A <b>i</b> z B. <b>A \\ B</b> (różnica) — z A, ale nie z B. Różnica nie jest przemienna: A \\ B ≠ B \\ A.</p>
<p>Na osi: <b>⟨ ⟩</b> i kółko zamalowane = koniec należy do zbioru; <b>( )</b> i kółko puste = nie należy. Przy nieskończoności zawsze nawias okrągły. Przy różnicy koniec „przechodzi na drugą stronę”: jeśli 0 nie należy do B, to należy do A \\ B.</p>""",
 zapamietaj="<ul><li>∪ = „lub”, ∩ = „i”</li><li>A \\ B: zabierasz z A wszystko, co leży w B</li><li>koniec wycięty zbiorem otwartym zostaje (domknięty), wycięty domkniętym — znika (otwarty)</li><li>pusty wynik zapisujesz ∅</li></ul>",
 przyklad="A = ⟨−1, 3⟩, B = (0, +∞). Wyznacz A ∪ B, A ∩ B, A \\ B, B \\ A (zadanie 7a z wykładu).",
 kroki=[
  ("<b>Dane.</b> Narysuj oba przedziały nad jedną osią.", '<p class="wz">A: ●──────● od −1 do 3 &nbsp;&nbsp; B: ○────→ od 0</p>'),
  ("<b>Krok 1.</b> Suma — wszystko, co pokryte choć raz.", '<p class="wz">A ∪ B = <i class="n">⟨−1, +∞)</i></p>'),
  ("<b>Krok 2.</b> Iloczyn — tam, gdzie kolory się nakładają. 0 nie jest w B, 3 jest w obu.", '<p class="wz">A ∩ B = <i class="n">(0, 3⟩</i></p>'),
  ("<b>Krok 3.</b> A \\ B — z A zostaje kawałek przed zerem; 0 nie należy do B, więc zostaje w wyniku.", '<p class="wz">A \\ B = <i class="n">⟨−1, 0⟩</i></p>'),
  ("<b>Krok 4.</b> B \\ A — z B zostaje to, co za trójką; 3 należy do A, więc wypada.", '<p class="wz">B \\ A = <i class="n">(3, +∞)</i></p>'),
 ],
 bledy=["Pisanie „x = 2 i x = 8” zamiast „lub” — to dwa różne zbiory (drugi jest pusty).",
        "Zgubiony koniec przy różnicy: A \\ B = ⟨−1, 0) zamiast ⟨−1, 0⟩.",
        "Nawias ⟩ przy nieskończoności."],
 pytania=[("Który symbol odpowiada spójnikowi „i”?", "∩ — iloczyn (część wspólna)."),
          ("Czy A \\ B = B \\ A?", "Nie. Różnica nie jest przemienna."),
          ("A = ⟨1, 4), B = ⟨4, 6⟩. A ∩ B = ?", "∅ — 4 nie należy do A.")],
 zadania=[("A = (−∞, 2), B = (−3, 2). Wyznacz wszystkie cztery działania (7b z wykładu).", "A ∪ B = (−∞, 2); A ∩ B = (−3, 2); A \\ B = (−∞, −3⟩; B \\ A = ∅."),
          ("A = ⟨−2, 5), B = ⟨1, 7⟩.", "A ∪ B = ⟨−2, 7⟩; A ∩ B = ⟨1, 5); A \\ B = ⟨−2, 1); B \\ A = ⟨5, 7⟩."),
          ("A — dzielniki 12, B — dzielniki 18.", "A = {1, 2, 3, 4, 6, 12}, B = {1, 2, 3, 6, 9, 18}. A ∩ B = {1, 2, 3, 6}; A ∪ B = {1, 2, 3, 4, 6, 9, 12, 18}; A \\ B = {4, 12}; B \\ A = {9, 18}.")],
 wideo="m3", yt="M3"),

dict(
 id="m4", tytul="Własności relacji",
 zajecia="wykład 17.10 · ćwiczenia 7.11",
 problem="„Podaj trzy własności relacji” — to zadanie z zeszłorocznego egzaminu (semestr zimowy), rozwiązywane na ćwiczeniach 7.11. Sprawdzasz po kolei: zwrotność, symetrię, przechodniość (i antysymetrię).",
 egzamin="Ćwiczenia 7.11: „rozwiązujemy zadania, takie jakie mniej więcej będą na egzaminie” (00:00:48); zadanie x + y ≤ 7 to egzamin z zeszłego roku (00:46:09).",
 teoria="""<p><b>Relacja</b> na zbiorze X to podzbiór iloczynu kartezjańskiego X × X — zbiór par (x, y). Własności:</p>
<ul><li><b>zwrotna</b>: każdy element jest w relacji sam ze sobą, (x, x) ∈ R dla każdego x;</li>
<li><b>przeciwzwrotna</b>: żaden nie jest („nikt nie jest swoim potomkiem”);</li>
<li><b>symetryczna</b>: jeśli (x, y) ∈ R, to (y, x) ∈ R;</li>
<li><b>antysymetryczna</b>: jeśli (x, y) i (y, x) ∈ R, to x = y;</li>
<li><b>przechodnia</b>: jeśli (x, y) i (y, z) ∈ R, to (x, z) ∈ R.</li></ul>
<p>Żeby powiedzieć „TAK”, trzeba uzasadnić ogólnie. Żeby powiedzieć „NIE”, wystarczy <b>jeden kontrprzykład</b> z konkretnymi liczbami.</p>""",
 zapamietaj="<ul><li>równoważności = zwrotna + symetryczna + przechodnia</li><li>porządku = zwrotna + antysymetryczna + przechodnia</li><li>„nie” dowodzisz jednym kontrprzykładem</li></ul>",
 przyklad="Relacja na ℝ: x R y ⇔ x + y ≤ 7. Podaj jej własności (egzamin 2025/26).",
 kroki=[
  ("<b>Krok 1. Zwrotność.</b> Czy x + x ≤ 7 dla każdego x? Kontrprzykład:", '<p class="wz">x = 4: 4 + 4 = 8 &gt; 7 → <i class="n">nie jest zwrotna</i></p>'),
  ("<b>Krok 2. Symetria.</b> Dodawanie jest przemienne:", '<p class="wz">x + y ≤ 7 ⇒ y + x ≤ 7 → <i class="n">jest symetryczna</i></p>'),
  ("<b>Krok 3. Przechodniość.</b> Szukasz par, które „przeskakują” próg:", '<p class="wz">(6, 1): 7 ≤ 7 ✓ &nbsp; (1, 6): 7 ≤ 7 ✓ &nbsp; (6, 6): 12 &gt; 7 ✗ → <i class="n">nie jest przechodnia</i></p>'),
  ("<b>Krok 4. Antysymetria.</b>", '<p class="wz">(1, 2) i (2, 1) należą, a 1 ≠ 2 → <i class="n">nie jest antysymetryczna</i></p>'),
  ("<b>Odpowiedź.</b>", '<p class="wz"><i class="n">Symetryczna; nie jest zwrotna, przechodnia ani antysymetryczna — więc nie jest relacją równoważności ani porządku.</i></p>'),
 ],
 bledy=["„Nie jest przechodnia” bez kontrprzykładu — prowadząca dopytuje: które pary?",
        "Przechodniość sprawdzana tylko na „ładnych” parach. Szukaj par z powtórzonym elementem: (a, b), (b, a) → (a, a).",
        "Mylenie antysymetrii z „niesymetrycznością” — to dwie różne rzeczy."],
 pytania=[("Ilu przykładów trzeba, żeby wykazać, że relacja NIE jest zwrotna?", "Jednego — jeden element, który nie jest w relacji sam ze sobą."),
          ("„Państwo x graniczy z państwem y” — przechodnia?", "Nie: Polska–Niemcy, Niemcy–Francja, ale Polska nie graniczy z Francją."),
          ("Jakie trzy własności daje relacja równoważności?", "Zwrotna, symetryczna, przechodnia.")],
 zadania=[("R = {(1,1), (1,3), (1,6), (3,6), (6,3), (6,6)} na {1, 3, 6} (zadanie 5 z ćwiczeń).", "Nie zwrotna (brak (3,3)); nie symetryczna ((1,3) jest, (3,1) nie); nie przechodnia ((3,6), (6,3), a brak (3,3)); nie antysymetryczna ((3,6) i (6,3), 3 ≠ 6)."),
          ("S = {0, 1, 2, 3}, x R y ⇔ x + y = 3 (zadanie 6).", "R = {(0,3), (3,0), (1,2), (2,1)}. Przeciwzwrotna (x + x = 3 nie ma rozwiązań w S), symetryczna, nie przechodnia ((0,3), (3,0), brak (0,0)), nie antysymetryczna."),
          ("x R y ⇔ x dzieli y, na ℕ₊ (zadanie 9a).", "Zwrotna (x | x), antysymetryczna (x | y i y | x ⇒ x = y), przechodnia, nie symetryczna (2 | 4, 4 ∤ 2). To relacja porządku.")],
 wideo="m4", yt="M4"),

dict(
 id="m5", tytul="Funkcja: iniekcja, suriekcja, bijekcja",
 zajecia="ćwiczenia i wykład 7.11",
 problem="Dana funkcja f: X → Y. Trzeba powiedzieć, czy jest różnowartościowa (iniekcja), „na” (suriekcja), czy jedno i drugie (bijekcja) — i czy ma funkcję odwrotną.",
 egzamin="Na zajęciach omawiane zadania z dawnego egzaminu: „zilustruj odwzorowanie” na zbiorze {0, 1, 2, 3} i f(x) = reszta z dzielenia przez 9; prawda/fałsz z dwóch wykresów (miejsca zerowe, monotoniczność).",
 teoria="""<p><b>Funkcja</b> każdemu x z dziedziny przypisuje <b>dokładnie jeden</b> y. Dziedzina = rzut wykresu na oś x, zbiór wartości = rzut na oś y, przeciwdziedzina = zbiór Y z zapisu f: X → Y.</p>
<p><b>Iniekcja</b> (różnowartościowa): różne x dają różne y. Test: pozioma prosta przecina wykres najwyżej raz. Dowód: z f(x₁) = f(x₂) wychodzi x₁ = x₂.<br><b>Suriekcja</b> („na”): zbiór wartości = przeciwdziedzina — każdy y z Y jest trafiony.<br><b>Bijekcja</b>: obie naraz. Tylko bijekcja ma <b>funkcję odwrotną</b>.</p>
<p><b>Złożenie</b> (f ∘ g)(x) = f(g(x)) nie jest przemienne.</p>""",
 zapamietaj="<ul><li>iniekcja: f(x₁) = f(x₂) ⇒ x₁ = x₂</li><li>suriekcja: dla każdego y ∈ Y istnieje x</li><li>bijekcja = iniekcja + suriekcja ⇔ istnieje f⁻¹</li><li>funkcja liniowa niestała ℝ → ℝ jest bijekcją</li></ul>",
 przyklad="f: ℝ → ℝ, f(x) = 2x + 1. Zbadaj iniekcję i suriekcję, wyznacz f⁻¹.",
 kroki=[
  ("<b>Krok 1. Iniekcja.</b> Zakładasz równość wartości:", '<p class="wz">2x₁ + 1 = 2x₂ + 1 ⇒ 2x₁ = 2x₂ ⇒ <i class="n">x₁ = x₂</i> → iniekcja</p>'),
  ("<b>Krok 2. Suriekcja.</b> Bierzesz dowolne y i szukasz x:", '<p class="wz">y = 2x + 1 ⇒ <i class="n">x = (y − 1)/2</i> ∈ ℝ dla każdego y → suriekcja</p>'),
  ("<b>Krok 3.</b> Obie własności naraz:", '<p class="wz"><i class="n">f jest bijekcją</i></p>'),
  ("<b>Krok 4. Odwrotna</b> — wzór z kroku 2:", '<p class="wz"><i class="n">f⁻¹(x) = (x − 1)/2</i></p>'),
 ],
 bledy=["Pomijanie przeciwdziedziny: x² jako ℝ → ℝ nie jest „na”, ale jako ℝ → ⟨0, +∞) już jest.",
        "Zbiór wartości mylony z przeciwdziedziną — przeciwdziedzina jest „deklarowana”, zbiór wartości „trafiony”.",
        "Przy odczycie z wykresu: punkt graniczny monotoniczności wpisuje się do obu przedziałów domkniętych."],
 pytania=[("f(x) = x², f: ℝ → ℝ. Iniekcja?", "Nie: f(−2) = f(2) = 4."),
          ("Kiedy funkcja ma funkcję odwrotną?", "Gdy jest bijekcją."),
          ("f(x) = x + 3, g(x) = 2x. Czy f(g(x)) = g(f(x))?", "Nie: f(g(x)) = 2x + 3, g(f(x)) = 2x + 6.")],
 zadania=[("f: ℝ → ℝ, f(x) = x³.", "Iniekcja (ściśle rosnąca), suriekcja (każde y ma x = ∛y) — bijekcja, f⁻¹(x) = ∛x."),
          ("f: ℝ → ℝ, f(x) = |x|.", "Nie iniekcja (f(−1) = f(1)); nie suriekcja (brak wartości ujemnych). Zbiór wartości ⟨0, +∞)."),
          ("f: ℕ → ℕ, f(x) = reszta z dzielenia x przez 9 (dawny egzamin).", "Nie iniekcja (f(1) = f(10) = 1); zbiór wartości {0, 1, …, 8}, więc nie suriekcja na ℕ.")],
 wideo="m5", yt="M5"),

dict(
 id="m6", tytul="Granica ciągu",
 zajecia="wykład i ćwiczenia 21.11",
 problem="Policz lim aₙ, gdy aₙ to ułamek wielomianów albo wyrażenie typu (1 + a/n)ⁿ. Granice ciągów to fundament pod szeregi i pochodną (pochodna = granica ilorazu różnicowego).",
 egzamin="Prowadząca: z definicji (ε) granic w praktyce się nie liczy — liczysz z arytmetyki granic i granic elementarnych. Rozwiązania zadań z listy (granice, szeregi) mają być w plikach kursu.",
 teoria="""<p><b>Ciąg</b> to funkcja określona na ℕ₊. <b>Granica</b> g: od pewnego miejsca wyrazy są dowolnie blisko g. Liczysz z <b>arytmetyki granic</b> (granica sumy, iloczynu, ilorazu = suma, iloczyn, iloraz granic), dopóki nie wyjdzie <b>symbol nieoznaczony</b>: ∞/∞, ∞ − ∞, 0 · ∞, 1^∞.</p>
<p>Przy ∞/∞ w ułamku wielomianów <b>wyłączasz najwyższą potęgę n z mianownika</b> (w liczniku i mianowniku) i korzystasz z 1/n → 0. Przy 1^∞ sprowadzasz do liczby e.</p>""",
 zapamietaj="<ul><li>1/n → 0, 1/nᵏ → 0 (k &gt; 0)</li><li>qⁿ → 0 dla |q| &lt; 1</li><li>(1 + 1/n)ⁿ → e ≈ 2,718; (1 + a/n)ⁿ → eᵃ</li><li>stopień licznika = mianownika → iloraz współczynników przy najwyższych potęgach; licznik niższy → 0; licznik wyższy → ±∞</li><li>(n + 1)² ≠ n² + 1</li></ul>",
 przyklad="Oblicz lim (3n² − n + 1)/(2n² + 5).",
 kroki=[
  ("<b>Krok 1.</b> Podstawienie „n = ∞” daje ∞/∞ — symbol nieoznaczony. Najwyższa potęga w mianowniku: n².", '<p class="wz">(3n² − n + 1)/(2n² + 5)</p>'),
  ("<b>Krok 2.</b> Wyłącz n² w liczniku i mianowniku:", '<p class="wz"><i class="n">n²</i>(3 − 1/n + 1/n²) / <i class="n">n²</i>(2 + 5/n²)</p>'),
  ("<b>Krok 3.</b> Skróć n²:", '<p class="wz">(3 − <i class="n">1/n</i> + <i class="n">1/n²</i>) / (2 + <i class="n">5/n²</i>)</p>'),
  ("<b>Krok 4.</b> Ułamki z n w mianowniku dążą do 0:", '<p class="wz">(3 − 0 + 0)/(2 + 0) = <i class="n">3/2</i></p>'),
 ],
 bledy=["„∞/∞ = 1” — to symbol nieoznaczony, nie liczba.",
        "Wyłączanie najwyższej potęgi licznika zamiast mianownika — działa, ale łatwiej o pomyłkę; prowadząca: „wyłączamy najwyższą potęgę z mianownika”.",
        "(n + 1)² rozpisane jako n² + 1."],
 pytania=[("lim (5n + 2)/(n² + 1) = ?", "0 — licznik niższego stopnia."),
          ("Do czego dąży (1 + 1/n)ⁿ?", "Do e ≈ 2,718."),
          ("Ciąg aₙ = n/(n + 1). Rosnący? Jak to pokazać?", "Tak: aₙ₊₁ − aₙ = 1/((n + 1)(n + 2)) &gt; 0.")],
 zadania=[("lim (2n³ + n)/(n³ − 4)", "Wyłącz n³: (2 + 1/n²)/(1 − 4/n³) → <b>2</b>."),
          ("lim (n + 1)/(n² + 3)", "Wyłącz n²: (1/n + 1/n²)/(1 + 3/n²) → <b>0</b>."),
          ("lim (1 + 3/n)ⁿ", "Wzór (1 + a/n)ⁿ → eᵃ: <b>e³</b>."),
          ("lim (n² + 1)/(5n + 2)", "Wyłącz n: (n + 1/n)/(5 + 2/n) → <b>+∞</b>.")],
 wideo="m6", yt="M6"),

dict(
 id="m7", tytul="Szeregi: warunek konieczny, d'Alembert, Cauchy",
 zajecia="wykład 21.11 · wykład 5.12",
 problem="Czy suma nieskończenie wielu wyrazów Σ aₙ jest skończona (szereg zbieżny), czy nie? Na start sprawdzasz warunek konieczny, potem kryterium d'Alemberta albo Cauchy'ego.",
 egzamin="5.12: harmoniczny Σ 1/n jako „pułapka dydaktyczna” — wyrazy dążą do 0, a szereg jest rozbieżny. Kryterium całkowe pominięte (całek jeszcze nie było).",
 teoria="""<p><b>Szereg</b> Σ aₙ to ciąg sum częściowych Sₙ = a₁ + … + aₙ. Zbieżny = Sₙ ma skończoną granicę.</p>
<p><b>Warunek konieczny</b>: jeśli szereg jest zbieżny, to aₙ → 0. Działa tylko w jedną stronę: gdy aₙ ↛ 0, szereg na pewno jest rozbieżny; gdy aₙ → 0 — nic jeszcze nie wiesz (Σ 1/n).</p>
<p><b>D'Alembert</b> (ilorazowe), dla aₙ &gt; 0: g = lim aₙ₊₁/aₙ. Dobre, gdy są potęgi i silnie. <b>Cauchy</b> (pierwiastkowe): g = lim ⁿ√aₙ. Dobre, gdy całe wyrażenie jest do potęgi n. W obu: g &lt; 1 zbieżny, g &gt; 1 rozbieżny, g = 1 nie rozstrzyga (wtedy np. Raabe).</p>""",
 zapamietaj="<ul><li>aₙ ↛ 0 ⇒ rozbieżny</li><li>g &lt; 1 zbieżny · g &gt; 1 rozbieżny · g = 1 ?</li><li>2ⁿ⁺¹ = 2 · 2ⁿ, (n + 1)! = (n + 1) · n!</li><li>zbieżny bezwzględnie ⇒ zbieżny</li></ul>",
 przyklad="Zbadaj zbieżność Σ n/2ⁿ (przykład z wykładu 5.12).",
 kroki=[
  ("<b>Krok 1.</b> Potęga 2ⁿ → kryterium d'Alemberta. Wypisz aₙ i aₙ₊₁:", '<p class="wz">aₙ = n/2ⁿ, &nbsp; <i class="n">aₙ₊₁ = (n + 1)/2ⁿ⁺¹</i></p>'),
  ("<b>Krok 2.</b> Iloraz — dzielenie to mnożenie przez odwrotność:", '<p class="wz">aₙ₊₁/aₙ = (n + 1)/2ⁿ⁺¹ · <i class="n">2ⁿ/n</i></p>'),
  ("<b>Krok 3.</b> 2ⁿ⁺¹ = 2 · 2ⁿ, skracasz 2ⁿ:", '<p class="wz">= <i class="n">(n + 1)/(2n)</i></p>'),
  ("<b>Krok 4.</b> Granica:", '<p class="wz">g = lim (n + 1)/(2n) = <i class="n">1/2</i></p>'),
  ("<b>Odpowiedź.</b>", '<p class="wz">g = 1/2 &lt; 1 → <i class="n">szereg jest zbieżny</i></p>'),
 ],
 bledy=["Wniosek „aₙ → 0, więc zbieżny” — to tylko warunek konieczny.",
        "aₙ₊₁ zapisane jako aₙ + 1 zamiast podstawienia n + 1 w miejsce n.",
        "g = 1 uznane za zbieżność albo rozbieżność — kryterium wtedy milczy."],
 pytania=[("Σ 1/n: aₙ → 0. Zbieżny?", "Nie — szereg harmoniczny jest rozbieżny."),
          ("Kiedy wybierasz Cauchy'ego zamiast d'Alemberta?", "Gdy całe aₙ jest do potęgi n, np. (…)ⁿ."),
          ("D'Alembert dał g = 1. Co dalej?", "Nic nie wiesz — inne kryterium (np. Raabego).")],
 zadania=[("Σ 3ⁿ/n!", "aₙ₊₁/aₙ = 3/(n + 1) → 0 &lt; 1. <b>Zbieżny.</b>"),
          ("Σ (n/(2n + 1))ⁿ", "Cauchy: ⁿ√aₙ = n/(2n + 1) → 1/2 &lt; 1. <b>Zbieżny.</b>"),
          ("Σ n/(n + 1)", "aₙ → 1 ≠ 0 — warunek konieczny niespełniony. <b>Rozbieżny.</b>"),
          ("Σ 2ⁿ/n²", "aₙ₊₁/aₙ = 2n²/(n + 1)² → 2 &gt; 1. <b>Rozbieżny.</b>")],
 wideo="m7", yt="M7"),

dict(
 id="m8", tytul="Pochodna: definicja, styczna, wzory",
 zajecia="wykład 5.12 · ćwiczenia 6.12",
 problem="Pochodna mówi, jak szybko zmienia się funkcja. W budownictwie: ekstrema (gdzie naprężenie największe, gdzie wzmocnić konstrukcję). Na egzaminie liczysz pochodne 3–4 funkcji — wzory wolno mieć.",
 egzamin="Zjazd 5: na egzaminie pochodne 3–4 funkcji, wzory wolno mieć; do tego kartka A4 zapisana z obu stron (ćw. 1, 17.10).",
 teoria="""<p><b>Pochodna w punkcie</b> to granica ilorazu różnicowego: f′(x₀) = lim<sub>h→0</sub> [f(x₀ + h) − f(x₀)]/h. Geometrycznie: <b>nachylenie stycznej</b> do wykresu w x₀. Fizycznie: pochodna drogi to prędkość, prędkości — przyspieszenie.</p>
<p><b>Styczna</b> w x₀: y = f(x₀) + f′(x₀)(x − x₀). W praktyce pochodne liczysz z tabeli i reguł: stała przed funkcją zostaje, pochodna sumy = suma pochodnych.</p>
<table class="tab"><tr><th>f</th><th>f′</th><th>f</th><th>f′</th></tr>
<tr><td>c</td><td>0</td><td>sin x</td><td>cos x</td></tr><tr><td>xⁿ</td><td>n·xⁿ⁻¹</td><td>cos x</td><td>−sin x</td></tr>
<tr><td>√x</td><td>1/(2√x)</td><td>tg x</td><td>1/cos²x</td></tr><tr><td>1/x</td><td>−1/x²</td><td>ctg x</td><td>−1/sin²x</td></tr>
<tr><td>eˣ</td><td>eˣ</td><td>arcsin x</td><td>1/√(1−x²)</td></tr><tr><td>aˣ</td><td>aˣ·ln a</td><td>arccos x</td><td>−1/√(1−x²)</td></tr>
<tr><td>ln x</td><td>1/x</td><td>arctg x</td><td>1/(1+x²)</td></tr><tr><td>logₐ x</td><td>1/(x·ln a)</td><td>arcctg x</td><td>−1/(1+x²)</td></tr></table>""",
 zapamietaj="<ul><li>pierwiastki i ułamki zamień na potęgi: ∛x = x^(1/3), 1/⁴√(x³) = x^(−3/4)</li><li>5ˣ ≠ x⁵: (5ˣ)′ = 5ˣ·ln 5, (x⁵)′ = 5x⁴</li><li>log bez podstawy = log₁₀, ln = logₑ</li><li>pisz f′(x) = …, nie f(x) = … (błąd z zeszłorocznego egzaminu)</li></ul>",
 przyklad="Z definicji policz pochodną f(x) = 3x² − 4x (przykład z wykładu), potem styczną w x₀ = 1.",
 kroki=[
  ("<b>Krok 1.</b> Wartość w przesuniętym punkcie:", '<p class="wz">f(x + h) = 3(x + h)² − 4(x + h) = <i class="n">3x² + 6xh + 3h² − 4x − 4h</i></p>'),
  ("<b>Krok 2.</b> Odejmij f(x) — 3x² i −4x znikają:", '<p class="wz">f(x + h) − f(x) = <i class="n">6xh + 3h² − 4h</i></p>'),
  ("<b>Krok 3.</b> Podziel przez h:", '<p class="wz">[f(x + h) − f(x)]/h = <i class="n">6x + 3h − 4</i></p>'),
  ("<b>Krok 4.</b> h → 0:", '<p class="wz">f′(x) = <i class="n">6x − 4</i> &nbsp; (z tabeli: 3·2x − 4 — zgadza się)</p>'),
  ("<b>Krok 5. Styczna w x₀ = 1.</b> f(1) = −1, f′(1) = 2:", '<p class="wz">y = −1 + 2(x − 1) = <i class="n">2x − 3</i></p>'),
 ],
 bledy=["(5ˣ)′ liczone jak (x⁵)′ — pomyłka z ćwiczeń 6.12.",
        "log x pomylony z tg x w tabeli wzorów.",
        "Brak primu: f(x) = 9x² … zamiast f′(x) = 9x² … — na egzaminie to błąd logiczny."],
 pytania=[("Co geometrycznie oznacza f′(x₀)?", "Nachylenie (współczynnik kierunkowy) stycznej w x₀."),
          ("(eˣ)′ = ?", "eˣ."),
          ("Czy funkcja ciągła zawsze ma pochodną?", "Nie: ciągłość jest warunkiem koniecznym, nie wystarczającym (np. |x| w zerze).")],
 zadania=[("(x⁴ − 3x² − 1/x + √x)′ (wykład 5.12)", "4x³ − 6x + 1/x² + 1/(2√x)."),
          ("(3x³ + 2 ln x − √x)′ (ćw. 6.12, a)", "9x² + 2/x − 1/(2√x)."),
          ("(1/x⁵ + 2∛x)′ (ćw. 6.12, b)", "−5/x⁶ + 2/(3∛x²)."),
          ("(2 sin x − 3 tg x − 5 arccos x)′ (ćw. 6.12, d)", "2 cos x − 3/cos²x + 5/√(1 − x²)."),
          ("Styczna do y = x² w x₀ = 3.", "f(3) = 9, f′(3) = 6: y = 6x − 9.")],
 wideo="m8", yt="M8"),

dict(
 id="m9", tytul="Pochodna iloczynu, ilorazu i funkcji złożonej",
 zajecia="ćwiczenia 6.12",
 problem="Funkcje „bardziej złożone” — iloczyn dwóch funkcji, ułamek, funkcja w funkcji. To rdzeń zadania egzaminacyjnego: 3–4 pochodne do policzenia.",
 egzamin="6.12 (00:13:27): „jaki błąd popełniano w tamtym roku na egzaminie” — brak oznaczenia pochodnej po lewej stronie. Skrypt z rachunku różniczkowego ma być na platformie.",
 teoria="""<p><b>Iloczyn</b>: (f·g)′ = f′·g + f·g′. <b>Iloraz</b>: (f/g)′ = (f′·g − f·g′)/g². <b>Funkcja złożona</b>: [f(g(x))]′ = f′(g(x)) · g′(x) — pochodna zewnętrznej (z nietkniętym środkiem) razy pochodna wewnętrznej.</p>
<p>Jak rozpoznać zewnętrzną: co liczysz <b>na końcu</b>, gdy podstawiasz liczbę? W √(x² + 2x + 3) najpierw liczysz x² + 2x + 3, na końcu pierwiastek — więc pierwiastek jest zewnętrzny. Przy odejmowaniu pochodnej iloczynu minus zmienia znak <b>obu</b> składników.</p>""",
 zapamietaj="<ul><li>(fg)′ = f′g + fg′</li><li>(f/g)′ = (f′g − fg′)/g² — w liczniku minus, kolejność ważna</li><li>[f(g)]′ = f′(g) · g′</li><li>najpierw uprość: sin x · ctg x = cos x</li></ul>",
 przyklad="Policz pochodną f(x) = √(x² + 2x + 3) (ćwiczenia 6.12).",
 kroki=[
  ("<b>Krok 1.</b> Rozpoznaj warstwy:", '<p class="wz">zewnętrzna: <i class="n">√u</i>, &nbsp; wewnętrzna: <i class="n">u = x² + 2x + 3</i></p>'),
  ("<b>Krok 2.</b> Pochodna zewnętrznej, środek bez zmian:", '<p class="wz">(√u)′ = <i class="n">1/(2√(x² + 2x + 3))</i></p>'),
  ("<b>Krok 3.</b> Pochodna wewnętrznej:", '<p class="wz">u′ = <i class="n">2x + 2</i></p>'),
  ("<b>Krok 4.</b> Pomnóż:", '<p class="wz">f′(x) = <i class="n">(2x + 2)/(2√(x² + 2x + 3))</i></p>'),
  ("<b>Krok 5.</b> Wyłącz 2 w liczniku i skróć (prowadząca: „wtedy ładniej wygląda”):", '<p class="wz">f′(x) = <i class="n">(x + 1)/√(x² + 2x + 3)</i></p>'),
 ],
 bledy=["Pochodna iloczynu jako iloczyn pochodnych: (x² cos x)′ ≠ 2x · (−sin x).",
        "Zapomniana pochodna wewnętrznej (samo f′(g) bez · g′).",
        "Przy „− eˣ ln x” zmieniony znak tylko pierwszego składnika pochodnej."],
 pytania=[("(f·g)′ = ?", "f′g + fg′."),
          ("Która funkcja jest zewnętrzna w (3x² + 1)³?", "Potęga trzecia; wewnętrzna to 3x² + 1."),
          ("(sin x · ctg x)′ — jak najszybciej?", "Uprość: sin x · ctg x = cos x, więc pochodna = −sin x.")],
 zadania=[("(x² · cos x)′", "2x cos x − x² sin x."),
          ("((3x² + 1)³)′", "3(3x² + 1)² · 6x = 18x(3x² + 1)²."),
          ("(tg(x + x⁵))′", "(1 + 5x⁴)/cos²(x + x⁵)."),
          ("((x² + 1)/(x − 1))′", "[2x(x − 1) − (x² + 1)]/(x − 1)² = (x² − 2x − 1)/(x − 1)²."),
          ("(3ˣ · ctg x − eˣ · ln x)′ (ćw. 6.12)", "3ˣ ln 3 · ctg x − 3ˣ/sin²x − eˣ ln x − eˣ/x."),
          ("(e^(x²))′", "e^(x²) · 2x.")],
 wideo="m9", yt="M9"),
]
