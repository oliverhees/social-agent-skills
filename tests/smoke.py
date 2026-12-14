#!/usr/bin/env python3
"""Smoke test: every pack's skills are valid and every humanizer actually works.
No network, no keys. Run: python3 tests/smoke.py"""
import json, os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLOP = ("In der heutigen schnelllebigen Welt ist KI ein echter Gamechanger – nicht nur für Konzerne, "
        "sondern auch für Selbstständige.​ Darüber hinaus bietet sie eine nahtlose, ganzheitliche "
        "Lösung, die dein Business aufs nächste Level hebt.\nDas Ergebnis?\nMehr Zeit, mehr Fokus und mehr "
        "Umsatz.\nLetztendlich geht es darum, Potenzial zu entfalten. Was denkt ihr?\n")
HUMAN = ("Letzte Woche hat mich ein fehlender Vertrag 4.200 Euro gekostet.\n\nDer Kunde war nett, das Projekt "
         "lief gut, und am Ende hieß es halt: \"Das war so nicht abgemacht.\" Ich hatte nur eine Mail. Keine "
         "Unterschrift, kein Leistungsumfang.\n\nSeitdem schicke ich vor jedem Projekt eine Seite mit drei "
         "Punkten: was ich liefere, bis wann, und was es kostet. Dauert 10 Minuten.\n\nSeit März hatte ich "
         "keinen einzigen Streit mehr über den Umfang.\n\nWas steht bei dir im Angebot, das du eigentlich in "
         "den Vertrag schreiben müsstest?\n")
FM = re.compile(r"\A---\nname: ([\w-]+)\ndescription: >-\n(.*?)\n---\n", re.S)

fails, checks = [], 0
def ok(cond, msg):
    global checks
    checks += 1
    if not cond:
        fails.append(msg)

tmp = tempfile.mkdtemp()
slop_f, human_f = os.path.join(tmp, "slop.txt"), os.path.join(tmp, "human.txt")
open(slop_f, "w").write(SLOP); open(human_f, "w").write(HUMAN)

packs = sorted(d for d in os.listdir(os.path.join(ROOT, "packs")) if os.path.isdir(os.path.join(ROOT, "packs", d)))
for pack in packs:
    sk = os.path.join(ROOT, "packs", pack, "skills")
    for s in sorted(os.listdir(sk)):
        p = os.path.join(sk, s, "SKILL.md")
        ok(os.path.exists(p), f"{pack}/{s}: SKILL.md missing")
        if os.path.exists(p):
            m = FM.match(open(p, encoding="utf-8").read())
            ok(bool(m) and m.group(1) == s, f"{pack}/{s}: frontmatter name mismatch")
            ok(bool(m) and len(" ".join(m.group(2).split())) <= 1024, f"{pack}/{s}: description too long")
        for f in os.listdir(os.path.join(sk, s)):
            if f.endswith(".json"):
                try:
                    json.load(open(os.path.join(sk, s, f), encoding="utf-8")); ok(True, "")
                except Exception as e:
                    ok(False, f"{pack}/{s}/{f}: invalid JSON ({e})")
    human = [d for d in os.listdir(sk) if d.endswith("-human")]
    ok(len(human) == 1, f"{pack}: no humanizer")
    if not human:
        continue
    h = os.path.join(sk, human[0])
    run = lambda *a: subprocess.run([sys.executable, "-I", *a], capture_output=True, text=True)
    r = run(os.path.join(h, "humanize.py"), slop_f, "--json")
    ok(r.returncode == 0, f"{pack}: humanize.py crashed: {r.stderr[-300:]}")
    if r.returncode == 0:
        d = json.loads(r.stdout)
        ok("​" not in d["text"], f"{pack}: zero-width space not removed")
        ok("Gamechanger" not in d["text"], f"{pack}: German slop not replaced")
        ok(d["report"]["lang"] == "de", f"{pack}: language not detected as de")
        ok(len(d["report"]["structures"]) >= 2, f"{pack}: structural tells not flagged")
    for f, want in ((slop_f, "FLAGGED"), (human_f, "PASS")):
        r = run(os.path.join(h, "detect.py"), f, "--json")
        v = json.loads(r.stdout)["verdict"] if r.stdout else "?"
        ok(v == want, f"{pack}: detect.py on {os.path.basename(f)} -> {v}, expected {want}")
    plat = json.load(open(os.path.join(h, "platform.json"), encoding="utf-8"))
    for field in plat["fields"]:
        r = run(os.path.join(h, "fit.py"), human_f, "--field", field, "--json")
        ok(r.returncode in (0, 1) and r.stdout.strip().startswith("{"), f"{pack}: fit.py --field {field} crashed")
    print(f"  ✅ {pack:<16} {len(os.listdir(sk)):>2} skills")

print(f"\n{checks} checks, {len(fails)} failed")
for f in fails:
    print("  ❌", f)
sys.exit(1 if fails else 0)
