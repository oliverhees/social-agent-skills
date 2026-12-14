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
    "site_url": "https://oliverhees.github.io/social-agent-skills/",  # für Open-Graph; nach eigener Domain ändern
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
  reassure="Einmal zahlen · kein Abo · Zugang zum privaten GitHub-Repo",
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
  term_label="Du tippst eine Zeile", term_h="Und der Spezialist arbeitet.",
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
  receipt=[("90 Skills für 7 Kanäle",""),("Humanizer Deutsch + Englisch",""),("Algorithmus-Playbooks 2026 mit Quellen",""),("Hook-Banken, Profil-Scores, Pläne, Audits",""),("Playbook-Updates alle 90 Tage",""),("Privates GitHub-Repo, Install in 5 Minuten","")],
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
       ("Wie bekomme ich Zugang?","Nach dem Kauf über Digistore24 bekommst du eine Mail mit den nächsten Schritten. Du nennst deinen GitHub-Namen und erhältst eine Einladung ins private Repo."),
       ("Was heißt „Updates alle 90 Tage“?","Algorithmen ändern sich. Die Playbooks werden regelmäßig mit Quellen aktualisiert. Du holst Updates mit git pull."),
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
  reassure="Pay once · no subscription · access to the private GitHub repo",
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
  term_label="You type one line", term_h="And the specialist gets to work.",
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
  receipt=[("90 skills for 7 channels",""),("Humanizer German + English",""),("2026 algorithm playbooks with sources",""),("Hook banks, profile scores, plans, audits",""),("Playbook updates every 90 days",""),("Private GitHub repo, install in 5 minutes","")],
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
       ("How do I get access?","After buying via Digistore24 you get an email with the next steps. You send your GitHub username and receive an invite to the private repo."),
       ("What does \"updates every 90 days\" mean?","Algorithms change. The playbooks are refreshed regularly with sources. You pull updates with git pull."),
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
<meta name="claude:search" content="Product landing page and free course website for Social Agent Skills, a set of Claude Code skills for seven social media channels. Visitors read about the channels, the humanizer and the price, and work through six illustrated lessons. Cream editorial layout with bold condensed headlines and cut-paper robot illustrations.">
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
 <a class="lang" href="{R(path_other)}" hreflang="{t['other']}">{t['other_label']}</a>
 <a class="btn" href="{e(buy)}">{t['buy']} <span class="p"><span data-price>{price_str(t['lang'], lp)}</span></span></a>
</div></nav>
{body}
<footer><div class="wrap">
 <div><a class="logo" href="{R(t['home'] or './')}" style="color:#F5EFE6"><i>7</i>social agent skills</a><p style="margin-top:14px">{t['foot_about']}</p></div>
 <div><strong>{t['foot_links']}</strong><ul><li><a href="{CONFIG['free_repo']}">{t['gh_free']}</a></li><li><a href="{R(t['course_dir'] + '/')}">{t['nav_course']}</a></li><li><a href="{CONFIG['community']}">{t['community']}</a></li></ul></div>
 <div><strong>{t['foot_legal']}</strong><ul><li><a href="{R(t['imprint_dir'] + '/')}">{t['imprint']}</a></li><li><a href="{R(t['privacy_dir'] + '/')}">{t['privacy']}</a></li><li>{CONFIG['contact_mail']}</li></ul></div>
 <p class="fine">© 2026 Oliver Hees aka Aiianer · {t['fine']}</p>
</div></footer>
<script src="{R('assets/site.js')}"></script>
</body></html>
"""


def landing(t):
    lang = t["lang"]
    buy = e(CONFIG["checkout_url"])
    lp, p = CONFIG["launch_price"], CONFIG["price"]
    depth = 0 if lang == "de" else 1
    R = lambda x: rel(depth, x)
    cta = f"""<a class="btn" href="{buy}">{t['buy_full']} · <span data-price>{price_str(lang, lp)}</span> <s data-strike>{price_str(lang, p)}</s></a><div class="reassure">{t['reassure']}</div>"""
    ids = {"ch": "kanaele" if lang == "de" else "channels", "how": "so-gehts" if lang == "de" else "how"}
    know = "".join(f"<li><strong>{e(n)}</strong><span>{e(x)}</span></li>" for n, x in t["know"])
    obj = "".join(f"""<article><h3>{e(q)}</h3><p>{e(a)}</p><a href="{h if lang=='de' else h}">{e(l)} ↓</a></article>""" for q, a, h, l in t["obj"])
    steps = "".join(f"""<li><span class="tick">✓</span><b>{e(a)}</b><em>{e(b)}</em><i>{e(c)}</i></li>""" for a, b, c in t["term_steps"])
    how = "".join(f"<li><span class='n'>{i+1}</span><h3>{e(a)}</h3><p>{e(b)}</p></li>" for i, (a, b) in enumerate(t["how"]))
    ch = "".join(f"""<li><div class="ct"><h3>{n}</h3><span class="cnt">{k}</span></div><p class="sk">{t['ch_skills']}</p><p>{e(de if lang=='de' else en)}</p><code>{t['ch_free']} {w}</code></li>""" for _, n, k, w, de, en in CHANNELS)
    stages = "".join(f"""<li class="{'ok' if v=='PASS' else 'bad'}"><span>{e(a)}</span><b>{b}</b><em>{v}</em></li>""" for a, b, v in t["hum_stages"])
    checks = "".join(f"""<li><span>{a}</span><div class="bar"><i style="width:{min(100,float(b.replace(',','.')))}%"></i></div><b>{b}</b></li>""" for a, b in t["hum_checks"])
    inbox = "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in t["inbox"])
    rec = "".join(f"<li><span>✓ {e(a)}</span><span>✓</span></li>" for a, _ in t["receipt"])
    lessons = course_list(lang)
    cards = "".join(f"""<a class="lc" href="{R(t['course_dir'] + '/' + l['slug'] + '/')}"><img src="{R('assets/img/' + l['img'] + '.webp')}" alt="" loading="lazy" width="1200" height="675"><div><span>{t['lesson']} {i+1} · {l['minutes']} {t['minutes']}</span><h3>{e(l['title'])}</h3></div></a>""" for i, l in enumerate(lessons))
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"])
    return f"""
<main>
<style>
.hero{{padding:56px 0 72px}}
.hero .wrap{{display:grid;grid-template-columns:1.05fr 1fr;gap:40px;align-items:center}}
.hero .k{{font-weight:700;color:var(--accent);margin-bottom:14px;display:block}}
.hero p.lead{{font-size:19px;max-width:560px;color:#2D2838}}
.hero .row{{display:flex;flex-wrap:wrap;align-items:center;gap:18px;margin:26px 0 0}}
.hero .free{{font-weight:700;text-decoration:none;border-bottom:2px solid var(--ink)}}
.pricebadge{{display:inline-flex;gap:10px;align-items:center;background:#FCD34D;border:2px solid var(--ink);border-radius:14px;padding:8px 14px;font-weight:700;font-size:15px;margin-top:22px;transform:rotate(-1.5deg)}}
.hero figure{{margin:0;position:relative}}
.hero figure img{{border-radius:28px;border:2px solid var(--ink);box-shadow:8px 8px 0 var(--ink)}}
@media(max-width:900px){{.hero .wrap{{grid-template-columns:1fr}}.hero figure{{order:-1}}}}
</style>
<section class="hero"><div class="wrap">
 <div>
  <span class="k">{t['hero_kicker']}</span>
  <h1>{e(t['hero_h'])}</h1>
  <p class="lead">{e(t['hero_p'])}</p>
  <div class="row">{cta}</div>
  <div class="row"><a class="free" href="{R(t['course_dir'] + '/')}">{t['hero_free']}</a></div>
  <div class="pricebadge" data-launch>⏳ {t['badge']} {price_str(lang, lp)} · {t['badge_ends']} <span data-cd>7d</span></div>
 </div>
 <figure><img src="{R('assets/img/hero.webp')}" alt="" width="1400" height="1050" fetchpriority="high"></figure>
</div></section>

<style>
.know{{background:var(--card);border-block:2px solid var(--ink)}}
.know ul{{list-style:none;margin:28px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:14px}}
.know li{{border:2px solid var(--ink);border-radius:18px;padding:18px 20px;background:var(--bg);display:grid;gap:6px}}
.know li strong{{font-family:Anton,sans-serif;font-weight:400;font-size:24px}}
</style>
<section class="know"><div class="wrap">
 <span class="label">{t['know_label']}</span><h2>{e(t['know_h'])}</h2><p style="max-width:640px">{e(t['know_p'])}</p>
 <ul>{know}</ul>
</div></section>

<style>
.obj .grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:20px;margin-top:28px}}
.obj article{{background:var(--card);border:2px solid var(--ink);border-radius:22px;padding:26px;box-shadow:5px 5px 0 var(--ink)}}
.obj article a{{font-weight:700;color:var(--accent);text-decoration:none}}
</style>
<section class="obj"><div class="wrap">
 <span class="label">{t['obj_label']}</span>
 <div class="grid">{obj}</div>
</div></section>

<style>
.term .wrap{{display:grid;grid-template-columns:1fr 1.2fr;gap:44px;align-items:center}}
.box{{background:#0F0C16;border:2px solid #3A3347;border-radius:20px;overflow:hidden;box-shadow:0 30px 60px -30px #000}}
.box .bar{{display:flex;gap:7px;padding:12px 16px;border-bottom:1px solid #2A2435}}
.box .bar i{{width:12px;height:12px;border-radius:50%;background:#3A3347}}
.box pre{{margin:0;padding:18px 20px 6px;color:#5EEAD4;font-size:15px;white-space:pre-wrap}}
.box ol{{list-style:none;margin:0;padding:6px 20px 20px;display:grid;gap:10px;font-size:15px}}
.box li{{display:grid;grid-template-columns:22px 1fr auto;column-gap:10px;align-items:baseline}}
.box li .tick{{color:#4ADE80;font-weight:700}}
.box li b{{color:#F5EFE6}} .box li em{{grid-column:2;color:#A69DB4;font-style:normal;font-size:14px}} .box li i{{grid-row:1;grid-column:3;color:#6B6278;font-style:normal;font-size:13px}}
.box .end{{padding:14px 20px;border-top:1px solid #2A2435;color:#FCD34D;font-weight:700}}
@media(max-width:900px){{.term .wrap{{grid-template-columns:1fr}}}}
</style>
<section class="term dark"><div class="wrap">
 <div><span class="label">{t['term_label']}</span><h2>{e(t['term_h'])}</h2><p class="reassure">{e(t['term_note'])}</p></div>
 <div class="box"><div class="bar"><i></i><i></i><i></i></div><pre>&gt; {e(t['term_cmd'])}</pre><ol>{steps}</ol><div class="end">● {e(t['term_end'])}</div></div>
</div></section>

<style>
.how ol{{list-style:none;margin:30px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:22px}}
.how li{{border-top:3px solid var(--ink);padding-top:18px}}
.how .n{{display:grid;place-items:center;width:46px;height:46px;border-radius:50%;background:var(--accent);color:#fff;font-family:Anton,sans-serif;font-size:24px;margin-bottom:14px;border:2px solid var(--ink)}}
</style>
<section class="how" id="{ids['how']}"><div class="wrap">
 <span class="label">{t['how_label']}</span><h2>{e(t['how_h'])}</h2>
 <ol>{how}</ol>
 <div style="margin-top:36px">{cta}</div>
</div></section>

<style>
.ch{{background:var(--card);border-block:2px solid var(--ink)}}
.ch ul{{list-style:none;margin:28px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:16px}}
.ch li{{border:2px solid var(--ink);border-radius:20px;padding:20px;background:var(--bg);display:flex;flex-direction:column}}
.ch .ct{{display:flex;justify-content:space-between;align-items:baseline;gap:10px}}
.ch .ct h3{{margin:0}}
.ch .cnt{{font-family:Anton,sans-serif;font-size:40px;color:var(--accent);line-height:1}}
.ch .sk{{font-size:13px;color:var(--muted);margin:0 0 8px;text-align:right}}
.ch code{{margin-top:auto;font-size:14px;background:var(--ink);color:#5EEAD4;padding:6px 10px;border-radius:8px;align-self:flex-start}}
</style>
<section class="ch" id="{ids['ch']}"><div class="wrap">
 <span class="label">{t['ch_label']}</span><h2>{e(t['ch_h'])}</h2>
 <ul>{ch}</ul>
</div></section>

<style>
.hum .wrap{{display:grid;grid-template-columns:1fr 1fr;gap:44px;align-items:start}}
.hum .st{{list-style:none;margin:24px 0;padding:0;display:grid;gap:10px}}
.hum .st li{{display:grid;grid-template-columns:1fr auto auto;gap:14px;align-items:center;border:2px solid var(--ink);border-radius:14px;padding:12px 16px;background:var(--card)}}
.hum .st b{{font-family:Anton,sans-serif;font-weight:400;font-size:30px}}
.hum .st em{{font-style:normal;font-weight:700;font-size:13px;padding:4px 10px;border-radius:999px;color:#fff}}
.hum .st .bad em{{background:var(--bad)}} .hum .st .ok em{{background:var(--ok)}}
.hum .st .ok{{box-shadow:5px 5px 0 var(--ok)}}
.panel{{background:#0F0C16;color:#F5EFE6;border-radius:20px;padding:24px;border:2px solid var(--ink)}}
.panel h3{{color:#5EEAD4;font-size:24px}}
.panel ul{{list-style:none;margin:0;padding:0;display:grid;gap:14px}}
.panel li{{display:grid;grid-template-columns:120px 1fr 48px;gap:12px;align-items:center;font-size:14px}}
.panel .bar{{height:12px;background:#2A2435;border-radius:6px;overflow:hidden}}
.panel .bar i{{display:block;height:100%;background:linear-gradient(90deg,#22D3EE,#4ADE80)}}
.panel li b{{text-align:right}}
.panel .tot{{margin-top:18px;border-top:1px solid #3A3347;padding-top:14px;display:flex;justify-content:space-between;font-weight:700}}
.panel .tot span:last-child{{color:#4ADE80}}
.hum figure{{margin:24px 0 0}} .hum figure img{{border-radius:20px;border:2px solid var(--ink)}}
@media(max-width:900px){{.hum .wrap{{grid-template-columns:1fr}}}}
</style>
<section class="hum" id="humanizer"><div class="wrap">
 <div><span class="label">{t['hum_label']}</span><h2>{e(t['hum_h'])}</h2><p>{e(t['hum_p'])}</p><ol class="st">{stages}</ol><p class="reassure">{e(t['hum_note'])}</p></div>
 <div><div class="panel"><h3>{'MENSCH-SCORE' if lang=='de' else 'HUMAN SCORE'} · {'Stufe 3' if lang=='de' else 'stage 3'}</h3><ul>{checks}</ul><div class="tot"><span>{'Gesamt' if lang=='de' else 'Overall'}</span><span>87,5 · PASS</span></div></div>
 <figure><img src="{R('assets/img/l5.webp')}" alt="" loading="lazy" width="1200" height="675"></figure></div>
</div></section>

<style>
.inbox ul{{list-style:none;margin:28px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:0;border:2px solid #F5EFE6;border-radius:20px;overflow:hidden}}
.inbox li{{padding:22px;border:1px solid #3A3347}}
.inbox h3{{color:#C4B5FD;font-size:24px}}
.inbox li p{{margin:0;color:#D9D2E3;font-size:15px}}
</style>
<section class="inbox dark"><div class="wrap">
 <span class="label">{t['inbox_label']}</span><h2>{e(t['inbox_h'])}</h2>
 <ul>{inbox}</ul>
</div></section>

<style>
.price .wrap{{display:grid;grid-template-columns:1fr 1fr;gap:44px;align-items:center}}
.receipt{{background:#fff;border:2px solid var(--ink);border-radius:6px;padding:28px 26px;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:15px;box-shadow:8px 8px 0 var(--ink);max-width:460px;justify-self:center;width:100%;position:relative}}
.receipt h3{{font-family:ui-monospace,Menlo,monospace;font-size:16px;text-align:center;letter-spacing:2px}}
.receipt ul{{list-style:none;margin:0;padding:0 0 14px;border-bottom:2px dashed var(--ink);display:grid;gap:8px}}
.receipt li{{display:flex;justify-content:space-between;gap:12px}}
.receipt .t{{display:flex;justify-content:space-between;align-items:baseline;padding:14px 0 4px;font-weight:700;font-size:18px}}
.receipt .t b{{font-size:34px;font-family:Anton,sans-serif;font-weight:400}}
.receipt .t s{{color:var(--muted);font-size:18px;margin-right:8px}}
.receipt .o{{text-align:right;color:var(--muted);font-size:13px}}
.receipt .th{{text-align:center;margin-top:16px;font-size:13px;color:var(--muted)}}
@media(max-width:900px){{.price .wrap{{grid-template-columns:1fr}}}}
</style>
<section class="price" id="preis"><div class="wrap">
 <div><span class="label">{t['price_label']}</span><h2>{e(t['price_h'])}</h2><div style="margin-top:22px">{cta}</div><p class="reassure" style="margin-top:22px"><a href="{CONFIG['free_repo']}">{e(t['vs_free'])}</a></p></div>
 <div class="receipt"><h3>SOCIAL AGENT SKILLS PRO</h3><ul>{rec}</ul><div class="t"><span>{t['receipt_total']}</span><span><s data-strike>{price_str(lang, p)}</s><b data-price>{price_str(lang, lp)}</b></span></div><div class="o">{t['receipt_once']}</div><div class="th">{t['receipt_thanks']}</div></div>
</div></section>

<style>
.rest{{background:var(--card);border-block:2px solid var(--ink)}}
.rest .wrap{{display:grid;grid-template-columns:1.1fr 1fr;gap:44px;align-items:center}}
.rest img{{border-radius:24px;border:2px solid var(--ink)}}
@media(max-width:900px){{.rest .wrap{{grid-template-columns:1fr}}}}
</style>
<section class="rest"><div class="wrap">
 <img src="{R('assets/img/rest.webp')}" alt="" loading="lazy" width="1200" height="675">
 <div><span class="label">{t['rest_label']}</span><h2>{e(t['rest_h'])}</h2><p>{e(t['rest_p'])}</p><p class="reassure">{e(t['rest_req'])}</p></div>
</div></section>

<style>
.course .grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:20px;margin-top:28px}}
.lc{{display:block;text-decoration:none;background:var(--card);border:2px solid var(--ink);border-radius:20px;overflow:hidden;transition:transform .15s}}
.lc:hover{{transform:translateY(-3px)}}
.lc div{{padding:16px 18px 20px}}
.lc span{{font-size:13px;font-weight:700;color:var(--accent)}}
.lc h3{{font-size:24px;margin:6px 0 0}}
</style>
<section class="course" id="kurs"><div class="wrap">
 <span class="label">{t['course_label']}</span><h2>{e(t['course_h'])}</h2><p style="max-width:620px">{e(t['course_p'])}</p>
 <div class="grid">{cards}</div>
 <div style="margin-top:30px"><a class="btn ghost" href="{R(t['course_dir'] + '/')}">{t['course_cta']} →</a></div>
</div></section>

<style>
.faq details{{border-bottom:2px solid var(--ink);padding:18px 0}}
.faq summary{{cursor:pointer;font-weight:700;font-size:19px;list-style:none;display:flex;justify-content:space-between;gap:16px;min-height:44px;align-items:center}}
.faq summary::-webkit-details-marker{{display:none}}
.faq summary::after{{content:"+";font-family:Anton,sans-serif;font-size:30px;color:var(--accent)}}
.faq details[open] summary::after{{content:"–"}}
.faq details p{{margin:10px 0 0;max-width:760px;color:#2D2838}}
.faq .list{{margin-top:22px;border-top:2px solid var(--ink)}}
</style>
<section class="faq" id="faq"><div class="wrap">
 <span class="label">{t['faq_label']}</span><h2>{e(t['faq_h'])}</h2>
 <div class="list">{faq}</div>
</div></section>

<style>
.final{{text-align:center;background:var(--accent);color:#fff;border-top:2px solid var(--ink)}}
.final h2{{font-size:clamp(40px,6vw,76px)}}
.final .cd{{font-family:Anton,sans-serif;font-size:clamp(48px,8vw,104px);line-height:1;margin:6px 0 18px}}
.final .btn{{background:#FCD34D;color:var(--ink)}}
.final .reassure{{color:#EDE9FE}}
</style>
<section class="final"><div class="wrap">
 <h2 data-final-h>{e(t['final_h'])}</h2>
 <div class="cd" data-cd-big>7d 00h 00m</div>
 <p data-final-after>{e(t['final_after'].format(p=p))}</p>
 <div style="display:flex;flex-direction:column;align-items:center">{cta}</div>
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


COURSE_CSS = """<style>
.ch-head{padding:54px 0 30px}
.ch-head .wrap{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center}
.ch-head img{border-radius:24px;border:2px solid var(--ink);box-shadow:6px 6px 0 var(--ink)}
.ch-head .k{font-weight:700;color:var(--accent)}
@media(max-width:900px){.ch-head .wrap{grid-template-columns:1fr}}
.lesson .wrap{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:48px;padding-bottom:80px}
@media(max-width:980px){.lesson .wrap{grid-template-columns:1fr}}
.prose{max-width:720px}
.prose h2{font-size:clamp(28px,3.4vw,40px);margin-top:1.4em}
.prose ul,.prose ol{padding-left:22px} .prose li{margin:.35em 0}
.prose blockquote{margin:1.4em 0;padding:18px 22px;background:var(--card);border:2px solid var(--ink);border-radius:16px;box-shadow:4px 4px 0 var(--accent);font-weight:600}
.prose blockquote p{margin:0}
.prose pre.code{background:#0F0C16;color:#E9E4F2;border-radius:14px;padding:18px;font-size:14px;line-height:1.55;border:2px solid var(--ink)}
.prose :not(pre)>code{background:#EDE4D5;padding:2px 6px;border-radius:6px;font-size:.9em}
.prose table{border-collapse:collapse;width:100%;margin:1em 0;background:var(--card);border:2px solid var(--ink)}
.prose th,.prose td{border:1px solid var(--line);padding:10px 12px;text-align:left}
.prose p:last-child strong:first-child{background:#FCD34D;padding:2px 6px;border-radius:6px}
.side{position:sticky;top:96px;align-self:start;display:grid;gap:16px}
.side nav{background:var(--card);border:2px solid var(--ink);border-radius:18px;padding:18px}
.side nav ol{margin:0;padding-left:20px;display:grid;gap:8px;font-size:15px}
.side nav a{text-decoration:none} .side nav a[aria-current]{font-weight:700;color:var(--accent)}
.side .pro{background:var(--dark);color:#F5EFE6;border-radius:18px;padding:20px}
.side .pro h3{color:#C4B5FD;font-size:24px}
.side .pro .btn{font-size:15px;padding:12px 18px;min-height:44px}
.pager{display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap;margin-top:44px;border-top:2px solid var(--ink);padding-top:22px}
.pager a{font-weight:700;text-decoration:none}
</style>"""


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
    cards = "".join(f"""<a class="lc" href="{l['slug']}/"><img src="{R('assets/img/' + l['img'] + '.webp')}" alt="" loading="lazy" width="1200" height="675"><div><span>{t['lesson']} {i+1} · {l['minutes']} {t['minutes']}</span><h3>{e(l['title'])}</h3><p style="margin:8px 0 0;font-size:15px;color:var(--muted)">{e(l['short'])}</p></div></a>""" for i, l in enumerate(lessons))
    body = f"""<main>{COURSE_CSS}<style>
.course .grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:20px;margin-top:28px}}
.lc{{display:block;text-decoration:none;background:var(--card);border:2px solid var(--ink);border-radius:20px;overflow:hidden}}
.lc div{{padding:16px 18px 20px}} .lc span{{font-size:13px;font-weight:700;color:var(--accent)}} .lc h3{{font-size:24px;margin:6px 0 0}}
</style>
<section class="ch-head"><div class="wrap"><div><span class="k">{t['course_label']} · 6 × 5–10 {t['minutes']}</span><h1>{e(t['course_h'])}</h1><p style="font-size:19px">{e(t['course_p'])}</p><a class="btn" href="{lessons[0]['slug']}/">{t['course_cta']} →</a></div><img src="{R('assets/img/l1.webp')}" alt="" width="1200" height="675"></div></section>
<section class="course" style="padding-top:20px"><div class="wrap"><div class="grid">{cards}</div></div></section></main>"""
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
  <div class="pro"><h3>{e(t['course_side_h'])}</h3><p style="font-size:15px">{e(t['course_side_p'])}</p><a class="btn" href="{buy}">{t['buy']} · <span data-price>{price_str(lang, lp)}</span></a></div></aside>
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
<h2>Keine Cookies, kein Tracking</h2><p>Diese Website setzt keine Cookies, nutzt keine Analyse-Tools und lädt keine Schriften oder Skripte von Drittanbietern. Alle Schriften werden von diesem Server ausgeliefert.</p>
<h2>Hosting und Server-Logs</h2><p>Beim Aufruf verarbeitet der Hosting-Anbieter technisch notwendige Daten (IP-Adresse, Zeitpunkt, aufgerufene Seite, Browser) in Server-Logfiles, um die Seite auszuliefern und abzusichern (Art. 6 Abs. 1 lit. f DSGVO). <span class="todo">Hosting-Anbieter eintragen, z.B. GitHub Pages (GitHub Inc., USA) oder eigener Server.</span></p>
<h2>Kauf über Digistore24</h2><p>Wenn du auf „Pro holen“ klickst, wirst du zu Digistore24 weitergeleitet. Dort gelten die Datenschutzbestimmungen der Digistore24 GmbH. Für die Freischaltung des privaten GitHub-Repos verarbeiten wir deinen Namen, deine E-Mail-Adresse und deinen GitHub-Benutzernamen (Art. 6 Abs. 1 lit. b DSGVO).</p>
<h2>Links zu GitHub</h2><p>Links zu GitHub führen auf Seiten der GitHub Inc. Beim Klick gelten deren Datenschutzbestimmungen.</p>
<h2>Deine Rechte</h2><p>Du hast das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch sowie das Recht auf Beschwerde bei einer Datenschutzaufsichtsbehörde.</p>"""),
  "thanks": ("Danke", """<h1>Danke! 🎉</h1>
<p style="font-size:19px">Deine Bestellung ist angekommen. So bekommst du Zugang zum privaten Repo:</p>
<ol style="font-size:18px"><li>Schreib eine Mail an <strong>{mail}</strong> mit deiner Bestellnummer und deinem <strong>GitHub-Benutzernamen</strong>.</li><li>Du bekommst eine Einladung zu <code>github.com/oliverhees/social-agent-skills-pro</code>. Annehmen.</li><li>Installieren wie in Lektion 2 des Gratis-Kurses, nur mit dem Pro-Repo.</li></ol>
<p>Noch kein GitHub-Konto? <a href="https://github.com/signup">Hier anlegen</a>, kostenlos, zwei Minuten.</p>"""),
 },
 "en": {
  "imprint": ("Imprint", """<h1>Imprint</h1><p>The legally binding imprint is available in German: <a href="../../impressum/">Impressum</a>.</p>"""),
  "privacy": ("Privacy", """<h1>Privacy</h1><p>No cookies, no tracking, no third-party fonts or scripts. Purchases are handled by Digistore24 under its own privacy policy. The legally binding privacy policy is available in German: <a href="../../datenschutz/">Datenschutz</a>.</p>"""),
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
    for key, dkey in (("imprint", "imprint_dir"), ("privacy", "privacy_dir"), ("thanks", "thanks_dir")):
        title, body = LEGAL[lang][key]
        path = t[dkey]
        depth = path.count("/") + 1
        content = f"""<main><style>.legal{{padding:64px 0 90px}}.legal .wrap{{max-width:780px}}.legal h2{{font-size:28px;margin-top:1.4em}}.todo{{background:#FCD34D;padding:2px 6px;border-radius:6px;font-weight:600}}</style>
<section class="legal"><div class="wrap">{body.format(mail=CONFIG['contact_mail'])}</div></section></main>"""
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
}"""

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="30" fill="#17131F"/><text x="32" y="45" text-anchor="middle" font-family="Impact,Arial Black,sans-serif" font-size="38" fill="#5EEAD4">7</text></svg>"""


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
