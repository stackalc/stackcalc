# StackCalc – come mettere il sito online

Il sito è statico: niente database e niente server da gestire. Hosting gratuito su **Cloudflare Pages**, codice su **GitHub**. GitHub aggiorna anche i prezzi del calcolatore DCA ogni notte. Unica spesa: il dominio, circa 10 $ l'anno.

## Cosa c'è nella cartella

| File / cartella | A cosa serve |
|---|---|
| `src/` | Il sito: una cartella per lingua (`en`, `it`, `de`, `zh`, `fr`, `es`), font, icona, prezzi |
| `config.json` | **Da modificare**: dominio, tuo nome, email, codice AdSense |
| `build.py` | Lo usa Cloudflare a ogni pubblicazione: inserisce i dati di `config.json`, crea `sitemap.xml`, `robots.txt` e `ads.txt` |
| `update_prices.py` + `.github/workflows/update-prices.yml` | Aggiornano i prezzi BTC, ETH e SOL ogni notte |
| `tpl/`, `prerender.py`, `legal.py`, `meta.py` | Servono solo per modificare le pagine (lo faccio io) |

## 1. Compra il dominio
1. Crea un account su **dash.cloudflare.com**.
2. Vai su **Domain Registration → Register Domains** e cerca il nome, per esempio `stackcalc.com`.
3. Compralo. Cloudflare lo vende a prezzo di costo, circa 10 $ l'anno per un .com.

## 2. Metti il codice su GitHub
1. Crea un account su **github.com**.
2. Premi **New repository**, nome `stackcalc`, poi **Create**.
3. Premi **uploading an existing file** e trascina **tutto il contenuto** di questa cartella, compresa la cartella `.github`. Su Windows è nascosta: in Esplora file vai su *Visualizza → Mostra → Elementi nascosti*.
4. Premi **Commit changes**.
5. Vai su *Settings → Actions → General → Workflow permissions*, scegli **Read and write permissions** e salva. Serve all'aggiornamento automatico dei prezzi.

## 3. Modifica `config.json` (direttamente su GitHub)
Apri il file, premi la matita e scrivi:
- `domain`: il tuo dominio completo, per esempio `https://www.stackcalc.com`
- `owner`: il tuo nome e cognome, che compare come titolare nella pagina Privacy
- `email`: è già inserita
- `adsense_client`: lascialo vuoto per ora

## 4. Pubblica su Cloudflare Pages
1. Su Cloudflare vai su **Workers & Pages → Create → Pages → Connect to Git** e scegli il repository `stackcalc`.
2. Imposta **Build command** `python3 build.py` e **Build output directory** `dist`.
3. Premi **Save and Deploy**. Dopo circa un minuto il sito è online su un indirizzo `….pages.dev`.
4. Vai su **Custom domains → Set up a custom domain** e scrivi il tuo dominio (`www.…`).

Da quel momento, ogni modifica su GitHub e ogni aggiornamento notturno dei prezzi ripubblicano il sito da soli.

## 5. Google Search Console (gratuito)
1. Vai su **search.google.com/search-console** e aggiungi il dominio. La verifica DNS con Cloudflare è automatica.
2. In **Sitemap** inserisci `sitemap.xml`.

Da qui vedrai per quali ricerche compare il sito e quanti clic riceve.

## 6. AdSense
1. Aspetta qualche settimana di visite, poi fai domanda su **adsense.google.com** con il tuo dominio.
2. Quando sei approvato, copia il codice editore (`ca-pub-…`) in `adsense_client` dentro `config.json`. Il sito si ripubblica con gli annunci e il file `ads.txt`.
3. In AdSense attiva **Privacy e messaggi → Messaggio GDPR**. È la finestra di consenso certificata da Google, obbligatoria per i visitatori europei.
4. Attiva gli **Annunci automatici** (Auto ads).

## Da sapere
- L'email `giangi1364@gmail.com` sarà visibile a tutti e può ricevere spam. Puoi cambiarla quando vuoi in `config.json`.
- I guadagni AdSense vanno dichiarati in Italia, dove sei residente fiscale. Chiedi al commercialista se rientrano nei redditi occasionali o se serve la partita IVA.
- La pagina Privacy è un modello ragionevole, non una consulenza legale.
