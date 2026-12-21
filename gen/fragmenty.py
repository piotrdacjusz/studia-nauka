"""Wycinki z zajęć dla przedmiotu: <slug>_fragmenty.json → bin/ciach-wyklad.py → Drive prywatny → wideo.json.

  python3 fragmenty.py <slug> "<Nazwa folderu na Drive, np. BHP fragmenty>"
Pomija wycinki, które już są w wideo.json z drive_id. Drive ID czyta z xattr montowanego Drive (czeka do ~30 min na synchronizację).
Przebiegi odpalaj po kolei (cięcie zjada CPU); zapis wideo.json i tak dokłada tylko własne klucze.
"""
import os, sys, json, shutil, subprocess, time

GEN = os.path.dirname(os.path.abspath(__file__))
CIACH = "/Users/piotr/Documents/Obsidian Vault/Majordomus/bin/ciach-wyklad.py"
DRIVE = os.path.expanduser("~/Library/CloudStorage/GoogleDrive-piotrdacjusz@gmail.com/Mój dysk/18 Studia Budownictwo")
ROB = os.path.expanduser("~/5plus-media/fragmenty")


def main():
    slug, folder = sys.argv[1], sys.argv[2]
    fr = json.load(open(os.path.join(GEN, f"{slug}_fragmenty.json")))
    wpath = os.path.join(GEN, "wideo.json")
    wid = json.load(open(wpath))
    D = os.path.join(DRIVE, folder)
    os.makedirs(D, exist_ok=True)
    os.makedirs(ROB, exist_ok=True)
    czeka = []
    for f in fr:
        k = f["klucz"]
        if wid.get(k, {}).get("drive_id"):
            continue
        lok = os.path.join(ROB, k + ".mp4")
        if not os.path.exists(lok):
            subprocess.run(["/usr/bin/python3", CIACH, f["mp4"], lok] + f["zakresy"], check=True)
        cel = os.path.join(D, f["plik"].replace("/", "-") + ".mp4")
        if not os.path.exists(cel):
            shutil.copy(lok, cel)
        dl = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", lok],
                                  capture_output=True, text=True).stdout)
        wid[k] = dict(plik=os.path.basename(cel), tytul=f["tytul"], zrodlo=f["zrodlo"], min=dl / 60)
        czeka.append((k, cel))
    for _ in range(120):
        for k, cel in czeka:
            if not wid[k].get("drive_id"):
                r = subprocess.run(["xattr", "-p", "com.google.drivefs.item-id#S", cel], capture_output=True, text=True)
                if r.returncode == 0 and r.stdout.strip() and not r.stdout.startswith("local"):
                    wid[k]["drive_id"] = r.stdout.strip()
        if all(wid[k].get("drive_id") for k, _ in czeka):
            break
        time.sleep(15)
    swieze = json.load(open(wpath))  # inny przebieg mógł w międzyczasie dopisać swoje klucze
    swieze.update({k: wid[k] for k, _ in czeka})
    json.dump(swieze, open(wpath + ".tmp", "w"), ensure_ascii=False, indent=1)
    os.replace(wpath + ".tmp", wpath)
    brak = [k for k, _ in czeka if not wid[k].get("drive_id")]
    print(f"{slug}: {len(czeka)} nowych wycinków" + (f", bez drive_id: {brak}" if brak else ""))


if __name__ == "__main__":
    main()
