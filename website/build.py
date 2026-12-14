#!/usr/bin/env python3
"""Statische Website für Social Agent Skills: Landing (Pro), Gratis-Kurs, Rechtsseiten. DE + EN.
   python3 build.py  ->  dist/
   Alle Einstellungen stehen in CONFIG."""
import html, json, os, re, shutil
import markdown

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = f"{ROOT}/dist"

CONFIG = {
    # >>> HIER EINTRAGEN, sobald das Produkt in Digistore24 angelegt ist <<<
    "checkout_url": "https://www.digistore24.com/product/DEINE-PRODUKT-ID",
    "price": 47,              # regulärer Preis in Euro
    "launch_price": 29,       # Launch-Preis in Euro
    "launch_end": "2026-12-22T23:59:00+01:00",   # Ende des Launch-Preises (ISO mit Zeitzone)
    "free_repo": "https://github.com/oliverhees/social-agent-skills",
    "community": "https://aiianer.de",
    "contact_mail": "hi@aiianer.de",
    "site_url": "https://social-agent-skills.com/",
}

CHANNELS = [  # key, name, skills pro, free writer, pro highlight DE, pro highlight EN
    ("li", "LinkedIn", 13, "/li-post", "Karussells, Profil-Score, DMs, Postfach", "carousels, profile score, DMs, inbox"),
    ("ig", "Instagram", 14, "/ig-reel", "Karussells, Stories, Keyword-DMs, Captions", "carousels, stories, keyword DMs, captions"),
    ("tt", "TikTok", 13, "/tt-script", "TikTok-SEO, Foto-Modus, Trends, Video-Antworten", "TikTok SEO, photo mode, trends, video replies"),
    ("ys", "YouTube Shorts", 12, "/ys-script", "Schnittplan, Titel + Related Video, Kanal-Score", "cut plan, title + related video, channel score"),
    ("fb", "Facebook", 13, "/fb-post", "Reels, Gruppen, Messenger, Seiten-Score", "reels, groups, messenger, page score"),
    ("pin", "Pinterest", 12, "/pin-pin", "Boards, Pin-Design, Video-Pins, Saisonplan", "boards, pin design, video pins, seasonal plan"),
    ("x", "X", 13, "/x-post", "Threads, lange Posts, Reply-Strategie, DMs", "threads, long posts, reply strategy, DMs"),
]

T = {
 "de": dict(
  lang="de", other="en", other_label="EN", home="", course_dir="kurs", imprint_dir="impressum", privacy_dir="datenschutz", thanks_dir="danke",
  nav_channels="Kanäle", nav_course="Gratis-Kurs", nav_faq="FAQ", buy="Pro holen", buy_full="Pro holen",
  reassure="Einmal zahlen · kein Abo · Installation per Einmal-Prompt",
  ticker="Launch-Preis {lp} € statt {p} € ★ endet in <b data-cd>7 Tagen</b>",
  title="Social Agent Skills · 7 Social-Media-Spezialisten für Claude",
  desc="90 Claude-Skills für LinkedIn, Instagram, TikTok, YouTube Shorts, Facebook, Pinterest und X. Mit deutschem Humanizer, Algorithmus-Playbooks 2026 und Gratis-Kurs.",
  hero_kicker="Für Claude Code · Stand Dezember 2026",
  hero_h="Sieben Kanäle. Eine Stimme. Kein KI-Slop.",
  hero_p="Social Agent Skills geben Claude einen Spezialisten pro Plattform. Jeder kennt die Regeln seines Kanals 2026, schreibt in deiner Stimme und prüft jeden Entwurf mit einem Humanizer, bevor du ihn siehst. Gepostet wird erst, wenn du Ja sagst.",
  hero_free="Erst den Gratis-Kurs ansehen →",
  badge="Launch-Preis", badge_ends="endet in",
  know_label="Was die Skills wissen", know_h="Sieben Plattformen, sieben Regelwerke.",
  know_p="Jede Zahl im Paket hat eine Quelle und eine Beleg-Stärke. Ein paar Beispiele aus den Playbooks:",
  know=[("LinkedIn","„Kommentiere KEYWORD“ kostet seit dem 27.07.2026 im Schnitt 47 % Reichweite."),
        ("Instagram","Sends pro Reichweite ist laut Mosseri der Hebel für Nicht-Follower. Hartes Limit: 5 Hashtags."),
        ("TikTok","Wiedergabezeit pro Impression statt Views. Creator Rewards nur für Originale über 1 Minute."),
        ("YouTube Shorts","„Angesehen vs. weggewischt“ ist der erste Filter. Jeder Short braucht ein Related Video."),
        ("Facebook","Originalität ist seit März 2026 Ranking-Regel. Viele Seiten: 2 Link-Posts pro Monat."),
        ("Pinterest","Suchmaschine statt Feed. Keyword vorn im Titel, frische Pins, Saison 45–90 Tage vorher."),
        ("X","Aus X' offenem Code: Antworten werden von einem Sprachmodell mit 0–3 bewertet.")],
  obj_label="Du denkst vielleicht …",
  obj=[("„KI-Texte klingen doch immer nach KI.“","Darum läuft jeder Entwurf durch den Humanizer: 223 Floskeln, unsichtbare Zeichen, Gedankenstriche raus, fünf Checks, Plattform-Regeln. Erst ab Mensch-Score 70 siehst du ihn.","#humanizer","So sieht der Check aus"),
       ("„Das ist bestimmt kompliziert.“","Ein Prompt in Claude Code, und Claude installiert alles selbst. Danach tippst du eine Zeile wie /li-post und eine Idee.","#so-gehts","So läuft es ab"),
       ("„Eine Plattform ist wie die andere.“","Eben nicht. LinkedIn bestraft, was Instagram belohnt. Darum gibt es sieben Spezialisten statt einem Prompt.","#kanaele","Die sieben Kanäle")],
  term_label="Live-Ablauf", term_h="Und der Spezialist arbeitet.",
  term_cmd="/li-post Angebote von 5 Stunden auf 20 Minuten, mit einer Vorlage",
  term_steps=[("Stimme geladen","voice.md, 3 eigene Posts","0,4 s"),("Plattform-Regeln geladen","LinkedIn 2026, 21 Hook-Formeln","0,2 s"),("3 Hooks vorgeschlagen","#17 Zeitanker · #12 Vergleich · #3 Fehler","4 s"),("Entwurf geschrieben","1.240 Zeichen, Absätze 1–3 Zeilen","9 s"),("Humanizer","9 Artefakte entfernt, 0 Strukturmuster offen","1 s"),("Plattform-Check","0 Hashtags · kein Link · Zeile 1 = 64 Zeichen","0,1 s"),("Mensch-Score 84","PASS","")],
  term_end="Wartet auf dein Ja.",
  term_note="Beispielablauf. Zeiten und Werte variieren je nach Idee und Rechner.",
  how_label="So geht's", how_h="Drei Schritte. Dann läuft es.",
  how=[("Installieren","Einen Prompt in Claude Code einfügen. Claude klont das Repo, installiert die Kanäle, die du willst, und testet alles."),
       ("Einmal deine Stimme","Drei eigene Posts einfügen: „Schreib meine voice.md daraus.“ Alle sieben Pakete nutzen dieselbe Datei."),
       ("Eine Idee tippen","/li-post, /ig-reel, /tt-script … plus eine Sache, die diese Woche passiert ist. Du bekommst Hooks, Entwurf, Score und gibst frei.")],
  ch_label="Die sieben Spezialisten", ch_h="Ein Profi pro Kanal.", ch_skills="Skills in Pro", ch_free="Gratis:",
  hum_label="Der Humanizer", hum_h="Erst putzen. Dann messen. Dann du.",
  hum_p="Ein echter Testlauf mit einem typischen KI-Text. Drei kleine Programme, die lokal laufen. Nichts wird hochgeladen.",
  hum_stages=[("Roh","21,9","FLAGGED"),("Nach Automatik","48,7","FLAGGED"),("Nach deiner Überarbeitung","87,5","PASS")],
  hum_checks=[("Burstiness","87,3"),("Specificity","100"),("Slop Density","100"),("Fingerprint","100"),("Voice","78,9")],
  hum_note="Werte der dritten Stufe: menschlich überarbeiteter Text mit eigener Geschichte und Zahl. Lokale Heuristiken, keine Detektor-API. Niemand kann „unerkennbar“ versprechen.",
  inbox_label="Was drin ist", inbox_h="Alles, was ein Social-Media-Team macht.",
  inbox=[("90 Skills, 7 Pakete","Jeder Kanal einzeln installierbar, ein Claude-Code-Plugin pro Kanal."),
         ("Hook-Formel-Banken","20–22 pro Kanal, mit deutschen Beispielen und der typischen Falle."),
         ("Humanizer DE + EN","223 Floskeln, 5 Checks, Plattform-Check mit Zeichenzählung wie die Plattform."),
         ("Algorithmus-Playbooks","Pro Kanal Signale, Mythen, 10+ Secret Hacks, Quellen. Update alle 90 Tage."),
         ("Wochenpläne","Was, wann, welches Format, und wer vorher kommentiert wird."),
         ("Profil-Scores","100-Punkte-Raster pro Kanal plus Neufassung in Fix-Reihenfolge."),
         ("Audits","Deine echten Zahlen: Saves, Sends, Antworten, Wiedergabezeit statt Likes."),
         ("Publish nach Ja","Copy-Block oder Einplanen über Zernio. Nie ohne dein ausdrückliches Ja.")],
  price_label="Der Preis", price_h="Einmal zahlen. Behalten.",
  receipt=[("90 Skills für 7 Kanäle",""),("Humanizer Deutsch + Englisch",""),("Algorithmus-Playbooks 2026 mit Quellen",""),("Hook-Banken, Profil-Scores, Pläne, Audits",""),("Playbook-Updates alle 90 Tage",""),("Installation per Einmal-Prompt, kein GitHub nötig","")],
  receipt_total="Heute", receipt_once="einmalig · kein Abo", receipt_thanks="danke · jetzt geh posten",
  vs_free="Lieber erst testen? Die Gratis-Version mit 28 Skills liegt offen auf GitHub.",
  rest_label="Laufen lassen", rest_h="Du sagst nur noch Ja.",
  rest_p="Montag 30 Minuten: Plan für die Woche, Entwürfe für jeden Slot, Antworten auf deine Kommentare. Der Rest der Woche: freigeben, posten, leben. Die Skills machen die Fleißarbeit, du behältst das letzte Wort.",
  rest_req="Du brauchst: Claude Code (Claude Pro, Max, Team oder API), Python 3.8+, git. Mac, Windows (WSL) oder Linux.",
  course_label="Gratis-Kurs", course_h="Sechs Lektionen. Kostenlos. Ohne Anmeldung.",
  course_p="Text und Bild, in deinem Tempo. Am Ende ist alles installiert und dein erster Post ist draußen.",
  course_cta="Kurs starten", minutes="Min.",
  faq_label="FAQ", faq_h="Fragen, die immer kommen.",
  faq=[("Brauche ich Programmierkenntnisse?","Nein. Du fügst einen Prompt in Claude Code ein, Claude erledigt Installation und Test. Danach tippst du Sätze, keine Befehle."),
       ("Welches Claude brauche ich?","Claude Code, enthalten in Claude Pro, Max, Team oder über die API. Die Skills funktionieren auch mit anderen Agenten, die SKILL.md-Dateien laden."),
       ("Postet das automatisch auf meine Kanäle?","Nein. Jeder Skill wartet auf dein ausdrückliches Ja. Danach bekommst du einen Copy-Block oder, wenn du Zernio verbunden hast, wird über die offizielle API eingeplant. Keine Bots, keine Browser-Automation."),
       ("Klingt das dann nicht trotzdem nach KI?","Der Humanizer entfernt die typischen Spuren und misst fünf Signale. Die letzten Prozent kommen aus deiner voice.md und deinen echten Zahlen. Die Skills erfinden nie Zahlen oder Kunden."),
       ("Sind die Skills auf Deutsch?","Ja, geschrieben für den deutschsprachigen Raum. Der Humanizer kann Deutsch und Englisch. Auf Wunsch antworten die Skills auf Englisch."),
       ("Was ist der Unterschied zur Gratis-Version?","Gratis: 28 Skills (Schreiber, Kommentare, Humanizer, Algorithmus-Teaser pro Kanal). Pro: 90 Skills mit Plänen, Audits, Profil-Scores, DMs, Repurposing, allen Formaten, vollen Playbooks und Publish."),
       ("Wie bekomme ich Zugang?","Direkt nach dem Kauf landest du in deinem Mitgliederbereich und bekommst eine Mail mit Login-Link. Dort erzeugst du deinen persönlichen Install-Prompt, fügst ihn in Claude Code ein, und Claude installiert alles. Kein GitHub-Konto nötig."),
       ("Warum funktioniert der Install-Link nur einmal?","Damit dein Zugang deiner bleibt. Jeder Prompt enthält einen Download-Link, der nach einem Aufruf erlischt. Für einen zweiten Rechner oder eine Neuinstallation erzeugst du im Mitgliederbereich einfach einen neuen Prompt (bis zu 5)."),
       ("Was heißt „Updates alle 90 Tage“?","Algorithmen ändern sich. Die Playbooks werden regelmäßig mit Quellen aktualisiert. Im Mitgliederbereich holst du dir dafür einen Update-Prompt; deine voice.md bleibt unberührt."),
       ("Ist das ein Abo?","Nein. Einmal zahlen, behalten."),
       ("Garantiert mir das Reichweite?","Nein. Niemand kann dir Reichweite verkaufen. Die Skills bringen das Wissen und die Struktur. Ergebnisse hängen von deinem Thema, deinen Inhalten und deiner Konstanz ab.")],
  final_h="Launch-Preis noch", final_after="Danach {p} €.", final_over="Jetzt {p} € einmalig.",
  foot_about="Social Agent Skills ist ein Projekt von Oliver Hees aka Aiianer. Sieben Social-Media-Spezialisten für Claude.",
  foot_links="Links", foot_legal="Rechtliches", imprint="Impressum", privacy="Datenschutz", gh_free="GitHub (Gratis-Version)", community="AIIANER Community",
  fine="Ergebnisse hängen von dir ab. LinkedIn, Instagram, Facebook, TikTok, YouTube, Pinterest und X sind Marken ihrer Inhaber; dieses Projekt ist unabhängig und nicht mit ihnen verbunden. Claude ist eine Marke von Anthropic.",
  lesson="Lektion", back_course="← Zur Kursübersicht", next="Nächste Lektion →", prev="← Vorherige", done_course="Kurs geschafft. Weiter mit Pro →",
  course_title="Gratis-Kurs: Social Agent Skills in 6 Lektionen", course_desc="Kostenloser Kurs in Text und Bild: warum KI-Posts 2026 scheitern, Installation, deine Stimme, erster Post, Humanizer, Wochen-Workflow.",
  course_side_h="Mehr als posten?", course_side_p="Pro bringt Pläne, Audits, Profil-Scores, DMs und volle Playbooks für alle sieben Kanäle.",
 ),
 "en": dict(
  lang="en", other="de", other_label="DE", home="en/", course_dir="en/course", imprint_dir="en/imprint", privacy_dir="en/privacy", thanks_dir="en/thanks",
  nav_channels="Channels", nav_course="Free course", nav_faq="FAQ", buy="Get Pro", buy_full="Get Pro",
  reassure="Pay once · no subscription · install with a one-time prompt",
  ticker="Launch price €{lp} instead of €{p} ★ ends in <b data-cd>7 days</b>",
  title="Social Agent Skills · 7 social media specialists for Claude",
  desc="90 Claude skills for LinkedIn, Instagram, TikTok, YouTube Shorts, Facebook, Pinterest and X. German + English humanizer, 2026 algorithm playbooks and a free course.",
  hero_kicker="For Claude Code · as of December 2026",
  hero_h="Seven channels. One voice. No AI slop.",
  hero_p="Social Agent Skills give Claude one specialist per platform. Each knows its channel's 2026 rules, writes in your voice and checks every draft with a humanizer before you see it. Nothing posts until you say yes.",
  hero_free="Take the free course first →",
  badge="Launch price", badge_ends="ends in",
  know_label="What the skills know", know_h="Seven platforms, seven rulebooks.",
  know_p="Every number in the pack has a source and an evidence level. A few examples from the playbooks:",
  know=[("LinkedIn","\"Comment KEYWORD\" posts lose 47 % reach on average since 27 Jul 2026."),
        ("Instagram","Per Mosseri, sends per reach drive non-follower reach. Hard cap: 5 hashtags."),
        ("TikTok","Watch time per impression, not views. Creator Rewards only pay for originals over 1 minute."),
        ("YouTube Shorts","\"Viewed vs. swiped away\" is the first filter. Every Short needs a related video."),
        ("Facebook","Originality became a ranking rule in Mar 2026. Many Pages: 2 link posts per month."),
        ("Pinterest","A search engine, not a feed. Keyword first in the title, fresh pins, seasonal 45–90 days ahead."),
        ("X","From X's open-sourced code: replies are graded 0–3 by a language model.")],
  obj_label="You might be thinking …",
  obj=[("\"AI text always sounds like AI.\"","That's why every draft runs through the humanizer: 223 stock phrases, invisible characters, dashes out, five checks, platform rules. You only see it at human score 70+.","#humanizer","See the check"),
       ("\"This must be complicated.\"","One prompt in Claude Code and Claude installs everything. Then you type a line like /li-post and an idea.","#how","How it runs"),
       ("\"One platform is like the other.\"","It isn't. LinkedIn punishes what Instagram rewards. That's why there are seven specialists, not one prompt.","#channels","The seven channels")],
  term_label="Live run", term_h="And the specialist gets to work.",
  term_cmd="/li-post proposals from 5 hours to 20 minutes with one template",
  term_steps=[("Voice loaded","voice.md, 3 own posts","0.4 s"),("Platform rules loaded","LinkedIn 2026, 21 hook formulas","0.2 s"),("3 hooks proposed","#17 time anchor · #12 comparison · #3 mistake","4 s"),("Draft written","1,240 chars, 1–3 line paragraphs","9 s"),("Humanizer","9 artifacts removed, 0 patterns open","1 s"),("Platform check","0 hashtags · no link · line 1 = 64 chars","0.1 s"),("Human score 84","PASS","")],
  term_end="Waiting for your yes.",
  term_note="Example run. Times and values vary with the idea and machine.",
  how_label="How it works", how_h="Three steps. Then it runs.",
  how=[("Install","Paste one prompt into Claude Code. Claude clones the repo, installs the channels you want and tests everything."),
       ("Your voice, once","Paste three of your posts: \"Write my voice.md from these.\" All seven packs use the same file."),
       ("Type an idea","/li-post, /ig-reel, /tt-script … plus one thing that happened this week. You get hooks, a draft, a score, and you approve.")],
  ch_label="The seven specialists", ch_h="One pro per channel.", ch_skills="skills in Pro", ch_free="Free:",
  hum_label="The humanizer", hum_h="Clean first. Then measure. Then you.",
  hum_p="A real test run on a typical AI text. Three small programs that run locally. Nothing is uploaded.",
  hum_stages=[("Raw","21.9","FLAGGED"),("After automatic pass","48.7","FLAGGED"),("After your rewrite","87.5","PASS")],
  hum_checks=[("Burstiness","87.3"),("Specificity","100"),("Slop density","100"),("Fingerprint","100"),("Voice","78.9")],
  hum_note="Stage three: a human rewrite with an own story and number. Local heuristics, no detector API. Nobody can promise \"undetectable\".",
  inbox_label="What's inside", inbox_h="Everything a social media team does.",
  inbox=[("90 skills, 7 packs","Install each channel on its own, one Claude Code plugin per channel."),
         ("Hook formula banks","20–22 per channel, with examples and the typical trap."),
         ("Humanizer DE + EN","223 stock phrases, 5 checks, platform check counting characters like the platform."),
         ("Algorithm playbooks","Signals, myths, 10+ secret hacks, sources per channel. Updated every 90 days."),
         ("Weekly plans","What, when, which format, and who to engage with first."),
         ("Profile scores","100-point rubric per channel plus rewrites in fix order."),
         ("Audits","Your real numbers: saves, sends, replies, watch time instead of likes."),
         ("Publish after yes","Copy block or scheduling via Zernio. Never without your explicit yes.")],
  price_label="The price", price_h="Pay once. Keep it.",
  receipt=[("90 skills for 7 channels",""),("Humanizer German + English",""),("2026 algorithm playbooks with sources",""),("Hook banks, profile scores, plans, audits",""),("Playbook updates every 90 days",""),("Install with a one-time prompt, no GitHub needed","")],
  receipt_total="Today", receipt_once="one-time · no subscription", receipt_thanks="thank you · now go post",
  vs_free="Want to try first? The free edition with 28 skills is open on GitHub.",
  rest_label="Set it going", rest_h="You just say yes.",
  rest_p="Monday, 30 minutes: plan for the week, drafts for every slot, replies to your comments. The rest of the week: approve, post, live. The skills do the busywork, you keep the last word.",
  rest_req="You need: Claude Code (Claude Pro, Max, Team or API), Python 3.8+, git. Mac, Windows (WSL) or Linux.",
  course_label="Free course", course_h="Six lessons. Free. No sign-up.",
  course_p="Text and pictures, at your pace. At the end everything is installed and your first post is out.",
  course_cta="Start the course", minutes="min",
  faq_label="FAQ", faq_h="Questions that always come up.",
  faq=[("Do I need to code?","No. You paste one prompt into Claude Code and Claude handles install and test. After that you type sentences, not commands."),
       ("Which Claude do I need?","Claude Code, included in Claude Pro, Max, Team or via the API. The skills also work with other agents that load SKILL.md files."),
       ("Does it post to my channels automatically?","No. Every skill waits for your explicit yes. Then you get a copy block, or, if you've connected Zernio, it schedules via the official API. No bots, no browser automation."),
       ("Won't it still sound like AI?","The humanizer removes the typical tells and measures five signals. The last points come from your voice.md and your real numbers. The skills never invent numbers or clients."),
       ("Are the skills in English?","They're written for German-speaking creators and answer in German by default. Say \"answer in English\" and they will. The humanizer handles both languages."),
       ("What's the difference to the free edition?","Free: 28 skills (writer, comments, humanizer, algorithm teaser per channel). Pro: 90 skills with plans, audits, profile scores, DMs, repurposing, all formats, full playbooks and publishing."),
       ("How do I get access?","Right after buying you land in your member area and get an email with a login link. There you create your personal install prompt, paste it into Claude Code, and Claude installs everything. No GitHub account needed."),
       ("Why does the install link only work once?","So your access stays yours. Each prompt contains a download link that expires after one use. For a second machine or a reinstall, just create a new prompt in the member area (up to 5)."),
       ("What does \"updates every 90 days\" mean?","Algorithms change. The playbooks are refreshed regularly with sources. Grab an update prompt in the member area; your voice.md stays untouched."),
       ("Is it a subscription?","No. Pay once, keep it."),
       ("Does this guarantee reach?","No. Nobody can sell you reach. The skills bring the knowledge and the structure. Results depend on your topic, your content and your consistency.")],
  final_h="Launch price for", final_after="Then €{p}.", final_over="Now €{p}, one-time.",
  foot_about="Social Agent Skills is a project by Oliver Hees aka Aiianer. Seven social media specialists for Claude.",
  foot_links="Links", foot_legal="Legal", imprint="Imprint", privacy="Privacy", gh_free="GitHub (free edition)", community="AIIANER Community",
  fine="Results depend on you. LinkedIn, Instagram, Facebook, TikTok, YouTube, Pinterest and X are trademarks of their owners; this project is independent and not affiliated with them. Claude is a trademark of Anthropic.",
  lesson="Lesson", back_course="← Back to the course", next="Next lesson →", prev="← Previous", done_course="Course done. Continue with Pro →",
  course_title="Free course: Social Agent Skills in 6 lessons", course_desc="Free course in text and pictures: why AI posts fail in 2026, install, your voice, first post, humanizer, weekly workflow.",
  course_side_h="More than posting?", course_side_p="Pro adds plans, audits, profile scores, DMs and full playbooks for all seven channels.",
 ),
}

e = html.escape


def rel(depth, path):
    return ("../" * depth) + path


def price_str(lang, n):
    return f"{n} €" if lang == "de" else f"€{n}"


def page(t, depth, path_here, path_other, title, desc, body, og_img="assets/img/og.jpg"):
    R = lambda p: rel(depth, p)
    buy = CONFIG["checkout_url"]
    lp, p = CONFIG["launch_price"], CONFIG["price"]
    ticker_item = t["ticker"].format(lp=lp, p=p)
    tick = "".join(f"<span>{ticker_item}</span>" for _ in range(8))
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="Product landing page and free course website for Social Agent Skills, a set of Claude Code skills for seven social media channels. Visitors read about the channels, the humanizer and the price, and work through six illustrated lessons. Modern light layout with tight sans headlines, italic serif accents, a reach calculator and cut-paper robot illustrations per channel.">
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{CONFIG['site_url']}{og_img}">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{R('assets/favicon.svg')}" type="image/svg+xml">
<link rel="alternate" hreflang="{t['other']}" href="{R(path_other)}">
<link rel="stylesheet" href="{R('assets/style.css')}">
</head>
<body data-end="{CONFIG['launch_end']}" data-lp="{lp}" data-p="{p}" data-lang="{t['lang']}">
<div class="ticker" aria-hidden="true"><div>{tick}{tick}</div></div>
<nav class="nav"><div class="wrap">
 <a class="logo" href="{R(t['home'] or './')}"><i>7</i>social agent skills</a>
 <a class="l" href="{R(t['home'] or './')}#{'kanaele' if t['lang']=='de' else 'channels'}">{t['nav_channels']}</a>
 <a class="l" href="{R(t['course_dir'] + '/')}">{t['nav_course']}</a>
 <a class="l" href="{R(t['home'] or './')}#faq">{t['nav_faq']}</a>
 <a class="l" href="/mitglieder/login?lang={t['lang']}">Login</a>
 <a class="lang" href="{R(path_other)}" hreflang="{t['other']}">{t['other_label']}</a>
 <a class="btn buy" href="{e(buy)}">{t['buy']} <span class="p"><span data-price>{price_str(t['lang'], lp)}</span></span></a>
</div></nav>
{body}
<footer><div class="wrap">
 <div><a class="logo" href="{R(t['home'] or './')}"><i>7</i>social agent skills</a><p style="margin-top:14px;max-width:420px">{t['foot_about']}</p></div>
 <div><strong>{t['foot_links']}</strong><ul><li><a href="{CONFIG['free_repo']}">{t['gh_free']}</a></li><li><a href="{R(t['course_dir'] + '/')}">{t['nav_course']}</a></li><li><a href="{CONFIG['community']}">{t['community']}</a></li><li><a href="/mitglieder/login?lang={t['lang']}">{'Mitglieder-Login' if t['lang']=='de' else 'Member login'}</a></li></ul></div>
 <div><strong>{t['foot_legal']}</strong><ul><li><a href="{R(t['imprint_dir'] + '/')}">{t['imprint']}</a></li><li><a href="{R(t['privacy_dir'] + '/')}">{t['privacy']}</a></li><li>{CONFIG['contact_mail']}</li></ul></div>
 <p class="fine">© 2026 Oliver Hees aka Aiianer · {t['fine']}</p>
</div></footer>
<script src="{R('assets/site.js')}"></script>
</body></html>
"""


NEW = {
 "de": dict(
  hero_pill_b="Neu", hero_pill="90 Claude-Skills · 7 Kanäle · Stand Dez. 2026",
  hero_h='Mehr Reichweite. Auf sieben Kanälen. <em>In deiner Stimme.</em>',
  hero_p="KI-Posts verschenken 2026 messbar Reichweite. Social Agent Skills geben Claude einen Spezialisten pro Plattform: Er kennt die Reichweiten-Killer seines Kanals, schreibt wie du und prüft jeden Entwurf, bevor du ihn siehst. Gepostet wird erst nach deinem Ja.",
  chips=[("✓","−57 %","KI-Klang vermieden"),("↗","+147 %","mehr Reichweite durch richtige Länge"),("7","87,5","Mensch-Score im Test")],
  boost_h="Diese Fehler kosten dich gerade Reichweite. Die Skills machen sie nicht.",
  boost_src="LinkedIn 2026 · MagicPost-Analyse von 1,2 Mio. Posts",
  kills=[("−57 %","Text klingt nach KI"),("−53 %","mehr als ein Hashtag"),("−48 %","Link direkt im Post"),("−47 %","„Kommentiere KEYWORD“"),("−34 %","Frage als erster Satz")],
  kill_fix="vermieden",
  ba_label="Vorher / Nachher", ba_h='Gleiche Idee. <em>Anderes Ergebnis.</em>',
  ba_p="Links der typische KI-Post: generisch, Floskeln, Link drin, fünf Hashtags. Rechts derselbe Gedanke vom Spezialisten: eigene Zahl, starker erster Satz, Plattform-Regeln eingehalten.",
  ba_l="Ohne System", ba_r="Mit Social Agent Skills",
  calc_label="Reichweiten-Rechner", calc_h='Wie viel Reichweite <em>verschenkst</em> du?',
  calc_p="Trag deine Zahlen ein und hak an, was auf deine Posts zutrifft. Der Rechner zeigt, was dieselben Posts ohne diese Fehler grob bringen könnten.",
  calc_posts="Posts pro Woche", calc_imp="Ø Impressionen pro Post", calc_mistakes="Was trifft auf deine Posts zu?",
  calc_now="Jetzt pro Monat", calc_then="Ohne diese Fehler", calc_win="Zusätzliche Impressionen pro Monat",
  calc_note="Grobe Schätzung auf Basis der LinkedIn-Messwerte oben. Effekte überlappen sich, darum zählt der größte Fehler voll, jeder weitere nur zu einem Viertel, und das Ganze ist auf das 2,5-Fache gedeckelt. Keine Garantie.",
  funnel_h="Und so wird aus Reichweite Wachstum:",
  funnel=["Mehr Menschen sehen deinen Post","Mehr davon klicken auf dein Profil","Ein Teil davon folgt dir","Jeder neue Follower sieht die nächsten Posts"],
  ch_h='Sieben Spezialisten. <em>Jeder kennt seinen Kanal.</em>',
  ch_p="LinkedIn bestraft, was Instagram belohnt. Darum gibt es nicht einen Prompt, sondern einen Profi pro Plattform, mit eigenem Regelwerk, eigenen Hook-Formeln und eigenem Playbook.",
  how_h='Drei Schritte. <em>Dann läuft es.</em>',
  term_h='Du tippst eine Zeile. <em>Der Spezialist arbeitet.</em>',
  hum_h='Erst putzen. Dann messen. <em>Dann du.</em>',
  inbox_h='Alles, was ein Social-Media-Team macht.',
  price_h='Einmal zahlen. <em>Behalten.</em>', price_badge="Launch-Preis · endet in",
  rest_h='Montags 30 Minuten. <em>Der Rest läuft.</em>',
  course_h='Sechs Lektionen. <em>Kostenlos.</em> Ohne Anmeldung.',
  faq_h='Fragen, die <em>immer</em> kommen.',
 ),
 "en": dict(
  hero_pill_b="New", hero_pill="90 Claude skills · 7 channels · as of Dec 2026",
  hero_h='More reach. On seven channels. <em>In your voice.</em>',
  hero_p="AI posts measurably give away reach in 2026. Social Agent Skills give Claude one specialist per platform: it knows the reach killers of its channel, writes like you and checks every draft before you see it. Nothing posts until you say yes.",
  chips=[("✓","−57 %","AI tone avoided"),("↗","+147 %","more reach from the right length"),("7","87.5","human score in our test")],
  boost_h="These mistakes are costing you reach right now. The skills don't make them.",
  boost_src="LinkedIn 2026 · MagicPost analysis of 1.2M posts",
  kills=[("−57 %","post sounds like AI"),("−53 %","more than one hashtag"),("−48 %","link right in the post"),("−47 %","\"Comment KEYWORD\""),("−34 %","question as first line")],
  kill_fix="avoided",
  ba_label="Before / after", ba_h='Same idea. <em>Different result.</em>',
  ba_p="Left, the typical AI post: generic, stock phrases, a link, five hashtags. Right, the same thought from the specialist: an own number, a strong first line, platform rules met.",
  ba_l="Without a system", ba_r="With Social Agent Skills",
  calc_label="Reach calculator", calc_h='How much reach are you <em>giving away?</em>',
  calc_p="Enter your numbers and tick what applies to your posts. The calculator shows roughly what the same posts could get without those mistakes.",
  calc_posts="Posts per week", calc_imp="Avg. impressions per post", calc_mistakes="What applies to your posts?",
  calc_now="Now per month", calc_then="Without these mistakes", calc_win="Extra impressions per month",
  calc_note="Rough estimate based on the LinkedIn measurements above. Effects overlap, so the biggest mistake counts fully, every further one only a quarter, and the total is capped at 2.5×. No guarantee.",
  funnel_h="And that's how reach turns into growth:",
  funnel=["More people see your post","More of them click your profile","Some of them follow you","Every new follower sees your next posts"],
  ch_h='Seven specialists. <em>Each knows its channel.</em>',
  ch_p="LinkedIn punishes what Instagram rewards. So there isn't one prompt, there's one pro per platform with its own rulebook, hook formulas and playbook.",
  how_h='Three steps. <em>Then it runs.</em>',
  term_h='You type one line. <em>The specialist works.</em>',
  hum_h='Clean first. Then measure. <em>Then you.</em>',
  inbox_h='Everything a social media team does.',
  price_h='Pay once. <em>Keep it.</em>', price_badge="Launch price · ends in",
  rest_h='30 minutes on Monday. <em>The rest runs.</em>',
  course_h='Six lessons. <em>Free.</em> No sign-up.',
  faq_h='Questions that <em>always</em> come up.',
 ),
}
for _l in ("de", "en"):
    T[_l].update(NEW[_l])

KILL_P = [57, 53, 48, 47, 34]
CH_IMG = {"li": "ch_li", "ig": "ch_ig", "tt": "ch_tt", "ys": "ch_ys", "fb": "ch_fb", "pin": "ch_pin", "x": "ch_x"}


def landing(t):
    lang = t["lang"]
    buy = e(CONFIG["checkout_url"])
    lp, p = CONFIG["launch_price"], CONFIG["price"]
    depth = 0 if lang == "de" else 1
    R = lambda x: rel(depth, x)
    cta = f"""<a class="btn buy" href="{buy}">{t['buy_full']} · <span data-price>{price_str(lang, lp)}</span> <s data-strike>{price_str(lang, p)}</s> <span class="arr">→</span></a>"""
    ids = {"ch": "kanaele" if lang == "de" else "channels", "how": "so-gehts" if lang == "de" else "how"}
    chips = "".join(f"""<div class="chip c{i+1}" aria-hidden="true"><span class="ic">{ic}</span><span><b>{v}</b>{e(l)}</span></div>""" for i, (ic, v, l) in enumerate(t["chips"]))
    kills = "".join(f"""<li><b>{v}</b><span>{e(l)}</span><em>✓ {t['kill_fix']}</em></li>""" for v, l in t["kills"])
    names = [n for _, n, *_ in CHANNELS]
    logos = "".join(f"<span>{n}</span>" for n in names * 2)
    checks_calc = "".join(f"""<label><input type="checkbox" data-pen="{pp}"{' checked' if i in (0, 2) else ''}><span>{e(l)}</span><span>{v}</span></label>""" for i, ((v, l), pp) in enumerate(zip(t["kills"], KILL_P)))
    funnel = "".join(f"<li>{e(x)}</li>" for x in t["funnel"])
    know = dict(t["know"])
    chs = ""
    for i, (k, n, cnt, w, de, en) in enumerate(CHANNELS):
        big = ' class="big"' if i in (0, 1, 5, 6) else ""
        chs += f"""<li{big}><img src="{R('assets/img/' + CH_IMG[k] + '.webp')}" alt="" loading="lazy" width="800" height="800"><div class="b"><div class="t"><h3>{n}</h3><span class="n"><b>{cnt}</b> {t['ch_skills']}</span></div><p class="fact">{e(know[n]).replace(' %', '\u00a0%')}</p><code>{w}</code></div></li>"""
    steps = "".join(f"""<li><span class="tick">✓</span><b>{e(a)}</b><em>{e(b)}</em><i>{e(c)}</i></li>""" for a, b, c in t["term_steps"])
    how = "".join(f"<li><span class='n'>0{i+1}</span><h3>{e(a)}</h3><p>{e(b)}</p></li>" for i, (a, b) in enumerate(t["how"]))
    stages = "".join(f"""<li class="{'ok' if v=='PASS' else 'bad'}"><span>{e(a)}</span><b>{b}</b><em>{v}</em></li>""" for a, b, v in t["hum_stages"])
    checks = "".join(f"""<li><span>{a}</span><div class="bar"><i style="width:{min(100,float(b.replace(',','.')))}%"></i></div><b>{b}</b></li>""" for a, b in t["hum_checks"])
    inbox = "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in t["inbox"])
    rec = "".join(f"<li>{e(a)}</li>" for a, _ in t["receipt"])
    lessons = course_list(lang)
    cards = "".join(f"""<a class="lc" href="{R(t['course_dir'] + '/' + l['slug'] + '/')}"><img src="{R('assets/img/' + l['img'] + '.webp')}" alt="" loading="lazy" width="1200" height="675"><div><span>{t['lesson']} {i+1} · {l['minutes']} {t['minutes']}</span><h3>{e(l['title'])}</h3></div></a>""" for i, l in enumerate(lessons))
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"])
    de_ = lang == "de"
    return f"""
<main>
<section class="hero"><div class="wrap">
 <div>
  <a class="pill" href="#{ids['ch']}"><b>{t['hero_pill_b']}</b>{e(t['hero_pill'])}</a>
  <h1>{t['hero_h']}</h1>
  <p class="lead">{e(t['hero_p'])}</p>
  <div class="row">{cta}<a class="btn ghost" href="{R(t['course_dir'] + '/')}">{t['nav_course']}</a></div>
  <div class="cdline" data-launch><span class="dot"></span>{t['badge']} {price_str(lang, lp)} · {t['badge_ends']} <b data-cd>7d</b> · {t['reassure'].split(' · ')[1]}</div>
 </div>
 <figure><img src="{R('assets/img/boost.webp')}" alt="" width="1600" height="1200" fetchpriority="high">{chips}</figure>
</div></section>

<section class="boost"><div class="wrap">
 <div class="head"><p>{e(t['boost_h'])}</p><small>{e(t['boost_src'])}</small></div>
 <ul class="kills">{kills}</ul>
</div></section>

<div class="logos" aria-hidden="true"><div>{logos}{logos}</div></div>

<section class="ba"><div class="wrap">
 <div class="top"><div><span class="label">{t['ba_label']}</span><h2>{t['ba_h']}</h2></div><p class="sub">{e(t['ba_p'])}</p></div>
 <figure><img src="{R('assets/img/beforeafter.webp')}" alt="" loading="lazy" width="1400" height="787"><span class="tag l">{e(t['ba_l'])}</span><span class="tag r">{e(t['ba_r'])}</span></figure>
</div></section>

<section class="calc dark" id="{'rechner' if de_ else 'calculator'}"><div class="wrap">
 <div>
  <span class="label">{t['calc_label']}</span><h2>{t['calc_h']}</h2><p class="sub">{e(t['calc_p'])}</p>
  <p style="margin:30px 0 0;font-weight:550">{e(t['funnel_h'])}</p>
  <ol class="funnel">{funnel}</ol>
 </div>
 <div class="cbox" data-calc>
  <div class="field"><label for="c-posts">{t['calc_posts']} <output data-o="posts">3</output></label><input id="c-posts" type="range" min="1" max="14" value="3" data-i="posts"></div>
  <div class="field"><label for="c-imp">{t['calc_imp']}</label><input id="c-imp" type="number" min="0" step="100" value="1200" inputmode="numeric" data-i="imp"></div>
  <h3>{t['calc_mistakes']}</h3>
  <div class="checks">{checks_calc}</div>
  <div class="result">
   <div><small>{t['calc_now']}</small><b data-r="now">0</b></div>
   <div><small>{t['calc_then']}</small><b data-r="then">0</b></div>
   <div class="win"><small>{t['calc_win']}</small><b data-r="win">+0</b></div>
  </div>
  <p class="reassure">{e(t['calc_note'])}</p>
 </div>
</div></section>

<section class="channels" id="{ids['ch']}"><div class="wrap">
 <span class="label">{t['ch_label']}</span><h2>{t['ch_h']}</h2><p class="sub">{e(t['ch_p'])}</p>
 <ul class="chs">{chs}</ul>
 <div style="margin-top:36px;display:flex;gap:12px;flex-wrap:wrap">{cta}</div>
</div></section>

<section class="term dark"><div class="wrap">
 <div><span class="label">{t['term_label']}</span><h2>{t['term_h']}</h2><p class="reassure">{e(t['term_note'])}</p></div>
 <div class="box"><div class="bar"><i></i><i></i><i></i></div><pre>&gt; {e(t['term_cmd'])}</pre><ol>{steps}</ol><div class="end">● {e(t['term_end'])}</div></div>
</div></section>

<section class="how" id="{ids['how']}"><div class="wrap">
 <span class="label">{t['how_label']}</span><h2>{t['how_h']}</h2>
 <ol class="steps">{how}</ol>
</div></section>

<section class="hum" id="humanizer" style="padding-top:20px"><div class="wrap">
 <div><span class="label">{t['hum_label']}</span><h2>{t['hum_h']}</h2><p class="sub">{e(t['hum_p'])}</p><ol class="st">{stages}</ol><p class="reassure">{e(t['hum_note'])}</p></div>
 <div class="panel"><h3>{'MENSCH-SCORE · STUFE 3' if de_ else 'HUMAN SCORE · STAGE 3'}</h3><ul>{checks}</ul><div class="tot"><span>{'Gesamt' if de_ else 'Overall'}</span><span>{'87,5' if de_ else '87.5'} · PASS</span></div></div>
</div></section>

<section class="inbox" style="padding-top:20px"><div class="wrap">
 <span class="label">{t['inbox_label']}</span><h2>{t['inbox_h']}</h2>
 <ul class="inside">{inbox}</ul>
</div></section>

<section class="price" id="preis" style="padding-top:20px"><div class="wrap">
 <div><span class="label">{t['price_label']}</span><h2>{t['price_h']}</h2><p class="sub">{e(t['reassure'])}</p><p class="reassure"><a href="{CONFIG['free_repo']}">{e(t['vs_free'])}</a></p></div>
 <div class="pcard">
  <div class="top"><strong>Social Agent Skills Pro</strong><span class="badge" data-launch>{t['price_badge']} <span data-cd>7d</span></span></div>
  <div class="amt"><b data-price>{price_str(lang, lp)}</b><s data-strike>{price_str(lang, p)}</s></div>
  <div class="reassure" style="margin:0">{t['receipt_once']}</div>
  <ul>{rec}</ul>
  {cta}
 </div>
</div></section>

<section class="rest" style="padding-top:20px"><div class="wrap">
 <img src="{R('assets/img/rest.webp')}" alt="" loading="lazy" width="1200" height="675">
 <div><span class="label">{t['rest_label']}</span><h2>{t['rest_h']}</h2><p class="sub">{e(t['rest_p'])}</p><p class="reassure">{e(t['rest_req'])}</p></div>
</div></section>

<section class="course" id="kurs" style="padding-top:20px"><div class="wrap">
 <span class="label">{t['course_label']}</span><h2>{t['course_h']}</h2><p class="sub">{e(t['course_p'])}</p>
 <div class="cgrid">{cards}</div>
 <div style="margin-top:30px"><a class="btn ghost" href="{R(t['course_dir'] + '/')}">{t['course_cta']} <span class="arr">→</span></a></div>
</div></section>

<section class="faq" id="faq" style="padding-top:20px"><div class="wrap">
 <div><span class="label">{t['faq_label']}</span><h2>{t['faq_h']}</h2></div>
 <div>{faq}</div>
</div></section>

<section class="final dark"><div class="wrap">
 <h2 data-final-h>{e(t['final_h'])}</h2>
 <div class="cd" data-cd-big>7d 00h 00m</div>
 <p data-final-after style="color:#A8A3B3">{e(t['final_after'].format(p=p))}</p>
 <div class="row">{cta}<div class="reassure">{t['reassure']}</div></div>
</div></section>
</main>"""


def parse_md(path):
    raw = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n(.*)", raw, re.S)
    meta = dict(line.split(": ", 1) for line in m.group(1).splitlines())
    meta["body"] = m.group(2)
    meta["minutes"] = re.search(r"(\d+)\s*(?:Min|min)", meta["kicker"]).group(1)
    return meta


def course_list(lang):
    d = f"{ROOT}/content/{lang}"
    return [parse_md(f"{d}/{f}") for f in sorted(os.listdir(d)) if f.endswith(".md")]


def md_html(src):
    h = markdown.markdown(src, extensions=["fenced_code", "tables"])
    h = h.replace("<pre><code>", '<pre class="code"><code>')
    return h


COURSE_CSS = ""


def course_pages(t):
    lang = t["lang"]
    lessons = course_list(lang)
    other = T[t["other"]]
    olessons = course_list(t["other"])
    base = t["course_dir"]
    buy = e(CONFIG["checkout_url"])
    lp = CONFIG["launch_price"]
    out = {}
    # Übersicht
    depth = base.count("/") + 1
    R = lambda x: rel(depth, x)
    cards = "".join(f"""<a class="lc" href="{l['slug']}/"><img src="{R('assets/img/' + l['img'] + '.webp')}" alt="" loading="lazy" width="1200" height="675"><div><span>{t['lesson']} {i+1} · {l['minutes']} {t['minutes']}</span><h3>{e(l['title'])}</h3><p>{e(l['short'])}</p></div></a>""" for i, l in enumerate(lessons))
    body = f"""<main>{COURSE_CSS}<section class="ch-head"><div class="wrap"><div><span class="k">{t['course_label']} · 6 × 5–10 {t['minutes']}</span><h1>{t['course_h']}</h1><p style="font-size:19px">{e(t['course_p'])}</p><a class="btn buy" href="{lessons[0]['slug']}/">{t['course_cta']} <span class="arr">→</span></a></div><img src="{R('assets/img/l1.webp')}" alt="" width="1200" height="675"></div></section>
<section class="course" style="padding-top:20px"><div class="wrap"><div class="cgrid">{cards}</div></div></section></main>"""
    out[f"{base}/index.html"] = page(t, depth, f"{base}/", f"{other['course_dir']}/", t["course_title"], t["course_desc"], body)
    # Lektionen
    depth = base.count("/") + 2
    R = lambda x: rel(depth, x)
    for i, l in enumerate(lessons):
        toc = "".join(f"""<li><a href="../{x['slug']}/"{' aria-current="page"' if x is l else ''}>{e(x['title'])}</a></li>""" for x in lessons)
        prev = f"""<a href="../{lessons[i-1]['slug']}/">{t['prev']}</a>""" if i else f"""<a href="../">{t['back_course']}</a>"""
        nxt = f"""<a href="../{lessons[i+1]['slug']}/">{t['next']}</a>""" if i < len(lessons) - 1 else f"""<a href="{R(t['home'] or './')}#preis">{t['done_course']}</a>"""
        body = f"""<main>{COURSE_CSS}
<section class="ch-head"><div class="wrap"><div><span class="k">{e(l['kicker'])}</span><h1 style="font-size:clamp(40px,5.6vw,72px)">{e(l['title'])}</h1><p style="font-size:19px">{e(l['short'])}</p></div><img src="{R('assets/img/' + l['img'] + '.webp')}" alt="" width="1200" height="675" fetchpriority="high"></div></section>
<section class="lesson" style="padding-top:10px"><div class="wrap">
 <article class="prose">{md_html(l['body'])}<div class="pager">{prev}{nxt}</div></article>
 <aside class="side"><nav><strong>{t['course_label']}</strong><ol>{toc}</ol></nav>
  <div class="pro"><h3>{e(t['course_side_h'])}</h3><p style="font-size:15px">{e(t['course_side_p'])}</p><a class="btn buy" href="{buy}">{t['buy']} · <span data-price>{price_str(lang, lp)}</span></a></div></aside>
</div></section></main>"""
        op = f"{other['course_dir']}/{olessons[i]['slug']}/"
        out[f"{base}/{l['slug']}/index.html"] = page(t, depth, f"{base}/{l['slug']}/", op, f"{l['title']} · {t['course_label']}", l["short"], body)
    return out


LEGAL = {
 "de": {
  "imprint": ("Impressum", """<h1>Impressum</h1>
<p class="todo">Bitte vor Veröffentlichung ausfüllen. Die markierten Felder sind Platzhalter.</p>
<h2>Angaben gemäß § 5 DDG</h2>
<p>Oliver Hees<br><span class="todo">Straße und Hausnummer</span><br><span class="todo">PLZ Ort</span><br>Deutschland</p>
<h2>Kontakt</h2><p>E-Mail: {mail}<br><span class="todo">Telefon (optional)</span></p>
<h2>Umsatzsteuer-ID</h2><p><span class="todo">USt-IdNr. gemäß § 27a UStG, falls vorhanden</span></p>
<h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2><p>Oliver Hees, Anschrift wie oben</p>
<h2>Verkauf</h2><p>Der Verkauf von Social Agent Skills Pro erfolgt über Digistore24 GmbH als Wiederverkäufer. Vertragspartner beim Kauf ist Digistore24.</p>
<h2>Verbraucherstreitbeilegung</h2><p>Wir sind nicht bereit oder verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>"""),
  "privacy": ("Datenschutz", """<h1>Datenschutzerklärung</h1>
<p class="todo">Vorlage. Bitte vor Veröffentlichung rechtlich prüfen lassen und an Hosting und Zahlungsanbieter anpassen.</p>
<h2>Verantwortlicher</h2><p>Oliver Hees, Kontakt: {mail}. Anschrift siehe <a href="../impressum/">Impressum</a>.</p>
<h2>Keine Tracking-Cookies</h2><p>Die öffentliche Website setzt keine Cookies, nutzt keine Analyse-Tools und lädt keine Schriften oder Skripte von Drittanbietern. Alle Schriften werden von diesem Server ausgeliefert.</p>
<h2>Hosting und Server-Logs</h2><p>Beim Aufruf verarbeitet der Hosting-Anbieter technisch notwendige Daten (IP-Adresse, Zeitpunkt, aufgerufene Seite, Browser) in Server-Logfiles, um die Seite auszuliefern und abzusichern (Art. 6 Abs. 1 lit. f DSGVO). Die Website und der Mitgliederbereich laufen auf einem eigenen Server der Hetzner Online GmbH, Industriestr. 25, 91710 Gunzenhausen, im Rechenzentrum Falkenstein (Deutschland). Mit Hetzner besteht ein Vertrag zur Auftragsverarbeitung (Art. 28 DSGVO).</p>
<h2>Kauf über Digistore24</h2><p>Wenn du auf „Pro holen“ klickst, wirst du zu Digistore24 weitergeleitet. Dort gelten die Datenschutzbestimmungen der Digistore24 GmbH. Nach dem Kauf übermittelt Digistore24 uns Name, E-Mail-Adresse, Bestellnummer, Produkt und Sprache, damit wir deinen Zugang anlegen können (Art. 6 Abs. 1 lit. b DSGVO).</p>
<h2>Mitgliederbereich</h2><p>Für den Mitgliederbereich speichern wir deine E-Mail-Adresse, deinen Namen, deine Bestellnummer, eine Lizenznummer sowie Zeitpunkte von Logins, erzeugten Install-Prompts und Downloads. Der Login erfolgt per Link an deine E-Mail-Adresse. Dafür setzen wir ein technisch notwendiges Sitzungs-Cookie (30 Tage). Die Daten speichern wir, solange dein Zugang besteht, und darüber hinaus nur, soweit gesetzliche Aufbewahrungspflichten das verlangen. Für den Mailversand nutzen wir Brevo GmbH, Köpenicker Str. 126, 10179 Berlin, als Auftragsverarbeiter (Art. 28 DSGVO). Brevo erhält dafür deine E-Mail-Adresse, deinen Vornamen und den Inhalt der Mail (Login-Link, Lizenznummer).</p>
<h2>Links zu GitHub</h2><p>Links zur Gratis-Version führen auf Seiten der GitHub Inc. Beim Klick gelten deren Datenschutzbestimmungen.</p>
<h2>Deine Rechte</h2><p>Du hast das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch sowie das Recht auf Beschwerde bei einer Datenschutzaufsichtsbehörde.</p>"""),
  "thanks": ("Danke", """<h1>Danke! 🎉</h1>
<p style="font-size:19px">Deine Bestellung ist angekommen. So bekommst du Zugang zum privaten Repo:</p>
<ol style="font-size:18px"><li>Schreib eine Mail an <strong>{mail}</strong> mit deiner Bestellnummer und deinem <strong>GitHub-Benutzernamen</strong>.</li><li>Du bekommst eine Einladung zu <code>github.com/oliverhees/social-agent-skills-pro</code>. Annehmen.</li><li>Installieren wie in Lektion 2 des Gratis-Kurses, nur mit dem Pro-Repo.</li></ol>
<p>Noch kein GitHub-Konto? <a href="https://github.com/signup">Hier anlegen</a>, kostenlos, zwei Minuten.</p>"""),
 },
 "en": {
  "imprint": ("Imprint", """<h1>Imprint</h1><p>The legally binding imprint is available in German: <a href="../../impressum/">Impressum</a>.</p>"""),
  "privacy": ("Privacy", """<h1>Privacy</h1><p>No tracking, no third-party fonts or scripts. The member area uses one technically necessary session cookie. Purchases are handled by Digistore24 under its own privacy policy. The legally binding privacy policy is available in German: <a href="../../datenschutz/">Datenschutz</a>.</p>"""),
  "thanks": ("Thank you", """<h1>Thank you! 🎉</h1>
<p style="font-size:19px">Your order is in. Here's how to get access to the private repo:</p>
<ol style="font-size:18px"><li>Email <strong>{mail}</strong> with your order number and your <strong>GitHub username</strong>.</li><li>You'll get an invite to <code>github.com/oliverhees/social-agent-skills-pro</code>. Accept it.</li><li>Install as in lesson 2 of the free course, using the Pro repo.</li></ol>
<p>No GitHub account yet? <a href="https://github.com/signup">Create one</a>, free, two minutes.</p>"""),
 },
}


def legal_pages(t):
    out = {}
    lang = t["lang"]
    other = T[t["other"]]
    for key, dkey in (("imprint", "imprint_dir"), ("privacy", "privacy_dir")):
        title, body = LEGAL[lang][key]
        path = t[dkey]
        depth = path.count("/") + 1
        content = f"""<main><section class="legal"><div class="wrap">{body.format(mail=CONFIG['contact_mail'])}</div></section></main>"""
        out[f"{path}/index.html"] = page(t, depth, f"{path}/", f"{other[dkey]}/", f"{title} · Social Agent Skills", title, content)
    return out


SITE_JS = r"""{
const b=document.body,end=new Date(b.dataset.end),lp=+b.dataset.lp,p=+b.dataset.p,de=b.dataset.lang==='de';
const fmt=n=>de?n+' €':'€'+n;
function tick(){
  const ms=end-new Date();
  if(!(ms>0)){
    document.querySelectorAll('[data-price]').forEach(x=>x.textContent=fmt(p));
    document.querySelectorAll('[data-strike],[data-launch],.ticker').forEach(x=>x.remove());
    const h=document.querySelector('[data-final-h]');if(h){h.textContent=de?'Bereit?':'Ready?'}
    const c=document.querySelector('[data-cd-big]');if(c){c.textContent=fmt(p)}
    const a=document.querySelector('[data-final-after]');if(a){a.textContent=de?'Einmal zahlen, behalten.':'Pay once, keep it.'}
    return false;
  }
  const d=Math.floor(ms/864e5),h=Math.floor(ms/36e5)%24,m=Math.floor(ms/6e4)%60,s=Math.floor(ms/1e3)%60;
  const short=d>0?(de?d+(d===1?' Tag':' Tagen'):d+(d===1?' day':' days')):h+'h '+m+'m';
  document.querySelectorAll('[data-cd]').forEach(x=>x.textContent=short);
  const big=document.querySelector('[data-cd-big]');
  if(big)big.textContent=d+'d '+String(h).padStart(2,'0')+'h '+String(m).padStart(2,'0')+'m '+String(s).padStart(2,'0')+'s';
  return true;
}
if(tick())setInterval(tick,1000);
const c=document.querySelector('[data-calc]');
if(c){
  const nf=new Intl.NumberFormat(de?'de-DE':'en-US');
  const g=s=>c.querySelector(s);
  function run(){
    const posts=+g('[data-i=posts]').value, imp=Math.max(0,+g('[data-i=imp]').value||0);
    g('[data-o=posts]').textContent=posts;
    const pens=[...c.querySelectorAll('[data-pen]')].filter(x=>x.checked).map(x=>+x.dataset.pen/100).sort((a,b)=>b-a);
    let P=pens.length?pens[0]+pens.slice(1).reduce((s,x)=>s+x*.25,0):0;
    P=Math.min(P,.6);
    const now=Math.round(posts*4.33*imp), then=Math.round(now/(1-P));
    g('[data-r=now]').textContent=nf.format(now);
    g('[data-r=then]').textContent=nf.format(then);
    g('[data-r=win]').textContent='+'+nf.format(then-now);
  }
  c.addEventListener('input',run);run();
}
}"""

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect x="2" y="2" width="60" height="60" rx="16" fill="#0E0D12"/><text x="32" y="44" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-weight="700" font-size="34" fill="#C6F432">7</text></svg>"""


def build():
    shutil.rmtree(DIST, ignore_errors=True)
    os.makedirs(f"{DIST}/assets", exist_ok=True)
    shutil.copytree(f"{ROOT}/static/fonts", f"{DIST}/assets/fonts")
    shutil.copytree(f"{ROOT}/static/img", f"{DIST}/assets/img")
    shutil.copy(f"{ROOT}/static/style.css", f"{DIST}/assets/style.css")
    open(f"{DIST}/assets/site.js", "w").write(SITE_JS)
    open(f"{DIST}/assets/favicon.svg", "w").write(FAVICON)
    files = {}
    files["index.html"] = page(T["de"], 0, "", "en/", T["de"]["title"], T["de"]["desc"], landing(T["de"]))
    files["en/index.html"] = page(T["en"], 1, "en/", "", T["en"]["title"], T["en"]["desc"], landing(T["en"]))
    for lang in ("de", "en"):
        files.update(course_pages(T[lang]))
        files.update(legal_pages(T[lang]))
    for path, content in files.items():
        full = f"{DIST}/{path}"
        os.makedirs(os.path.dirname(full), exist_ok=True)
        open(full, "w", encoding="utf-8").write(content)
    open(f"{DIST}/.nojekyll", "w").write("")
    open(f"{DIST}/robots.txt", "w").write("User-agent: *\nAllow: /\n")
    print(f"{len(files)} Seiten -> {DIST}")
    return files


if __name__ == "__main__":
    build()
