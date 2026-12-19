"""Writes the privacy, cookie and contact pages (English and Italian) and the root language page into src/."""
import os
ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, 'src')

STYLE = """<link rel="stylesheet" href="../assets/fonts.css">
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<style>
:root{color-scheme:dark;--bg:#1a0f1f;--ink:#fff;--mute:#c7b8d3;--rose:#ff8fa3;--line:#3d2b47}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 Inter,system-ui,sans-serif}
.w{max-width:760px;margin:auto;padding:0 18px}
header{border-bottom:1px solid var(--line)}header .w{display:flex;justify-content:space-between;align-items:center;padding-block:14px;flex-wrap:wrap;gap:10px}
.logo{font:600 19px "Inter Tight",sans-serif;color:var(--ink);text-decoration:none}.logo b{color:var(--rose)}
nav a{color:var(--mute);margin-left:16px;font-weight:600;font-size:15px}
h1{font:300 clamp(32px,5vw,46px)/1.08 "Inter Tight",sans-serif;margin:34px 0 8px}
h2{font:600 21px "Inter Tight",sans-serif;margin:30px 0 6px;color:var(--rose)}
p,li{color:var(--mute)}a{color:var(--rose)}strong{color:var(--ink)}
.mail{font:600 24px "Inter Tight",sans-serif;color:var(--ink);overflow-wrap:anywhere}
footer{border-top:1px solid var(--line);margin-top:50px;padding:24px 0 40px;color:var(--mute);font-size:14px}
</style>"""

def page(lang, title, body, nav):
    return f"""<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} – StackCalc</title><meta name="robots" content="noindex,follow">
{STYLE}
</head><body>
<header><div class="w"><a class="logo" href="index.html">Stack<b>Calc</b></a><nav>{nav}</nav></div></header>
<main class="w"><h1>{title}</h1>
{body}
</main>
<footer><div class="w">© 2026 StackCalc</div></footer>
</body></html>
"""

NAV = {
 'en': '<a href="privacy.html">Privacy</a><a href="cookie.html">Cookies</a><a href="contact.html">Contact</a>',
 'it': '<a href="privacy.html">Privacy</a><a href="cookie.html">Cookie</a><a href="contact.html">Contatti</a>',
}

PRIVACY = {
'en': ('Privacy policy', """<p>Last updated: 12 December 2026.</p>
<h2>Who is responsible</h2>
<p>The data controller for this website (__DOMAIN__) is <strong>__OWNER__</strong>, email <strong>__EMAIL__</strong>.</p>
<h2>What this site does with your data</h2>
<p>The calculators run entirely in your browser. The numbers you type are not sent to us and are not stored on any server. There are no user accounts and no forms.</p>
<p>Some settings of the position size calculator (balance, currency, risk, leverage, fee) are saved in your own browser's local storage so they are still there on your next visit. You can delete them at any time by clearing your browser data.</p>
<h2>Hosting</h2>
<p>The site is hosted by Cloudflare, Inc. To deliver the pages and protect the site from attacks, Cloudflare processes technical data such as your IP address, browser type and the page requested, for a short time. Legal basis: our legitimate interest in running a secure website (Art. 6(1)(f) GDPR).</p>
<h2>Advertising (Google AdSense)</h2>
<p>This site shows ads from Google AdSense, provided by Google Ireland Ltd. Google and its partners may use cookies and similar technologies to show ads and to measure them. In the European Economic Area, the United Kingdom and Switzerland, personalised ads are shown only with your consent, collected through the consent message displayed on your first visit; you can change your choice at any time with the "Privacy and cookie settings" link that the message provides. Legal basis: your consent (Art. 6(1)(a) GDPR). More information: <a href="https://policies.google.com/technologies/partner-sites">How Google uses information from sites that use its services</a>.</p>
<p>Google may transfer data to the United States under the EU–US Data Privacy Framework.</p>
<h2>Fonts and other resources</h2>
<p>Fonts and all other files are served from this website; no requests are made to Google Fonts.</p>
<h2>Your rights</h2>
<p>You have the right to access, correct, delete or restrict the processing of your data, to object to it and to withdraw consent at any time. Write to <strong>__EMAIL__</strong>. You also have the right to lodge a complaint with a supervisory authority; in Italy this is the Garante per la protezione dei dati personali (garanteprivacy.it).</p>
<h2>Not financial advice</h2>
<p>The calculators are educational tools. Results are estimates and do not constitute financial, investment or tax advice.</p>"""),
'it': ('Informativa sulla privacy', """<p>Ultimo aggiornamento: 12 dicembre 2026.</p>
<h2>Titolare del trattamento</h2>
<p>Il titolare del trattamento per questo sito (__DOMAIN__) è <strong>__OWNER__</strong>, email <strong>__EMAIL__</strong>.</p>
<h2>Cosa fa il sito con i tuoi dati</h2>
<p>I calcolatori funzionano interamente nel tuo browser. I numeri che inserisci non ci vengono inviati e non sono salvati su alcun server. Non ci sono account né moduli.</p>
<p>Alcune impostazioni del calcolatore della dimensione della posizione (capitale, valuta, rischio, leva, commissione) sono salvate nella memoria locale del tuo browser, così le ritrovi alla visita successiva. Puoi cancellarle in qualsiasi momento eliminando i dati del browser.</p>
<h2>Hosting</h2>
<p>Il sito è ospitato da Cloudflare, Inc. Per consegnare le pagine e proteggere il sito dagli attacchi, Cloudflare tratta per breve tempo dati tecnici come indirizzo IP, tipo di browser e pagina richiesta. Base giuridica: il nostro legittimo interesse a gestire un sito sicuro (art. 6, par. 1, lett. f GDPR).</p>
<h2>Pubblicità (Google AdSense)</h2>
<p>Questo sito mostra annunci di Google AdSense, fornito da Google Ireland Ltd. Google e i suoi partner possono usare cookie e tecnologie simili per mostrare gli annunci e misurarne i risultati. Nello Spazio economico europeo, nel Regno Unito e in Svizzera gli annunci personalizzati sono mostrati solo con il tuo consenso, raccolto con il messaggio che compare alla prima visita; puoi cambiare scelta in qualsiasi momento dal link "Impostazioni privacy e cookie" del messaggio. Base giuridica: il tuo consenso (art. 6, par. 1, lett. a GDPR). Maggiori informazioni: <a href="https://policies.google.com/technologies/partner-sites?hl=it">Come Google utilizza le informazioni dei siti che usano i suoi servizi</a>.</p>
<p>Google può trasferire dati negli Stati Uniti in base all'EU–US Data Privacy Framework.</p>
<h2>Font e altre risorse</h2>
<p>I font e tutti gli altri file sono serviti da questo sito; non vengono fatte richieste a Google Fonts.</p>
<h2>I tuoi diritti</h2>
<p>Hai diritto di accedere ai tuoi dati, rettificarli, cancellarli o limitarne il trattamento, di opporti e di revocare il consenso in qualsiasi momento. Scrivi a <strong>__EMAIL__</strong>. Hai anche diritto di proporre reclamo al Garante per la protezione dei dati personali (garanteprivacy.it).</p>
<h2>Non è consulenza finanziaria</h2>
<p>I calcolatori sono strumenti educativi. I risultati sono stime e non costituiscono consulenza finanziaria, di investimento o fiscale.</p>"""),
}

COOKIE = {
'en': ('Cookie policy', """<p>Last updated: 12 December 2026.</p>
<h2>Technical storage</h2>
<p>The position size calculator keeps your last settings in your browser's local storage. This is needed for the function you use and does not require consent. Nothing is sent to us.</p>
<h2>Advertising cookies</h2>
<p>Google AdSense and its partners may set cookies to show and measure ads, and, with your consent, to personalise them. In the EEA, UK and Switzerland a consent message certified by Google appears on your first visit: you can accept, refuse or choose by purpose, and change your choice later from the "Privacy and cookie settings" link.</p>
<p>The list of Google's partners and their cookies: <a href="https://business.safety.google/adscookies/">business.safety.google/adscookies</a>.</p>
<h2>Managing cookies in the browser</h2>
<p>You can also block or delete cookies from your browser settings. Blocking them does not stop the calculators from working.</p>
<h2>Contact</h2>
<p>Questions: <strong>__EMAIL__</strong>.</p>"""),
'it': ('Cookie policy', """<p>Ultimo aggiornamento: 12 dicembre 2026.</p>
<h2>Memoria tecnica</h2>
<p>Il calcolatore della dimensione della posizione conserva le tue ultime impostazioni nella memoria locale del browser. Serve alla funzione che usi e non richiede consenso. Nulla viene inviato a noi.</p>
<h2>Cookie pubblicitari</h2>
<p>Google AdSense e i suoi partner possono impostare cookie per mostrare e misurare gli annunci e, con il tuo consenso, per personalizzarli. Nello SEE, nel Regno Unito e in Svizzera alla prima visita compare un messaggio di consenso certificato da Google: puoi accettare, rifiutare o scegliere per finalità, e cambiare idea in seguito dal link "Impostazioni privacy e cookie".</p>
<p>Elenco dei partner di Google e dei loro cookie: <a href="https://business.safety.google/adscookies/">business.safety.google/adscookies</a>.</p>
<h2>Gestire i cookie dal browser</h2>
<p>Puoi anche bloccare o cancellare i cookie dalle impostazioni del browser. Bloccarli non impedisce ai calcolatori di funzionare.</p>
<h2>Contatti</h2>
<p>Domande: <strong>__EMAIL__</strong>.</p>"""),
}

CONTACT = {
'en': ('Contact', """<p>For questions, suggestions or to report an error in a calculator, write to:</p>
<p class="mail">__EMAIL__</p>
<p>We usually reply within a few days. We do not give personal investment advice.</p>"""),
'it': ('Contatti', """<p>Per domande, suggerimenti o per segnalare un errore in un calcolatore, scrivi a:</p>
<p class="mail">__EMAIL__</p>
<p>Di solito rispondiamo entro pochi giorni. Non diamo consulenza personale sugli investimenti.</p>"""),
}

for lang in ('en', 'it'):
    os.makedirs(os.path.join(SRC, lang), exist_ok=True)
    for name, d in (('privacy.html', PRIVACY), ('cookie.html', COOKIE), ('contact.html', CONTACT)):
        t, b = d[lang]
        open(os.path.join(SRC, lang, name), 'w', encoding='utf-8').write(page(lang, t, b, NAV[lang]))

ROOTPAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>StackCalc – free crypto calculators</title>
<meta name="description" content="Free crypto calculators: Bitcoin DCA, position size and futures profit/loss. English, Italiano, Deutsch, 中文, Français, Español.">
<link rel="canonical" href="__DOMAIN__/">
<link rel="alternate" hreflang="x-default" href="__DOMAIN__/">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/fonts.css">
<style>body{margin:0;background:#1a0f1f;color:#fff;font:17px/1.6 Inter,system-ui,sans-serif;display:grid;place-items:center;min-height:100vh}
main{padding:24px;text-align:center}h1{font:300 40px "Inter Tight",sans-serif;margin:0 0 18px}b{color:#ff8fa3;font-weight:600}
nav{display:flex;flex-wrap:wrap;gap:10px;justify-content:center}a{color:#fff;border:1px solid #3d2b47;border-radius:8px;padding:10px 16px;text-decoration:none}</style>
<script>{const L=['en','it','de','zh','fr','es'],n=(navigator.language||'en').slice(0,2);location.replace((L.includes(n)?n:'en')+'/')}</script>
</head><body><main><h1>Stack<b>Calc</b></h1><nav>
<a href="en/" hreflang="en">English</a><a href="it/" hreflang="it">Italiano</a><a href="de/" hreflang="de">Deutsch</a><a href="zh/" hreflang="zh">中文</a><a href="fr/" hreflang="fr">Français</a><a href="es/" hreflang="es">Español</a>
</nav></main></body></html>
"""
open(os.path.join(SRC, 'index.html'), 'w', encoding='utf-8').write(ROOTPAGE)
open(os.path.join(SRC, 'assets', 'favicon.svg'), 'w').write(
 '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#1a0f1f"/>'
 '<rect x="12" y="38" width="10" height="14" rx="2" fill="#8f7aa8"/><rect x="27" y="28" width="10" height="24" rx="2" fill="#c7b8d3"/>'
 '<rect x="42" y="14" width="10" height="38" rx="2" fill="#ff8fa3"/></svg>')
print('legal pages written')
