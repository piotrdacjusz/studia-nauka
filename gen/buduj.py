"""Składa hub studiów: index.html (przedmioty + kolejka), matematyka/*.html, kolejka.json.

  cd gen && python3 buduj.py
Wideo z zajęć: wideo.json (Drive), YouTube od minuty: yt.json. Chemia i GW zostają w swoich repo — biorę spis z ich index.html.
"""
import os, re, json, html, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KOD = os.path.dirname(ROOT)
URL = "https://piotrdacjusz.github.io/studia-nauka/"
import importlib
# przedmioty z własnymi lekcjami w tym repo (moduł gen/<slug>.py: META + LEKCJE); kolejność = kolejność w kolejce
MODULY = ["mat", "rysunek", "bhp", "ti", "owi"]

CSS = """body{margin:0;font:17px/1.6 -apple-system,system-ui,sans-serif;background:#f4f3ef;color:#1b1b1b;-webkit-text-size-adjust:100%}
header{background:#1f4e3d;color:#fff;padding:14px 16px}header h1{margin:0;font-size:21px;line-height:1.3}header p{margin:4px 0 0;opacity:.85;font-size:14px}
header a{color:#fff}main{max-width:760px;margin:0 auto;padding:8px 10px 60px}a{color:#1f4e3d}
section{background:#fff;border-radius:12px;padding:12px 12px 8px;margin:16px 0;box-shadow:0 1px 3px #0002}
h2{font-size:20px;margin:4px 0 8px;color:#1f4e3d;line-height:1.3}h3{font-size:17px;margin:18px 0 6px;border-bottom:2px solid #1f4e3d22;padding-bottom:2px}
.zap{background:#eef5f0;border-left:5px solid #1f4e3d;padding:8px 12px;border-radius:6px;margin:10px 0}.zap ol,.zap ul{margin:4px 0;padding-left:20px}
.egz{background:#fff6e0;border-left:5px solid #c98a00;padding:8px 12px;border-radius:6px;margin:10px 0;font-size:16px}
.krok{margin:12px 0;padding:8px 10px;background:#f7f7f4;border-radius:8px}.krok p{margin:0 0 4px}
.wz{font-size:18px;color:#666;margin:6px 0;overflow-x:auto}.wz .n,.tab .n{color:#1a7f3c;font-style:normal;font-weight:700}
.bl li{margin:6px 0}.zad{border:1px dashed #1f4e3d;border-radius:8px;padding:8px 10px;margin:8px 0}
details{margin:6px 0}summary{color:#1f4e3d;font-weight:600}
.tab{border-collapse:collapse;font-size:16px;margin:6px 0}.tab th,.tab td{border:1px solid #ccc;padding:3px 9px;text-align:center}.tab th{background:#eef5f0}
.wid{margin:12px 0}.ram{position:relative;padding-top:56.25%;margin-top:6px}.ram iframe{position:absolute;inset:0;width:100%;height:100%;border:0;border-radius:8px}
.mala{font-size:14px;color:#555}.nav{display:flex;justify-content:space-between;gap:8px;margin:18px 0}
.nav a{flex:1;background:#1f4e3d;color:#fff;text-decoration:none;padding:12px;border-radius:10px;text-align:center;font-size:15px}
.dzis{display:block;background:#1a7f3c;color:#fff;text-decoration:none;padding:16px;border-radius:12px;text-align:center;font-size:19px;font-weight:700;margin:14px 0}
.lis li{margin:6px 0}.ok::after{content:" ✓";color:#1a7f3c;font-weight:700}"""


def strona(tytul, naglowek, podtytul, tresc, skrypt=""):
    return ('<!doctype html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{html.escape(tytul)}</title><style>{CSS}</style></head><body><header><h1>{naglowek}</h1><p>{podtytul}</p></header>'
            f'<main>{tresc}</main><script>{skrypt}</script></body></html>')


# znacznik „przeczytane” — lekcja otwarta na tym telefonie
ZNACZ = "try{var k='studia-nauka-ok',o=JSON.parse(localStorage.getItem(k)||'{}');%s}catch(e){}"


def lekcja(M, LEKCJE, i, wid, yt):
    L, slug = LEKCJE[i], M["slug"]
    h = [f'<section><h3>Problem</h3><p>{L["problem"]}</p>']
    if L.get("egzamin"):
        h.append(f'<div class="egz">🎯 <b>Egzamin / kolokwium:</b> {L["egzamin"]}</div>')
    w = wid.get(L.get("wideo", ""))
    if w and w.get("drive_id"):
        h.append(f'<h3>Z zajęć ({L["zajecia"]})</h3><div class="wid">🎬 {w["tytul"]} · {w["min"]:.0f} min, przycięte, 1,2×'
                 f'<div class="ram"><iframe src="https://drive.google.com/file/d/{w["drive_id"]}/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy"></iframe></div>'
                 f'<p class="mala"><a href="https://drive.google.com/file/d/{w["drive_id"]}/view" target="_blank" rel="noopener">Nie gra? Otwórz w Google Drive ↗</a> · źródło: {w["zrodlo"]}</p></div>')
    h.append(f'<h3>Teoria w pigułce</h3>{L["teoria"]}<div class="zap"><b>Zapamiętaj</b>{L["zapamietaj"]}</div>')
    if L.get("kroki"):
        h.append(f'<h3>{L.get("kroki_naglowek", "Przykład krok po kroku")}</h3><p><b>{L["przyklad"]}</b></p>')
        h += [f'<div class="krok"><p>{p}</p>{wz}</div>' for p, wz in L["kroki"]]
    if L.get("bledy"):
        h.append(f'<h3>{L.get("bledy_naglowek", "Typowe błędy")}</h3><ul class="bl">' + "".join(f"<li>{b}</li>" for b in L["bledy"]) + '</ul>')
    y = L.get("yt_dane") or yt.get(L.get("yt", ""))
    if y and y.get("yt_id"):
        s = int(y.get("start_s") or 0)
        h.append(f'<h3>Inaczej wytłumaczone</h3><div class="wid">▶️ {html.escape(y["tytul"])} ({html.escape(y["kanal"])}) — od {s // 60}:{s % 60:02d}'
                 f'<div class="ram"><iframe src="https://www.youtube-nocookie.com/embed/{y["yt_id"]}?start={s}" allow="fullscreen" allowfullscreen loading="lazy"></iframe></div>'
                 f'<p class="mala"><a href="https://www.youtube.com/watch?v={y["yt_id"]}&t={s}s" target="_blank" rel="noopener">Otwórz w YouTube od {s // 60}:{s % 60:02d} ↗</a></p></div>')
    h.append('<h3>Pytania kontrolne</h3>' + "".join(
        f'<div class="zad">{q}<details><summary>Odpowiedź</summary>{a}</details></div>' for q, a in L["pytania"]))
    if L.get("zadania"):
        h.append(f'<h3>{L.get("zadania_naglowek", "Zadania do przećwiczenia")}</h3><p class="mala">{L.get("zadania_opis", "Na kartce, potem sprawdź. Zdjęcie zeszytu + „sprawdź” w rozmowie 18 = ocena zadanie po zadaniu.")}</p>' + "".join(
            f'<div class="zad"><b>{n}.</b> {q}<details><summary>Rozwiązanie</summary>{a}</details></div>' for n, (q, a) in enumerate(L["zadania"], 1)))
    h.append('</section>')
    nav = '<div class="nav">' + (f'<a href="{LEKCJE[i-1]["id"]}.html">← {LEKCJE[i-1]["tytul"]}</a>' if i else '') + \
          '<a href="index.html">☰ spis</a>' + \
          (f'<a href="{LEKCJE[i+1]["id"]}.html">{LEKCJE[i+1]["tytul"]} →</a>' if i + 1 < len(LEKCJE) else '') + '</div>'
    return strona(f'{M["nazwa"]} {i+1}. {L["tytul"]}', f'{M["nazwa"]} · lekcja {i+1}<br>{L["tytul"]}',
                  f'<a href="../">studia-nauka</a> · {L["zajecia"]}', "".join(h) + nav,
                  ZNACZ % f"o['{slug}/{L['id']}']=1;localStorage.setItem(k,JSON.stringify(o))")


def spis_z(repo):
    """[(id, tytuł)] rozdziałów z gotowego podręcznika (section id=rN)."""
    t = open(os.path.join(KOD, repo, "index.html"), encoding="utf-8").read()
    return [(i, html.unescape(re.sub(r"^\d+\.\s*", "", h))) for i, h in re.findall(r'<section id="(r\d+)"><h2>([^<]*)', t)]


def main():
    wid = json.load(open(os.path.join(ROOT, "gen", "wideo.json")))
    yt = json.load(open(os.path.join(ROOT, "gen", "yt.json")))
    PRZ = []
    for nazwa_mod in MODULY:
        if not os.path.exists(os.path.join(ROOT, "gen", nazwa_mod + ".py")):
            continue
        mod = importlib.import_module(nazwa_mod)
        M, LEK = mod.META, mod.LEKCJE
        os.makedirs(os.path.join(ROOT, M["slug"]), exist_ok=True)
        for i in range(len(LEK)):
            open(os.path.join(ROOT, M["slug"], f'{LEK[i]["id"]}.html'), "w").write(lekcja(M, LEK, i, wid, yt))
        spis = "".join(f'<li><a data-k="{L["id"]}" href="{L["id"]}.html">{i+1}. {L["tytul"]}</a> <span class="mala">({L["zajecia"]})</span></li>' for i, L in enumerate(LEK))
        open(os.path.join(ROOT, M["slug"], "index.html"), "w").write(strona(
            f'{M["nazwa"]} — nauka', M["nazwa"], f'<a href="../">studia-nauka</a> · {M["opis"]}',
            f'<section><h2>Lekcje</h2><ol class="lis" style="list-style:none;padding:0">{spis}</ol><p class="mala">{M.get("stopka", "")}</p></section>',
            ZNACZ % ("[].forEach.call(document.querySelectorAll('[data-k]'),function(a){if(o['" + M["slug"] + "/'+a.dataset.k])a.classList.add('ok')})")))
        PRZ.append(dict(nazwa=M["nazwa"], opis=M["opis"],
                        lekcje=[(f'{i+1}. {L["tytul"]}', URL + f'{M["slug"]}/{L["id"]}.html', f'{M["slug"]}/{L["id"]}') for i, L in enumerate(LEK)]))
    PRZ[1:1] = [
        dict(nazwa="Chemia", opis="egzamin · dr Jaworska",
             lekcje=[(f"{n}. {t}", f"https://piotrdacjusz.github.io/chemia-nauka/#{i}", f"chemia/{i}") for n, (i, t) in enumerate(spis_z("chemia-nauka"), 1)]),
        dict(nazwa="Geometria wykreślna I", opis="kolokwium oddane 20.12 · H. Zubrowicz",
             lekcje=[(f"{n}. {t}", f"https://piotrdacjusz.github.io/gw-nauka/#{i}", f"gw/{i}") for n, (i, t) in enumerate(spis_z("gw-nauka"), 1)]),
    ]
    # kolejka: po kolei przez przedmioty (1. lekcja każdego, potem 2. …)
    kol, n = [], max(len(p["lekcje"]) for p in PRZ)
    for k in range(n):
        for p in PRZ:
            if k < len(p["lekcje"]):
                t, u, key = p["lekcje"][k]
                kol.append(dict(przedmiot=p["nazwa"], tytul=t, url=u, klucz=key))
    json.dump(kol, open(os.path.join(ROOT, "kolejka.json"), "w"), ensure_ascii=False, indent=1)
    bloki = "".join(
        f'<section><h2>{p["nazwa"]}</h2><p class="mala">{p["opis"]}</p><ol class="lis">' +
        "".join(f'<li><a data-k="{key}" href="{u}">{html.escape(re.sub(r"^[0-9]+[.] ", "", t))}</a></li>' for t, u, key in p["lekcje"]) + '</ol></section>'
        for p in PRZ)
    open(os.path.join(ROOT, "index.html"), "w").write(strona(
        "Studia — nauka", "Budownictwo ULT · semestr 1", "podręczniki przedmiotów, lekcja na dziś",
        '<a class="dzis" href="dzis.html">▶ Lekcja na dziś</a>'
        '<p class="mala">Kolejka idzie po kolei przez przedmioty; nowa lekcja codziennie rano i po starcie Maxa.</p>' + bloki,
        ZNACZ % "[].forEach.call(document.querySelectorAll('[data-k]'),function(a){if(o[a.dataset.k])a.classList.add('ok')})"))
    if not os.path.exists(os.path.join(ROOT, "dzis.html")):
        dzis(kol[0], 1, len(kol))
    print(", ".join(f'{p["nazwa"]} {len(p["lekcje"])}' for p in PRZ), f"— kolejka {len(kol)}")


def dzis(poz, nr, ile):
    """dzis.html — przekierowanie na lekcję dnia (pisze też bin/lekcja-dnia.py)."""
    u = poz["url"]
    open(os.path.join(ROOT, "dzis.html"), "w").write(
        f'<!doctype html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>Lekcja na dziś</title></head><body style="font:18px system-ui;padding:20px">'
        f'<p>{datetime.date.today():%d.%m} · lekcja {nr}/{ile}: <a href="{u}">{html.escape(poz["przedmiot"])} — {html.escape(poz["tytul"])}</a></p>'
        f'<script>{ZNACZ % ("o[" + json.dumps(poz["klucz"]) + "]=1;localStorage.setItem(k,JSON.stringify(o))")}'
        f'location.replace({json.dumps(u)})</script></body></html>')


if __name__ == "__main__":
    main()
