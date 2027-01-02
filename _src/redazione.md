# Redazione di Atomo e Orbita

Manuale operativo per chi scrive e pubblica, compreso Claude in una conversazione nuova. Leggere tutto prima di scrivere il primo pezzo.

## Identità

- **Nome**: Atomo e Orbita. Nel logo si scrive "Atomo & Orbita"; ovunque sia testo (titoli, email, social, firme) si scrive con la "e".
- **Sito**: https://atomoeorbita.it (il .com rimanda al .it). Email: redazione@atomoeorbita.it.
- **Payoff**: Energia e spazio, senza semplificazioni.
- **Claim**: Le tecnologie che decideranno i prossimi trent'anni, spiegate a chi deve capirle.
- **Missione**: spiegare in modo chiaro e verificabile nucleare e spazio a chi lavora, investe o decide. Analisi, non notizie.
- **Visione**: il punto di riferimento in italiano che un ingegnere, un analista e un decisore pubblico possono citare insieme.
- **Palette**: grafite #121417, testo #E8ECEF, accento verde reattore #3DDCC8. Titoli Space Grotesk maiuscolo spaziato, testo Source Serif 4.

## Regole di scrittura

1. **Fonti primarie prima di tutto**: documenti ufficiali, atti parlamentari, bilanci, dati di agenzie (IAEA, ESA, ASI, ISIN, Eurostat). La stampa si linka solo quando aggiunge qualcosa. Ogni numero ha fonte e data.
2. **Cercare sempre prima di scrivere**: niente dati a memoria su fatti recenti. Verificare con ricerca web e, quando possibile, leggere il documento originale.
3. **Né pro né contro**: niente tifo per o contro nucleare, spazio pubblico o privato. Si descrive cosa funziona, cosa costa, chi decide, cosa manca.
4. **Dire quando non si sa**: l'incertezza fa parte dell'analisi.
5. **Niente numeri inventati, niente placeholder nei pezzi pubblicati**: se un dato non si trova, si scrive che non è pubblico.
6. **Tono**: diretto, sobrio, concreto. Frasi corte. Niente "rivoluzione", "svolta epocale", "game changer". Spiegare le sigle alla prima occorrenza. Dare sempre un ordine di grandezza per i numeri grandi.
7. **Struttura tipo**: apertura con il fatto e perché conta; sezioni con titoli H2; dove serve una tabella; chiusura "Cosa guardare" o "In sintesi" con 3 punti concreti; riga finale in corsivo con le fonti principali linkate.
8. **Link interni**: ogni articolo linka almeno un altro articolo del sito quando pertinente.
9. **Lunghezze**: Il Punto 600-800 parole; analisi e Spiegato bene 1.200-1.600; Dossier 3.000+.
10. **Rileggere**: prima di pubblicare, controllare date, cifre e nomi contro la fonte.

## Formati (campo `format` nel front matter)

- `punto` – Il Punto, settimanale, categoria `confine`. È anche la newsletter.
- `analisi` – analisi su un tema di attualità con dati.
- `spiegato` – Spiegato bene: pezzo didattico senza scadenza.
- `dossier` – approfondimento mensile con tabelle e dati scaricabili.
- `intervista` – una al mese, dal quarto mese.
- `notizia` – Notizia del giorno (dal 31/12/2026): una notizia dal mondo su nucleare o spazio, ogni mattina. Regole sotto.

### Notizia del giorno (deciso il 30/12/2026 con il direttore)
- Ogni mattina una sola notizia, delle ultime 24-48 ore, da fonti affidabili (agenzie, enti ufficiali, WNN, ESA, NASA, ASI, AIEA, aziende). Alternare nucleare e spazio; preferire notizie che toccano Italia ed Europa o temi già trattati dal sito.
- Non ripetere notizie già coperte (controllare gli articoli degli ultimi 14 giorni) e non duplicare il tema dell'articolo programmato quel giorno.
- 250-450 parole. Titolo che risponde a una domanda o contiene il fatto principale (SEO/GEO). Primo paragrafo in grassetto con chi, cosa, quando, dove. Poi "Perché conta" e, se serve, "Cosa succede ora". Almeno 2 link a fonti esterne nel testo e 1-2 link interni ad articoli del sito. Riga finale *Fonti:*.
- Front matter: `format: notizia`, `category: atomo` o `orbita` (o `confine` se entrambe), data del giorno, `foto:` con specifiche Commons (`en:` / `cerca:` / `File:`).
- Anteprima PDF a Roberto prima di pubblicare: si pubblica solo dopo "pubblica". Insieme all'anteprima: post LinkedIn diviso in testo + primo commento con il link, post Facebook, tag suggeriti.
- Rosatom e aziende statali cinesi si possono citare come notizia, mai come pubblicità. Nessun nome personale di Roberto nei file pubblici.

## Sezioni (campo `category`)

- `atomo` – fissione, SMR, fusione, ciclo del combustibile, scorie, politica energetica.
- `orbita` – lanciatori, satelliti, esplorazione, difesa, economia spaziale, Italia ed ESA.
- `confine` – dove i due mondi si toccano: propulsione nucleare spaziale, reattori per lo spazio, materiali critici, geopolitica delle infrastrutture. Qui esce Il Punto.

## Calendario

- **Lunedì**: Il Punto (confine, 600-800 parole). Dopo la pubblicazione, inviarlo come newsletter da Brevo (lista "Atomo e Orbita", mittente redazione@atomoeorbita.it, nome mittente "Atomo e Orbita").
- **Mercoledì**: Atomo. **Venerdì**: Orbita. Ogni due settimane uno dei due è uno Spiegato bene.
- **Ultimo venerdì del mese**: Dossier.
- **Schede Numeri**: quando c'è un dato nuovo dalla fonte.
- La **Rassegna** si aggiorna da sola ogni mattina (GitHub Actions, `_src/rassegna.py`).

Primo Punto: lunedì 26 ottobre 2026. Primo Dossier: fine ottobre 2026.

## Scaletta prossimi pezzi

**Dossier 1 – Nucleare in Italia: la mappa completa** (fine ottobre): legge 169/2026, decreti attuativi attesi, attori (MASE, ISIN, Sogin, Nuclitalia, Edison/EDF/Nuward, Newcleo, Ansaldo), siti e Deposito nazionale, aziende quotate, tempi. Tabelle: attori e ruoli; calendario; aziende e capitalizzazione.

**Idee per Il Punto** (una a settimana, scegliere in base all'attualità):
- La scelta di Nuclitalia sul design SMR (attesa novembre 2026)
- Fusione Airbus-Leonardo-Thales: cosa resta a Torino
- Themis: il primo salto del dimostratore riutilizzabile europeo
- La costellazione nazionale annunciata da Urso: cosa si sa
- HALEU: perché l'Europa non ha un piano
- IRIS²: dal contratto al primo lancio

**Atomo in coda**: fusione (ITER, progetti privati, Eni-CFS); il Deposito nazionale regione per regione; costo del kWh nucleare, cosa dicono i contratti veri (Hinkley, Dukovany); Italia e il PNIEC.

**Orbita in coda**: **costellazioni satellitari: quanto costano, a cosa servono, chi le fa in Italia** (priorità: Search Console mostra già ricerche su costi, casi d'uso e osservazione della Terra); Vega E e il motore M10; COSMO-SkyMed terza generazione; Space Rider; l'astronauta italiano su Artemis; i dati satellitari come servizio.

**Search Console (25 ottobre 2026)**: le pagine con più impressioni e zero clic erano SMR (60), Italia nello spazio (55) e satelliti militari (48). Il 25 ottobre ho ritoccato i titoli sulle ricerche reali: "cosa significa SMR", "Agenzia Spaziale Italiana" e "NASA italiana", "satellite militare", "centrali nucleari nel mondo". Ricontrollare a metà novembre.

**Serie SMR (cluster, decisa il 30 ottobre 2026 con il direttore).** Guida principale: `/atomo/smr-cosa-sono-europa/` (non riscriverla: osservare 3-4 settimane la posizione di "smr significato" in Search Console). Satelliti pubblicati o programmati: Come funziona (30/10), SMR in Italia (3/11), Quanto costa (5/11), SMR vs centrale tradizionale (10/11). Bozze pronte e NON pubblicate (`draft: true`): significato delle sigle, quanto è grande, aziende, Europa, sicurezza, scorie. Si pubblicano solo se Search Console mostra ricerche su quei temi; prima ricontrollare date e cifre. Le serie si fanno con i campi `serie`, `ordine`, `serie_label`; gli articoli con data futura escono da soli con la ricostruzione quotidiana delle 04:40 UTC; i link verso articoli non pubblicati restano testo semplice finché non escono. Una versione riscritta della guida è in archivio nella conversazione, non sul sito.

**Schede Numeri da fare**: inventario rifiuti radioattivi per regione (ISIN); reattori nel mondo (fatta, aggiornare a ogni revisione WNA); lanci orbitali dell'anno; SMR in Europa per stato di avanzamento; satelliti italiani in orbita; contributi ESA per paese.

## Come si pubblica

1. Scrivere il file in `_src/content/articoli/AAAA-MM-GG-slug.md` con front matter: `title`, `slug`, `category`, `date`, `description`, `format`; opzionali `pillar: true`, `updated`, `draft: true`, `foto`. La `foto` è la foto d'apertura da Wikimedia Commons: `foto: File:Nome_esatto.jpg` oppure `foto: en:Titolo voce Wikipedia` (prende la foto principale della voce), più alternative separate da `|` (anche `cerca:parole chiave`). Il workflow `foto.yml` parte da solo al push dell'articolo, salva autore e licenza in `_src/data/foto.json` e ricostruisce il sito: dopo il push aspettare un minuto, fare pull e controllare in `foto.json` che la foto mostri davvero il soggetto (niente loghi, schemi, impianti vicini o omonimi). Se è sbagliata, indicare un `File:` preciso. Le foto della mappa si correggono con `ESCLUSI` e `SPAZIO_CERCA` in `_src/foto_mappa.py`.
2. `python3 _src/build.py` (serve `pip install markdown jinja2`).
3. Prima del commit: `git pull --rebase origin main`, perché la Rassegna fa un commit automatico ogni mattina. Se ci sono conflitti sui file HTML generati, rilanciare `python3 _src/build.py`, `git add -A` e continuare. Poi commit e push su `main` del repository `miciodesign/atomoeorbita`. Hostinger pubblica da solo.
4. Verificare la pagina online. Per Il Punto, inviare la newsletter da Brevo con lo stesso testo e il link all'articolo.

Le pagine fisse stanno in `_src/content/pagine/`, le schede Numeri in `_src/content/numeri/` (campi `title`, `slug`, `updated`, `source`, `headline`, `description`).

## Cosa non si fa

- Nessun banner, ticker o pubblicità. Nessun contenuto sponsorizzato né guest post.
- Nessun piano a pagamento finché la testata non ha costruito autorevolezza e una lista email: quando sarà il momento, piano "Analista" intorno ai 9 €/mese e piano Team da 5 licenze.
- Affiliazioni (Amazon per i libri, corsi) solo nella pagina Risorse, dichiarate, e solo quando c'è traffico.
- Nessun tracciamento con cookie: se servono statistiche, Search Console o uno strumento senza cookie.

## Decisioni rinviate

- **Versione inglese**: superata dalla decisione del 16/12 (versione inglese leggera, vedi sotto).
- **Abbonamento a pagamento**: quando c'è autorevolezza e una lista email di qualche migliaio di iscritti.
- **Affiliazioni**: Amazon per i libri nella pagina Risorse, quando c'è traffico (Amazon chiude l'account senza 3 vendite in 180 giorni).
- **Instagram**: no per ora (niente link nei post, serve materiale visivo dedicato, il nostro lettore è su LinkedIn). Registrare solo il nome @atomoeorbita con logo e link al sito, senza pubblicare.
- **Banner o ticker di notizie**: no. La Rassegna quotidiana è la risposta a quel bisogno.

## Strumenti e accessi

- Hosting: Hostinger, deploy da GitHub (`miciodesign/atomoeorbita`, ramo `main`).
- Email: Hostinger, `redazione@atomoeorbita.it`, con inoltro alla casella personale del direttore.
- Newsletter: Brevo, lista "Atomo e Orbita", modulo con doppia conferma; pagine `/grazie/` e `/benvenuto/`.
- Google Search Console: proprietà verificata con file HTML nella radice (non cancellarlo); sitemap inviata.
- Social: Pagina Facebook e Pagina LinkedIn `atomoeorbita`, linkate nel footer.
- Rassegna: GitHub Actions `.github/workflows/rassegna.yml`, ogni giorno alle 04:40 UTC; fonti in `_src/rassegna.py`.

## Per Claude, in una conversazione nuova

Leggere questo file, poi `_src/config.json` e gli ultimi articoli in `_src/content/articoli/` per il tono. Prima di scrivere, cercare le fonti. Prima di pubblicare, dire al direttore cosa si sta per pubblicare in una riga; se ha detto "procedi", pubblicare e riassumere. Rispondere sempre in italiano.

## Pixabay (dal 6 novembre 2026)
Chiave API nel secret GitHub `PIXABAY_KEY` (mai nei file). Strumento sul ramo `trascrizione`: scrivere righe `foto|query inglese|n` o `video|query|n` in `pixabay.txt`, push → il workflow `pixabay` scarica in `pixabay/<query>/` con `info.json` (autore, pagina). Licenza Pixabay: uso libero senza attribuzione obbligatoria, niente hotlink. Uso previsto: immagini e clip negli Short; per il sito restano prima scelta le foto Wikimedia con credito.

## Linea per i prossimi 60 giorni (dal 6 novembre 2026)
Non aumentare la quantità, ottimizzare ciò che mostra segnali di crescita.
- Ritmo invariato: lunedì Il Punto + newsletter, mercoledì nucleare, venerdì spazio, 1 dossier al mese.
- SMR: presidio forte, i satelliti del cluster entrano nello slot del mercoledì (non in più).
- Titoli e description: rivedere le pagine con molte impressioni e pochi clic; evitare titoli che Google soddisfa da solo.
- Non toccare ciò che già porta clic (lanciatori riutilizzabili): sviluppare collegati e link interni.
- Mappa = asset distintivo: titolo esplicito, viste #nucleare e #spazio, linkata da ogni articolo (box "Continua a esplorare").
- Link interni sistematici: articolo → glossario → mappa → dossier.
- Short "Una parola, un minuto" con rimando all'approfondimento sul sito.
- Search Console ogni settimana: query con molte impressioni e CTR basso, pagine in posizione 5-15, nuove query, ingressi stabili in top 10.
Bussola: Google può dare la risposta semplice; Atomo e Orbita deve dare al lettore un motivo per voler capire di più.

Modifiche del 6/11: titolo SMR → "SMR: cosa sono i piccoli reattori modulari e perché se ne parla tanto" (+ description); mappa → "Mappa delle centrali nucleari nel mondo e delle basi spaziali" con pulsanti ☢️/🚀; box percorso in tutti gli articoli; newsletter "Ogni lunedì, in 5 minuti…". Verificare effetto su CTR dal 13/11.

Checklist SEO del 12/11 (dal consulente di Roberto): applicata. Titolo SMR → "SMR: significato, cosa sono e come funzionano i piccoli reattori nucleari" con H2 Cosa significa / Come funziona / Vantaggi / Europa / Italia; scheda Numeri → "Centrali nucleari nel mondo: quante sono e dove si trovano" con sezione "Quante centrali…", top 5 paesi e link alle zone della mappa; mappa con nota 443/79 e link alla scheda. SMR Italia esiste già (3/11). **Da qui: non toccare titoli e testi di queste pagine fino al 7 dicembre**; si guarda solo Search Console (query, impressioni, clic, CTR, posizione).

## Nuova identità visiva: "Archivio tecnico" (decisa il 14 novembre 2026)
Motivo: il vecchio stile (fondo scuro, turchese #3DDCC8, Space Grotesk) è molto diffuso tra i siti tech. Scelta di Roberto: fondo chiaro, più autorevole.
- Colori: carta avorio #F3EFE6, carta chiara #FBF8F2, inchiostro #1C1B18, grigio #6B655A, linee #DDD5C5, accento rosso mattone #B4321C (hover #8E2614), verde secondario #2F5D50.
- Caratteri: titoli Fraunces (600), testo Newsreader, etichette/menu/date IBM Plex Mono 500. Self-hosted.
- Bozza CSS di prova: `_src/tema-nuovo/archivio-tecnico.css`.
- Da adattare: mappa in versione chiara (carta geografica), logo/favicon/og-image, newsletter Brevo, avatar e banner YouTube, profilo e copertina Facebook, LinkedIn, card degli Short (restano su fondo scuro ma con rosso mattone e caratteri nuovi).
- **Data del cambio: 8 dicembre 2026**, dopo la "fotografia" Search Console a 30 giorni del 7 dicembre, così i numeri restano confrontabili. La grafica social si prepara prima, e il cambio si fa tutto insieme.

Seconda analisi SEO (14/11, 1.420 impressioni / 20 clic in 3 mesi): quasi tutto già applicato il 6 e il 12/11. Unico punto in sospeso, **da fare il 7 dicembre se la pagina SMR è ancora a zero clic**: far iniziare la meta description con la definizione ("SMR significa Small Modular Reactor, cioè piccolo reattore modulare: …"). Corretto il 14/11 l'articolo sulle scorie (Onkalo ha la licenza dal 22/10, ora linkato).

## Misurazione (dal 14 novembre 2026)
- **GoatCounter** (atomoeorbita.goatcounter.com, account di Roberto su redazione@): visite reali di tutte le provenienze, senza cookie. Script in base.html, privacy aggiornata.
- **Bing Webmaster Tools**: sito aggiunto, sitemap inviata il 14/11 (38 URL). Alimenta anche Copilot/ChatGPT/DuckDuckGo.
- Idee in coda per attirare visite: LinkedIn (anche rete del corso CIM Nuclear Academy dal 26/11), proporre la mappa ad associazioni di settore (backlink), Dossier PDF come regalo per l'iscrizione alla newsletter. Niente pubblicità a pagamento per ora.

## eBook per studenti (deciso il 14/11)
"Nucleare e spazio, spiegati bene. Guida per studenti": PDF gratuito + pagina web, con invito a iscriversi a Il Punto. Indice in `_src/ebook/indice.md`. Uscita metà dicembre, impaginato con la nuova identità.

**Aggiornamento 17/11:** su richiesta di Roberto il cambio di identità è stato anticipato al 17 novembre (invece dell'8 dicembre). Nella fotografia del 7/12 tenerne conto: il nuovo stile è online dal 17/11. Caratteri ora ospitati sul sito (niente più Google Fonts).

## Strumenti (online dal 17/11/2026)
- /strumenti/ (hub), /satelliti/ (ISS, Tiangong, Hubble, COSMO-SkyMed, CSG, PRISMA in diretta con satellite.js), /lanci/ (calendario LL2 con ora italiana).
- Dati aggiornati ogni mattina dal workflow spazio-dati.yml (CelesTrak + The Space Devs), che ricostruisce il sito.
- Nel menu "Strumenti" ha preso il posto di "Mappa"; /mappa/ resta allo stesso indirizzo.
- Dal 17/11 anche /nucleare-europa/ (Energy-Charts, workflow europa-energia.yml ogni ora; Regno Unito escluso per dati incompleti) e /radiazioni/ (calcolatore: radon regionale ISPRA-ISS × 0,025 mSv per Bq/m³, UNSCEAR, RadiologyInfo). Hub /strumenti/ diviso in Nucleare e Spazio.
- Dal 17/11 sezione /scuola/: fumetti "Tomo e Orbi" per le medie (Tomo = atomo, Orbi = satellite), PDF gratuiti CC BY-NC in _src/static/scuola/, sorgenti disegni in personaggi.py (cartella di lavoro /home/claude/fumetti). Accessi: fascia in fondo alla homepage, gruppo "Per le scuole" in /strumenti/, piè di pagina. Non nel menu in alto. Sui social: un post di lancio, poi al massimo un annuncio al mese.

## Controllo GSC 18/11/2026
- Pagina SMR (smr-cosa-sono-europa): da ~170 impressioni/settimana (ottobre-inizio novembre) a 49 negli ultimi 7 giorni, sempre 0 clic. Mappa stabile (~66/sett.), Centrali nel mondo in leggera crescita (38).
- Causa probabile: cannibalizzazione con l'articolo /atomo/come-funziona-smr/ dopo il cambio titolo del 12/11 ("...e come funzionano") + assestamento.
- Decisione: nessuna modifica fino al 7/12. Il 7/12, se non risale: titolo pagina principale = "SMR: significato e cosa sono i piccoli reattori nucleari" (via "come funzionano"), H2 "Come funziona" ridotto a sintesi con link a /atomo/come-funziona-smr/; poi meta description.

## Calendario approvato il 21/11/2026
- lun 23/11: Il Punto (IEA, Parigi, sondaggio SMR, ClearSpace-1) — campagna Brevo 8 programmata ore 9; possibile breve COP31 (nuova prova dom 22 sera, serve "programma").
- mer 25/11: "Smantellare una centrale nucleare" (già nel repo, esce da solo).
- lun 30/11: lancio guida per studenti con Il Punto dedicato (serve ok di Roberto sui capitoli 7-12).
- mer 2/12: "Lavorare nella filiera nucleare: certificazioni per imprese e tecnici" (bozza ven 27/11).
- mer 9/12: "Si può fare il nucleare in un paese sismico?" (bozza ven 4/12).

## Note 27/11 (GSC 3 mesi e AI generativa)
- 27/11: aggiunta sezione "I satelliti militari italiani: quali sono" (tabella) a satelliti-difesa; Vega: titolo e descrizione accorciati. Verificare clic il 7/12.
- Query satelliti-difesa: "satellite militare" pos 39 (non inseguire); "satelliti militari italiani" pos 10, "satellite difesa" pos 11; costellazioni osservazione Terra pos 2-3.
- Report AI generativa (3 mesi): 155 impressioni, 17 pagine. Reattori nel mondo 43, SMR cosa sono 23, Italia nello spazio 13, Satelliti difesa 13, Lanciatori 12, Mappa 11, Vega 11.
- 7/12 SMR: cambiare SOLO titolo e descrizione, non il testo (citato dall'AI).
- Orbita rende bene: valutare un articolo spaziale ogni due settimane.
- LinkedIn: un post per ogni articolo nucleare (link nel primo commento).

## Pagine "Chi è chi" (ok Roberto 28/11)
- Due pagine fisse in Strumenti: "Chi è chi nel nucleare italiano" e "Chi è chi nello spazio italiano".
- Divise per ruolo; scheda breve per azienda (città, cosa fa, progetto concreto, fonte). Niente classifiche ("principali attori"), criterio scritto in pagina, nessuno paga, indirizzo per correzioni.
- Anteprima nucleare entro ven 12/12, spazio entro ven 19/12.
- 8/12: bozza nucleare pronta in _src/content/pagine/chi-e-chi-nucleare.md (/chi-e-chi-nucleare/), scheda in Strumenti e voce nella ricerca. Pubblicata 8/12 (ok di Roberto). Linka /dichiarazione-ambientale/: pubblicarle insieme. Esclusi di proposito i soggetti senza progetto nucleare documentato.

## Spunti per il Punto del 7/12
- Sogin compra Deposito Avogadro (Saluggia) da FCA Partecipazioni, 5,95 mln, 30/11 (Dire, Italpress; affitto ~3 mln/anno secondo Today).
- Temelin (Rep. Ceca): primo carico di combustibile Westinghouse al posto del russo TVEL nel reattore 1, 66 elementi su 163 (Euronews 30/11, expats.cz, oEnergetice). Contesto: Westinghouse già usato 2002-2009 con problemi tecnici, poi tornato a TVEL; via libera SÚJB estate 2026; anche Framatome fornitore; Dukovany in preparazione.

## GSC 4/12 (3 mesi, query) — per il 7/12
- Famiglia "significato SMR", 0 clic: smr significato 246 impr; smr 88; cosa significa smr 21; cosa vuol dire smr 20; smr acronimo 13 (~390 impr). -> 7/12: titolo "SMR: significato e cosa sono i piccoli reattori nucleari" + descrizione che inizia con "SMR significa Small Modular Reactor..." + verificare che la prima frase dia la definizione.
- Centrali nel mondo: centrali nucleari nel mondo 51, quante centrali nucleari ci sono nel mondo 14, mappa centrali nucleari nel mondo 10 (1 clic). -> 7/12: controllare con filtro pagina quale pagina risponde (reattori-nel-mondo o mappa) e mettere "quante" + numero nel titolo/descrizione.
- Pagine 4/12: reattori-nel-mondo 4 clic/201 impr (in crescita), satelliti-difesa 139, vega 43, lanci 21 (prima volta).
- Sarov (Russia), sera del 3/12: esplosione al centro VNIIEF (armi nucleari, Rosatom), 5 morti. Versione ufficiale: carica di propellente detonata in un impianto di munizioni convenzionali, nessuna conseguenza radiologica. Città chiusa: verifica indipendente impossibile. Fonti: AP/Washington Times, Moscow Times, Al Jazeera. Nel Punto: box breve "non è una centrale".

## Guida "Come si legge la dichiarazione ambientale di una ex centrale" (ok Roberto 5/12)
- Pagina in Strumenti, esempio Caorso (DA V edizione 2026-2029, dati al 30/06/2026, testo locale in /home/claude/fonti/DA-Caorso-2026.txt, non nel repo pubblico). Non ricaricare il PDF: link alla pagina ufficiale Sogin.
- Numeri: EMAS IT-001706 dal 28/04/2015; rifiuti I sem 2026: 830 m3 condizionati, 189 da trattare; formula di scarico al 100% = 1/100 del limite pubblico (1 mSv/a); scarichi reali molto sotto 1/1000; radiografia dentale ~10.000 volte di più. Attenzione: nel documento restano riferimenti a 2022/2023 da edizioni precedenti, usare solo dati chiaramente aggiornati.
- Collegare calcolatore /radiazioni/ e link alle DA degli altri siti Sogin. Anteprima entro gio 10/12.
- 8/12: bozza pronta in _src/content/pagine/dichiarazione-ambientale.md (URL /dichiarazione-ambientale/), scheda in Strumenti e voce nella ricerca. Pubblicata 8/12 (ok di Roberto). Link ufficiale usato: sogin.it/it/sostenibilita/ambiente/ambiente.html (sezione Reporting).

## Fonti per l'articolo costi (23/12)
- Politecnico NEIO 2026 (28/10): primo SMR IT 110-217 €/MWh, realistico 135-196; 9.000 €/kW 8 anni -> 217; 8.000 €/kW 6 anni -> ~150 (Qualenergia, Euroborsa).
- Qualenergia "Nucleare italiano, tempi e costi degli Smr alla prova dei fatti": Lazard 2026 SMR 214 $/MWh, grandi 175-255; Ember 2026 batterie Italia LCOS ~49 €/MWh (~64 con ricarica); studio Polimi-Insubria 120 combinazioni.
- ENEA-Confindustria 2025: SMR/AMR 70-110 USD/MWh secondo studi IEA.
- Audizione Camera 5/2/2026: SMR ~100-180+ €/MWh, Gen III+ ~110-180+.
- CATF/Polimi "From Fragmentation to Fleet" (ott 2026): costi scendono con flotta coordinata europea.
- IEA: 48/52 cantieri dal 2017 cinesi o russi (92%).

## 7/12 interventi SEO
- smr-cosa-sono-europa: titolo "SMR: significato, costi e quando arrivano in Italia", nuova descrizione, sezione "Quanto costa un SMR?" (Politecnico). Diagnosi: "smr significato" pos 7,7 ma 0 clic per risposta AI Overview.
- reattori-nel-mondo: titolo "Quante centrali nucleari ci sono nel mondo? Mappa e numeri 2026", dati WNA 7/12 (444/82/118, 32 paesi, Cina 42 in costruzione, Bangladesh nuovo), quote mix 2025, dato IEA 92%. Posizioni prima: 15,7 / 22 / 25,7.
- Da verificare a fine dicembre (2-3 settimane).

## Routine dopo ogni pubblicazione
- Aggiornare l'elenco privato delle aziende citate (tenuto fuori dal repository) e taggare le aziende nei post LinkedIn.
- Contenuti pagati, se mai ci saranno: sempre con la scritta "Contenuto sponsorizzato"; il testo non dipende da chi paga.

## Impegni decisi il 21/12/2026
- **Il Punto 28/12 = speciale "Il 2026 in 10 fatti"** (nucleare + spazio, ogni fatto con link a un nostro articolo), con newsletter. Anteprima sabato 26/12. Dentro:
  - AIEA: capacità mondiale fino a più che triplicata al 2060 (Grossi, ottobre); Ucraina prima minaccia alla sicurezza nucleare.
  - Italia: legge delega 169/2026, rinvio scorie dalla Francia al 2040, Sogin e Saluggia, newcleo Precursor, Vega.
  - Germania: uscita dal nucleare, fino a 35 mld (ok UE) per 11 GW di centrali a gas al 2031; nella prima asta turbine anche di Ansaldo Energia (Genova). Link all'articolo costi del 23/12.
  - Riga su newcleo–Exodys (accordo di valutazione per materiali riciclati per il MOX, 21/12; dopo Curio).
  - Curiosità dell'anno, in chiusura: DASSAI MOON, primo sake fermentato nello spazio (ISS, gravità lunare simulata; 116 ml da ~260 g di mosto; 100 ml venduti a 110 mln di yen, ~640.000 euro, per la ricerca spaziale giapponese).
  - Notizia breve sul sottomarino russo Perm (Yasen-M, consegnato alla Marina il 27/11, primo con Zircon di serie; impostato luglio 2016, varato marzo 2025). Taglio: il reattore e i tempi del cantiere, non i missili.
- **Spiegato sul MOX: mercoledì 30/12/2026**. "Combustibile riciclato: cos'è il MOX e perché lo vogliono i nuovi reattori". Aggancio: accordi newcleo con Curio ed Exodys (21/12, solo valutazione), centro FASTER in Francia; legame con le scorie (riciclo riduce quelle a vita lunga). Anteprima entro il 28/12. Nel Punto del 28/12 una riga su Exodys.
- **Pubblicati 23/12**: Chernobyl, cosa successe; centrali nucleari più vicine all'Italia (distanze calcolate in redazione).
- **Articolo di gennaio (data da fissare, dopo il 20/1): "Dall'officina all'orbita"**. Come una piccola azienda meccanica entra nella filiera spaziale (e nucleare): certificazioni, distretti, piattaforme di Confindustria. Esempi da La Stampa Cuneo del 23/12/2026 (aziende meccaniche piemontesi entrate nella filiera aerospaziale). Collegare alla sezione Filiera.
- **Idea gen/feb (da fissare): come è cambiata l'opinione degli italiani sul nucleare dal 1987 a oggi.** Sondaggi, persone che hanno cambiato idea in entrambe le direzioni, ragioni di chi resta contrario. Tono equilibrato; interviste d'opinione (es. MF 27/12/2026) solo come esempi.
- **29/12/2026**: pubblicati "Decreto sul nucleare: cosa prevede la bozza" (fuori calendario, notizia del Sole 24 Ore) e la nuova pagina **/miniere-uranio/** (mappa, dati WNA 2025 in `_src/data/miniere.json`, aggiornare ogni anno a dicembre). **Lunedì 4/1/2027**: "Da dove viene l'uranio? Dalle stelle alle miniere" (Spiegato, già nel repo, esce da solo). Nello Spiegato del 2/1 mettere link a /miniere-uranio/; nel Punto del 3/1 citare mappa e decreto.
- **Analisi SMR che crescono: mercoledì 6/1/2027** (deciso il 30/12, spunto articolo 30/12 "I mini reattori nucleari non sono più così piccoli"). "Quanto è piccolo un piccolo reattore? Perché gli SMR crescono": Oklo Aurora 15→50→75 MWe (data center); Holtec 160→300→320 MWe netti, Palisades Pioneer-1/2 ora 340 MWe nei documenti NRC (giugno 2026); NuScale 50→60→77 MWe per modulo, 12 moduli = 924 MWe, piscina combustibile condivisa. Tabella con modelli citati per l'Italia (newcleo, Westinghouse AP300, EDF Nuward, Rolls-Royce SMR): potenza iniziale vs attuale, da verificare. Legame con compensazioni del decreto (esempio 300 MW) e dimensione dei siti. Aggiungere sezione "Il vero punto è la fabbrica": Rolls-Royce SMR 470 MWe, 90% costruito in fabbrica, ~1.500 moduli; MoU con ABB (fine dicembre 2026, solo protocollo d'intesa, ABB UK Warrington: automazione/elettrificazione) e accordo con Aker Solutions per i moduli. Anteprima entro il 4/1.
- **Spiegato fusione: venerdì 8/1/2027** (deciso il 30/12, spunto La Stampa 30/12 "Fusione nucleare, tra illusioni e realtà", Lincei, F. Pegoraro: primo prototipo anni '40-'50). "Fusione nucleare: a che punto siamo davvero e quando arriverà l'energia": come funziona, fusione vs fissione, calendario ITER/DEMO (verificare baseline ITER ufficiale), privati (CFS con Eni, Helion, Energy Singularity: cosa dimostrato e cosa no), Italia (DTT Frascati, ENEA, ASG, Eni, fornitori ITER), ricadute dei plasmi (medicina, spazio). Non riprendere testo della Stampa, solo citazione breve con link. Link all'articolo HH70 del 14/12. Anteprima entro il 5/1.
- **Analisi nucleare avanzato in Borsa: domenica 10/1/2027** (deciso il 2/1, spunto MF 2/1 "Bending Spoons e Newcleo, due debutti opposti"). "Nucleare avanzato in Borsa: cosa è successo a newcleo, Oklo e NuScale": newcleo al Nasdaq 22/9/2026 (ticker NWCL, SPAC NewHold III, valutazione 2,4 mld $, -16,5% in apertura), -77% in meno di tre mesi, ~0,8 mld a metà dicembre; 71% delle azioni registrate per la vendita a fine lock-up (fine marzo 2027, Sole 24 Ore 10/12); confronto Oklo, NuScale e grandi gruppi. Separare progressi tecnici (Brasimone, MOX, accordi) dal titolo. Nessun consiglio di investimento, avviso in fondo. Anteprima entro il 7/1.
- **Spiegato radioprotezione: sabato 9/1/2027** (deciso il 30/12). "Radioprotezione: come ci si difende dalle radiazioni e chi controlla in Italia": sievert con esempi, tempo/distanza/schermatura, limiti di legge (verificare sul D.Lgs. 101/2020 vigente), radon, chi controlla (ISIN → nuova Autorità della bozza di decreto, ARPA, esperto di radioprotezione), dose vicino a una centrale. Link a /radiazioni/, SMR sicurezza, certificazioni. Anteprima entro il 6/1.
- **Spiegato uranio arricchito: sabato 2/1/2027.** "3%, 20%, 60%, 90%: dove passa il confine tra una centrale e una bomba". Esempi: Iran (440,9 kg al 60% secondo l'AIEA, siti senza ispezioni dopo giugno 2025) e Arabia Saudita (accordo 123 con gli USA del 22/7/2026, possibile arricchimento; Emirati "gold standard"). Tono neutro. Anteprima entro il 30/12.
- **Svizzera, voto del 28/2/2027 sull'abolizione del divieto di nuove centrali**: Spiegato mercoledì 17/2 (sì e no con lo stesso spazio, costi 8-43 mld CHF, centrali al confine); risultato lunedì 1/3. Riga in un Punto dopo la conferenza stampa del governo del 12/1.
- **Idea febbraio (data da fissare): "Chi compra l'elettricità nucleare? Big Tech, industria e auto".** Contratti diretti centrale-azienda: Microsoft/Three Mile Island, Amazon, Google con gli SMR, Geely a San'ao (Cina; Geely ha solo il 2% della prima fase, CGN 46%, resto Stato). Cosa significa per l'industria italiana. Pubblico: aziende/filiera.
- **Martedì 5/1/2027: "Nucleare in Italia: cosa deve succedere nel 2027"** (calendario dell'anno, da aggiornare). Decreto a Palazzo Chigi 22/12, scadenza ottobre 2027, Autorità per la sicurezza, Nuclitalia, sito deposito, voto Svizzera 28/2; roadmap AIN (18/12/2026) presentata come proposta del settore, con le obiezioni dei contrari. Annunciato nel post LinkedIn del 28/12.
- **Post LinkedIn**: 28/12 AIN (tag AIN), 29/12 Ansaldo-Franco Tosi (tag Ansaldo Energia), 31/12 Akkuyu. Preparare il testo il giorno dell'uscita.
- **Fine gennaio 2027 (data da fissare): "Eclissi del 2 agosto 2027: cosa vedremo dall'Italia, città per città"** (Orbita). Totalità max 6 min 23 s, la più lunga fino al 2114; Sud in prima fila (Sicilia oltre 90%, Lampedusa/Linosa 99,8% alle 11:14, Roma ~75%); da Lampedusa NON è totale (totalità in mare aperto). Perché le eclissi sono rare (meccanica orbitale), tabella città, sicurezza occhi, eclissi successive. Aggiornare a luglio 2027.
- **Punto 3/1/2027**: riga sul Milleproroghe: regime transitorio della legge sullo spazio (L. 89/2025) prorogato al 31/12/2027 (verificare pubblicazione in GU).
- **Febbraio 2027 (data da fissare): Spiegato "La legge italiana sullo spazio: cosa cambia per le imprese"** (autorizzazioni, assicurazioni, fondo, decreti mancanti). Pubblico: PMI della filiera.
- **Chi è chi nucleare**: aggiungere sezione "Chi scrive le regole" (MASE Divisione nucleare - N. Ippolito; ISIN - F. Campanella; Sogin - L. Mazzolin; ENEA - F. Mariotti), verificando ruoli sui siti ufficiali. Anteprima prima di pubblicare.
- **Spiegato sui sottomarini nucleari: PUBBLICATO il 27/12/2026 (anticipato per trend Google)**. Slot del 20/1 libero. Vecchia nota:. Come funziona un reattore navale, perché non serve rifornimento, differenze con una centrale, legame con gli SMR; aggancio Komsomolets (affondato nel 1989, rilasci misurati di recente). Anteprima entro il 15/1.

## Serie "Cantieri nucleari" (dal 17/12/2026, ogni giovedì)

Una scheda per i cantieri con una storia da raccontare, sempre con la stessa struttura: scheda tecnica, che reattore è (link a /tipi-reattori/), costi (previsto e attuale, per kW), chi paga, tempi, cosa insegna all'Italia. Se il costo reale non è pubblico (Russia, Cina), dirlo. Ogni scheda va collegata dal suo punto sulla mappa /centrali-nucleari-in-costruzione/: in `_src/data/cantieri.json` aggiungere `l` (link) e `ld` (data di uscita).

| Data | Cantiere |
|---|---|
| 17/12 | Hinkley Point C (Regno Unito) |
| 24/12 | Paks II (Ungheria) |
| 31/12 | Akkuyu (Turchia) |
| 7/1 | Darlington SMR (Canada) |
| 14/1 | El Dabaa (Egitto) |
| 21/1 | Linglong One, Changjiang (Cina) |
| 28/1 | BREST-OD-300 (Russia) |
| 4/2 | Xiapu, reattori veloci (Cina) |
| 11/2 | Xuwei HTR-PM600 (Cina) |
| 18/2 | Capo Nagloynyn, centrali galleggianti (Russia) |
| 25/2 | Kudankulam (India) |
| 4/3 | Shin Hanul (Corea del Sud) |
| 11/3 | La Cina e i suoi Hualong One |

## Pagina "Chi costruisce i satelliti nel mondo" (ok Roberto 16/12)

Dopo "Chi è chi nello spazio italiano" (19/12), prima settimana di gennaio. Gruppi: grandi costruttori, costellazioni, piccoli satelliti, aziende italiane.

## Sezione "Filiera" nucleare e spazio (ok 16/12)

Elenco internazionale, non solo italiano: deve aiutare anche le imprese italiane a lavorare all'estero. Non chiamarlo "albo". Inserimento gratuito e deciso dalla redazione. Scheda azienda: paese, ruolo nella filiera, cosa compra dai fornitori, link al portale fornitori ufficiale, certificazioni richieste (link all'articolo sulle certificazioni), fonte. Aziende russe: solo informazione, con avviso di verificare le sanzioni UE. Prima versione a gennaio, dopo "Chi è chi nello spazio italiano" (19/12).

## Versione inglese, leggera (ok 16/12)

Non tutto il sito: niente notizie in inglese. Gennaio: sezione /en/ con tasto lingua e hreflang; le due mappe in inglese (centrali e cantieri); una pagina "Italy's nuclear comeback". La sezione Filiera nasce in italiano e inglese. Ogni pagina inglese scritta e verificata, con anteprima come per l'italiano; aggiornarla quando cambia la pagina italiana corrispondente. Dopo 2-3 mesi controllare in Search Console le visite dall'estero e decidere se allargare.
