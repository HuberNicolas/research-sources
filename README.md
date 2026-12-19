# Wissenschaftliche Quellen

Wo man wissenschaftliche Literatur, Daten und Fachwissen findet, und wie man sie per API oder Python abfragt: Datenbanken, Suchmaschinen, Preprint-Server, Journals, Fachgesellschaften und Werkzeuge.

114 Quellen in 13 Bereichen, davon 32 Favoriten und 46 mit API.

## Legende

- ⭐ Favorit
- **Ø**: Mittel aus Bedienbarkeit, Umfang, Qualität und Ansehen (je 1–5)
- **API**: *frei* (ohne Key), *Key* (gratis), *Abo* (kostenpflichtig), *auf Anfrage* oder *keine*. Der Link führt zur API-Dokumentation.
- **Python**: Wie gut sich die Quelle aus Python nutzen lässt (1–5), und womit
- Beispiel-Aufrufe der APIs stehen jeweils unter der Tabelle. `KEY` und `DEINE@MAIL` sind Platzhalter.

Die Daten stehen in [`sources.csv`](sources.csv). Diese Seite wird mit `python3 scripts/build.py` daraus erzeugt.

## Bereiche

- [LLMs & KI](#llms--ki) (19)
- [Lernen & Psychologie](#lernen--psychologie) (6)
- [Ernährung & Sport](#ernährung--sport) (12)
- [Suchmaschinen](#suchmaschinen) (12)
- [Browser-Helfer & Tools](#browser-helfer--tools) (4)
- [Zürich & Schweiz](#zürich--schweiz) (4)
- [Tech, IT & System Design](#tech-it--system-design) (18)
- [Psychologie (Grundlagen)](#psychologie-grundlagen) (12)
- [Entwicklungspsychologie](#entwicklungspsychologie) (5)
- [Denkfehler & Entscheiden](#denkfehler--entscheiden) (4)
- [Motivationspsychologie](#motivationspsychologie) (3)
- [Sportpsychologie](#sportpsychologie) (5)
- [Psychotraumatologie](#psychotraumatologie) (10)

## LLMs & KI

| | Quelle | Ø | API | Python | Hinweis |
|---|---|---|---|---|---|
| ⭐ | [ACL Anthology](https://aclanthology.org) | 4.5 | [frei](https://acl-anthology.readthedocs.io) | 4 · pip install acl-anthology | Alle NLP-Konferenzpapers (ACL, EMNLP, NAACL) |
| ⭐ | [arXiv](https://arxiv.org) | 4.3 | [frei](https://info.arxiv.org/help/api) | 5 · pip install arxiv | Fast alle KI-Preprints (cs.CL, cs.LG, cs.AI) |
| ⭐ | [Hugging Face Papers](https://huggingface.co/papers) | 3.8 | [frei](https://huggingface.co/docs/hub/api) | 4 · requests auf /api/daily_papers | Täglich kuratierte neue Papers |
|  | [dblp](https://dblp.org) | 4.5 | [frei](https://dblp.org/faq/How+to+use+the+dblp+search+API.html) | 4 · requests (JSON-API) | Bibliografie der Informatik |
|  | [Google DeepMind Research](https://deepmind.google/research/publications) | 4.3 | keine | 1 |  |
|  | [Hugging Face Hub](https://huggingface.co) | 4.3 | [frei](https://huggingface.co/docs/hub/api) | 5 · pip install huggingface_hub | Modelle und Datensätze |
|  | [NeurIPS Proceedings](https://proceedings.neurips.cc) | 4.3 | keine | 1 · Nur indirekt über dblp / Semantic Scholar |  |
|  | [PMLR (ICML u. a.)](https://proceedings.mlr.press) | 4.3 | keine | 1 · Nur indirekt über dblp / Semantic Scholar |  |
|  | [Connected Papers](https://www.connectedpapers.com) | 4.0 | keine | 1 | Grafik verwandter Papers; wenige Suchen gratis |
|  | [Kaggle](https://www.kaggle.com) | 4.0 | [Key](https://github.com/Kaggle/kaggle-api) | 4 · pip install kaggle (Key) | Datensätze und Wettbewerbe |
|  | [OpenReview](https://openreview.net) | 4.0 | [frei](https://docs.openreview.net) | 4 · pip install openreview-py | ICLR, NeurIPS u. a., inkl. Gutachten |
|  | [Stanford AI Index](https://hai.stanford.edu/ai-index) | 4.0 | keine | 1 | Jahresbericht zu KI-Trends |
|  | [Epoch AI Data](https://epoch.ai/data) | 3.8 | [frei](https://epoch.ai/data/ai-models-documentation) | 3 · pandas.read_csv (CSV-Download) | Daten zu KI-Modellen, Compute, Benchmarks (CC BY 4.0) |
|  | [JMLR](https://jmlr.org) | 3.8 | keine | 1 · Nur indirekt über dblp / Semantic Scholar |  |
|  | [Anthropic Research](https://www.anthropic.com/research) | 3.5 | keine | 1 |  |
|  | [Distill (Archiv)](https://distill.pub) | 3.5 | keine | 1 | Visuelle ML-Erklärungen (seit 2021 pausiert) |
|  | [OpenAI Research](https://openai.com/research) | 3.5 | keine | 1 |  |
|  | [OpenML](https://www.openml.org) | 3.3 | [frei](https://docs.openml.org) | 5 · pip install openml | Offene ML-Datensätze und Benchmarks |
|  | [Alignment Forum](https://www.alignmentforum.org) | 3.0 | frei | 3 · GraphQL (inoffiziell) | KI-Sicherheit; API inoffiziell |

<details><summary>API-Beispiele</summary>

- **ACL Anthology**: `Python: pip install acl-anthology (keine REST-API)`
- **arXiv**: `http://export.arxiv.org/api/query?search_query=all:llm&max_results=10`
- **Hugging Face Papers**: `https://huggingface.co/api/daily_papers`
- **dblp**: `https://dblp.org/search/publ/api?q=llm&format=json`
- **Hugging Face Hub**: `https://huggingface.co/api/models?search=llama`
- **Kaggle**: `CLI: pip install kaggle · kaggle datasets list -s nlp`
- **OpenReview**: `https://api2.openreview.net · Python: pip install openreview-py`
- **Epoch AI Data**: `CSV: https://epoch.ai/data/all_ai_models.csv`
- **OpenML**: `https://www.openml.org/api/v1/json/data/61`
- **Alignment Forum**: `GraphQL: https://www.alignmentforum.org/graphql`

</details>

## Lernen & Psychologie

| | Quelle | Ø | API | Python | Hinweis |
|---|---|---|---|---|---|
| ⭐ | [Education Endowment Foundation](https://educationendowmentfoundation.org.uk) | 3.8 | keine | 1 | Evidenzübersichten zu Lernmethoden |
| ⭐ | [ERIC](https://eric.ed.gov) | 3.8 | [frei](https://eric.ed.gov/?api) | 4 · requests (JSON-API) | Filter «Full text available» |
| ⭐ | [The Learning Scientists](https://www.learningscientists.org) | 3.5 | keine | 1 | Lernstrategien verständlich erklärt |
|  | PsycINFO | 4.3 | keine | 1 · Nur lizenziert | Fachdatenbank Psychologie |
|  | [PsyArXiv](https://psyarxiv.com) | 3.3 | [frei](https://developer.osf.io) | 4 · requests auf die OSF-API | Läuft über die OSF-API |
|  | [What Works Clearinghouse](https://ies.ed.gov/ncee/wwc) | 3.3 | keine | 2 · Nur Daten-Download | Daten als Download |

<details><summary>API-Beispiele</summary>

- **ERIC**: `https://api.ies.ed.gov/eric/?search=retrieval%20practice&format=json`
- **PsyArXiv**: `https://api.osf.io/v2/preprints/?filter[provider]=psyarxiv`

</details>

## Ernährung & Sport

| | Quelle | Ø | API | Python | Hinweis |
|---|---|---|---|---|---|
| ⭐ | [PubMed](https://pubmed.ncbi.nlm.nih.gov) | 4.5 | [frei](https://www.ncbi.nlm.nih.gov/books/NBK25501/) | 5 · pip install biopython (Bio.Entrez) | Filter «Free full text», «Review» |
| ⭐ | [Cochrane Library](https://www.cochranelibrary.com) | 4.0 | keine | 1 · Nur indirekt über PubMed | Abstracts gratis, Volltext teils |
| ⭐ | [JISSN](https://jissn.biomedcentral.com) | 3.5 | [Key](https://dev.springernature.com) | 3 · Springer Nature API (Key) | Positionspapiere zur Sporternährung |
|  | [PubMed Central (PMC)](https://pmc.ncbi.nlm.nih.gov) | 4.5 | [frei](https://pmc.ncbi.nlm.nih.gov/tools/developers/) | 5 · pip install biopython (Bio.Entrez, db=pmc) | Volltexte zu PubMed |
|  | [Europe PMC](https://europepmc.org) | 4.3 | [frei](https://europepmc.org/RestfulWebService) | 4 · requests (JSON-API) | Wie PMC plus Preprints |
|  | [EFSA](https://www.efsa.europa.eu) | 4.0 | keine | 1 | EU-Bewertungen zu Nährstoffen |
|  | [bioRxiv](https://www.biorxiv.org) | 3.8 | [frei](https://api.biorxiv.org) | 4 · requests auf api.biorxiv.org | Biologie-Preprints |
|  | [Frontiers](https://www.frontiersin.org) | 3.8 | keine | 2 · Nur indirekt über Crossref / OpenAlex | Metadaten über Crossref |
|  | SPORTDiscus | 3.8 | keine | 1 · Nur lizenziert |  |
|  | [medRxiv](https://www.medrxiv.org) | 3.5 | [frei](https://api.biorxiv.org) | 4 · requests auf api.biorxiv.org | Medizin-Preprints |
|  | [Sports Medicine – Open](https://sportsmedicine-open.springeropen.com) | 3.5 | [Key](https://dev.springernature.com) | 3 · Springer Nature API (Key) | Springer Nature OA API |
|  | [SportRxiv](https://sportrxiv.org) | 2.8 | keine | 1 | Keine dokumentierte API gefunden |

<details><summary>API-Beispiele</summary>

- **PubMed**: `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=glycogen+endurance&retmode=json`
- **JISSN**: `https://api.springernature.com/openaccess/json?q=creatine&api_key=KEY`
- **Europe PMC**: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=glycogen&format=json`
- **bioRxiv**: `https://api.biorxiv.org/details/biorxiv/2026-11-01/2026-11-30`
- **medRxiv**: `https://api.biorxiv.org/details/medrxiv/2026-11-01/2026-11-30`
- **Sports Medicine – Open**: `https://api.springernature.com/openaccess/json?q=sports&api_key=KEY`

</details>

## Suchmaschinen

| | Quelle | Ø | API | Python | Hinweis |
|---|---|---|---|---|---|
| ⭐ | [Semantic Scholar](https://www.semanticscholar.org) | 4.7 | [frei](https://api.semanticscholar.org/api-docs) | 5 · pip install semanticscholar | Key optional, für mehr Anfragen |
| ⭐ | [Google Scholar](https://scholar.google.com) | 4.3 | keine | 1 · Keine API; automatisierte Abfragen nicht vorgesehen | [PDF]-Links rechts beachten |
| ⭐ | [OpenAlex](https://openalex.org) | 4.0 | [Key](https://developers.openalex.org) | 5 · pip install pyalex (Key) | Key seit 13.02.2026 Pflicht; 1 $ Gratis-Nutzung pro Tag |
|  | [Consensus](https://consensus.app) | 4.0 | keine | 1 | Keine öffentliche Doku gefunden |
|  | [Elicit](https://elicit.com) | 4.0 | [Abo](https://docs.elicit.com) | 3 · requests (Pro-Abo nötig) | API nur mit Pro-Abo oder höher |
|  | [BASE](https://www.base-search.net) | 3.7 | [auf Anfrage](https://api.base-search.net) | 2 · Nur nach Freischaltung | Suche über Uni-Repositories |
|  | [CORE](https://core.ac.uk) | 3.7 | [Key](https://api.core.ac.uk/docs/v3) | 4 · requests (Key) | Grösste Sammlung von OA-Volltexten |
|  | [Crossref](https://www.crossref.org) | 3.7 | [frei](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) | 5 · pip install habanero | E-Mail mitschicken (polite pool) |
|  | [ResearchRabbit](https://www.researchrabbit.ai) | 3.7 | keine | 1 |  |
|  | [DOAJ](https://doaj.org) | 3.5 | [frei](https://doaj.org/api/docs) | 4 · requests (JSON-API) | Verzeichnis geprüfter OA-Journals |
|  | [OSF Preprints](https://osf.io/preprints) | 3.0 | [frei](https://developer.osf.io) | 4 · requests auf die OSF-API |  |
|  | [Zenodo](https://zenodo.org) | 3.0 | [frei](https://developers.zenodo.org) | 4 · requests (JSON-API) |  |

<details><summary>API-Beispiele</summary>

- **Semantic Scholar**: `https://api.semanticscholar.org/graph/v1/paper/search?query=retrieval+practice`
- **OpenAlex**: `https://api.openalex.org/works?search=working+memory&api_key=KEY`
- **Elicit**: `POST https://elicit.com/api/v2/search/papers`
- **CORE**: `https://api.core.ac.uk/v3/search/works?q=llm`
- **Crossref**: `https://api.crossref.org/works?query=sports+nutrition&mailto=DEINE@MAIL`
- **DOAJ**: `https://doaj.org/api/search/articles/nutrition`
- **OSF Preprints**: `https://api.osf.io/v2/preprints/`
- **Zenodo**: `https://zenodo.org/api/records?q=llm`

</details>

## Browser-Helfer & Tools

| | Quelle | Ø | API | Python | Hinweis |
|---|---|---|---|---|---|
| ⭐ | [Zotero](https://www.zotero.org) | 4.5 | [Key](https://www.zotero.org/support/dev/web_api/v3/start) | 5 · pip install pyzotero |  |
| ⭐ | [Unpaywall](https://unpaywall.org) | 4.3 | [frei](https://unpaywall.org/products/api) | 5 · requests (nur E-Mail nötig) | E-Mail mitschicken |
|  | [Lean Library](https://www.leanlibrary.com) | 3.3 | keine | 1 | Bibliothek «Zentralbibliothek Zürich PURA» wählen |
|  | [Open Access Button](https://openaccessbutton.org) | 1.5 | keine | 1 · Dienst eingestellt | Dienst eingestellt (18. November) |

<details><summary>API-Beispiele</summary>

- **Zotero**: `https://api.zotero.org/users/USER_ID/items`
- **Unpaywall**: `https://api.unpaywall.org/v2/10.1038/nature12373?email=DEINE@MAIL`

</details>

## Zürich & Schweiz

| | Quelle | Ø | API | Python | Hinweis |
|---|---|---|---|---|---|
| ⭐ | [ZB Zürich / SLSKey](https://www.zb.uzh.ch) | 4.3 | keine | 1 | Gratis; Freischaltung via kundenservice@zb.uzh.ch |
| ⭐ | [swisscovery UB/ZB](https://uzb.swisscovery.slsp.ch) | 4.0 | [frei](https://data.zb.uzh.ch/map/) | 3 · SRU-Schnittstelle (XML) per requests | SRU-Schnittstelle |
|  | [ETH Research Collection](https://www.research-collection.ethz.ch) | 3.5 | frei | 3 · OAI-PMH (pip install sickle) |  |
|  | [ZORA](https://www.zora.uzh.ch) | 3.3 | [frei](https://data.zb.uzh.ch/map/) | 2 · OAI-PMH, derzeit nur im UZH-Netz | Derzeit nur im UZH-Netz oder per VPN |

<details><summary>API-Beispiele</summary>

- **swisscovery UB/ZB**: `https://swisscovery.slsp.ch/view/sru/41SLSP_UZB?version=1.2&operation=searchRetrieve&query=alma.title=nutrition`
- **ZORA**: `OAI-PMH: https://www.zora.uzh.ch/server/oai`

</details>

## Tech, IT & System Design

| | Quelle | Ø | API | Python | Hinweis |
|---|---|---|---|---|---|
| ⭐ | [MDN Web Docs](https://developer.mozilla.org) | 4.8 | keine | 2 · Inhalte als GitHub-Repo (mdn/content) | Referenz für Webtechnologien |
| ⭐ | [ACM Digital Library](https://dl.acm.org) | 4.5 | keine | 2 · Nur indirekt über Crossref / OpenAlex | Seit 1.1.2026 komplett Open Access |
| ⭐ | [USENIX](https://www.usenix.org) | 4.0 | keine | 1 · Nur indirekt über dblp | Alle Konferenzpapers frei (OSDI, NSDI, ATC, Security, SREcon) |
|  | [Google SRE Books](https://sre.google/books) | 4.3 | keine | 1 | SRE-Bücher gratis online |
|  | [IEEE Xplore](https://ieeexplore.ieee.org) | 4.3 | [Key](https://developer.ieee.org/docs) | 4 · Offizielles Python-SDK (Key) | Metadaten frei, Volltext meist kostenpflichtig (über die ZB) |
|  | [IETF Datatracker / RFCs](https://datatracker.ietf.org) | 4.3 | [frei](https://datatracker.ietf.org/api/) | 4 · requests (JSON-API) | Alle Internet-Standards (RFCs) frei |
|  | [NVD (CVE-Datenbank)](https://nvd.nist.gov) | 4.3 | [frei](https://nvd.nist.gov/developers) | 4 · requests (JSON-API) | Sicherheitslücken; Key optional für mehr Anfragen |
|  | [Google Research](https://research.google/pubs) | 4.0 | keine | 1 | Publikationen von Google |
|  | [Martin Fowler](https://martinfowler.com) | 4.0 | keine | 1 | Softwarearchitektur und Design-Patterns |
|  | [Microsoft Research](https://www.microsoft.com/en-us/research/publications) | 4.0 | keine | 1 | Publikationen von Microsoft |
|  | [NIST CSRC](https://csrc.nist.gov) | 4.0 | keine | 1 | Sicherheitsstandards (SP-800-Reihe) gratis |
|  | [Stack Exchange](https://stackoverflow.com) | 4.0 | [frei](https://api.stackexchange.com/docs) | 4 · requests (JSON-API) | Key optional für mehr Anfragen |
|  | [AWS Builders' Library](https://aws.amazon.com/builders-library) | 3.8 | keine | 1 | Praxisartikel zu verteilten Systemen |
|  | [GitHub](https://github.com) | 3.8 | [frei](https://docs.github.com/rest) | 5 · pip install PyGithub | Token für höhere Limits |
|  | [OWASP](https://owasp.org) | 3.8 | keine | 1 | Web-Security: Top 10, Cheat Sheets |
|  | [Papers We Love](https://github.com/papers-we-love/papers-we-love) | 3.5 | [frei](https://docs.github.com/rest) | 3 · git clone / GitHub-API | Kuratierte klassische Informatik-Papers |
|  | [Hacker News](https://news.ycombinator.com) | 3.3 | [frei](https://github.com/HackerNews/API) | 4 · requests (JSON-API) | Tech-News und Diskussionen |
|  | [System Design Primer](https://github.com/donnemartin/system-design-primer) | 3.3 | keine | 3 · git clone | Einstieg in System Design |

<details><summary>API-Beispiele</summary>

- **IEEE Xplore**: `https://ieeexploreapi.ieee.org/api/v1/search/articles?querytext=distributed+systems&apikey=KEY`
- **IETF Datatracker / RFCs**: `https://datatracker.ietf.org/api/v1/doc/document/?name__contains=quic&format=json`
- **NVD (CVE-Datenbank)**: `https://services.nvd.nist.gov/rest/json/cves/2.0?keywordSearch=openssl`
- **Stack Exchange**: `https://api.stackexchange.com/2.3/search?intitle=kafka&site=stackoverflow`
- **GitHub**: `https://api.github.com/search/repositories?q=vector+database`
- **Hacker News**: `https://hacker-news.firebaseio.com/v0/topstories.json`

</details>

## Psychologie (Grundlagen)

| | Quelle | Ø | API | Python | Hinweis |
|---|---|---|---|---|---|
| ⭐ | [APA Dictionary of Psychology](https://dictionary.apa.org) | 4.8 | keine | 1 | Gratis-Fachwörterbuch (englisch) |
| ⭐ | [OpenStax Psychology 2e](https://openstax.org/details/books/psychology-2e) | 3.8 | keine | 1 | Gratis-Lehrbuch (CC BY) |
| ⭐ | [PubPsych (ZPID)](https://www.pubpsych.eu) | 3.7 | keine | 1 | Gratis-Suche inkl. PSYNDEX (deutschsprachige Psychologie) |
|  | [Dorsch Lexikon der Psychologie](https://dorsch.hogrefe.com) | 4.3 | keine | 1 | Deutschsprachiges Fachlexikon |
|  | [Frontiers in Psychology](https://www.frontiersin.org/journals/psychology) | 3.8 | keine | 2 · Nur indirekt über Crossref | Open Access; auch Sektion Sportpsychologie |
|  | [Noba Project](https://nobaproject.com) | 3.8 | keine | 1 | Gratis-Lehrmodule von Fachleuten |
|  | [Replication Database (FReD)](https://forrt-replications.shinyapps.io/fred_explorer) | 3.5 | keine | 3 · Daten als CSV über OSF | Welche Effekte sich replizieren liessen |
|  | [Collabra: Psychology](https://online.ucpress.edu/collabra) | 3.3 | keine | 2 · Nur indirekt über Crossref | Open-Access-Journal |
|  | [FORRT Replications & Reversals](https://forrt.org/reversals) | 3.3 | keine | 1 | Übersicht gescheiterter und umgekehrter Replikationen |
|  | [Open Test Archive](https://www.testarchiv.eu) | 3.3 | keine | 1 | Gratis-Fragebögen und Tests |
|  | [PsychArchives](https://psycharchives.org) | 3.0 | frei | 3 · OAI-PMH (pip install sickle) | Repository des ZPID: Preprints, Daten, Tests |
|  | [PsychOpen GOLD](https://www.psychopen.eu) | 3.0 | keine | 2 · Nur indirekt über Crossref | Open-Access-Journals des ZPID |

## Entwicklungspsychologie

| | Quelle | Ø | API | Python | Hinweis |
|---|---|---|---|---|---|
| ⭐ | [Harvard Center on the Developing Child](https://developingchild.harvard.edu) | 4.0 | keine | 1 | Gratis-Übersichten zur frühen Kindheit |
| ⭐ | [OpenStax Lifespan Development](https://openstax.org/details/books/lifespan-development) | 3.8 | keine | 1 | Gratis-Lehrbuch (2024) |
|  | [CHILDES / childes-db](https://childes.talkbank.org) | 3.8 | [frei](https://langcog.github.io/childes-db-website/) | 2 · Hauptsächlich R (childesr) | Daten zum Spracherwerb |
|  | [Deutsches Jugendinstitut (DJI)](https://www.dji.de) | 3.5 | keine | 1 | Studien zu Kindheit und Jugend (deutsch) |
|  | [SRCD](https://www.srcd.org) | 3.5 | keine | 1 | Fachgesellschaft; Policy-Briefs gratis |

<details><summary>API-Beispiele</summary>

- **CHILDES / childes-db**: `R: install.packages("childesr")`

</details>

## Denkfehler & Entscheiden

| | Quelle | Ø | API | Python | Hinweis |
|---|---|---|---|---|---|
| ⭐ | [Judgment and Decision Making](https://www.cambridge.org/jdm) | 3.5 | keine | 2 · Nur indirekt über Crossref | Vollständig Open Access |
| ⭐ | [The Decision Lab](https://thedecisionlab.com/biases) | 3.5 | keine | 1 | Verständliche Übersicht kognitiver Verzerrungen |
|  | [Wikipedia: List of cognitive biases](https://en.wikipedia.org/wiki/List_of_cognitive_biases) | 3.8 | [frei](https://www.mediawiki.org/wiki/API:Main_page) | 4 · requests auf die MediaWiki-API | Guter Startpunkt; Primärquellen prüfen |
|  | [Behavioural Insights Team](https://www.bi.team) | 3.5 | keine | 1 | Studien zur Verhaltensökonomie |

<details><summary>API-Beispiele</summary>

- **Wikipedia: List of cognitive biases**: `https://en.wikipedia.org/w/api.php?action=parse&page=List_of_cognitive_biases&format=json`

</details>

## Motivationspsychologie

| | Quelle | Ø | API | Python | Hinweis |
|---|---|---|---|---|---|
| ⭐ | [Center for Self-Determination Theory](https://selfdeterminationtheory.org) | 3.8 | keine | 1 | Viele Papers zur Selbstbestimmungstheorie als Gratis-PDF |
|  | [Motivation and Emotion](https://link.springer.com/journal/11031) | 3.5 | [Key](https://dev.springernature.com) | 3 · Springer Nature API (Key) | Teils Open Access |
|  | [Motivation Science (APA)](https://www.apa.org/pubs/journals/mot) | 3.3 | keine | 1 · Nur lizenziert | Über die ZB |

## Sportpsychologie

| | Quelle | Ø | API | Python | Hinweis |
|---|---|---|---|---|---|
| ⭐ | [SURF (BISp)](https://www.bisp-surf.de) | 3.7 | keine | 1 | Gratis-Sportliteraturdatenbank inkl. Sportpsychologie |
| ⭐ | [AASP](https://appliedsportpsych.org) | 3.5 | keine | 1 | Ressourcen zur angewandten Sportpsychologie |
|  | [Journal of Sport & Exercise Psychology](https://journals.humankinetics.com) | 3.8 | keine | 1 · Nur lizenziert | Über die ZB |
|  | [Sport, Exercise, and Performance Psychology (APA)](https://www.apa.org/pubs/journals/spy) | 3.3 | keine | 1 · Nur lizenziert | Über die ZB |
|  | [asp (Arbeitsgemeinschaft für Sportpsychologie)](https://www.asp-sportpsychologie.org) | 3.0 | keine | 1 | Deutschsprachige Fachgesellschaft |

## Psychotraumatologie

| | Quelle | Ø | API | Python | Hinweis |
|---|---|---|---|---|---|
| ⭐ | [European Journal of Psychotraumatology](https://www.tandfonline.com/journals/zept20) | 4.0 | keine | 2 · Nur indirekt über Crossref / PubMed | Vollständig Open Access (ESTSS) |
| ⭐ | [PTSDpubs](https://www.ptsd.va.gov/ptsdpubs/) | 4.0 | keine | 1 | Gratis-Literaturdatenbank zu Trauma und PTBS |
| ⭐ | [ISTSS Treatment Guidelines](https://istss.org) | 3.8 | keine | 1 | Internationale Behandlungsleitlinien |
|  | [NCTSN](https://www.nctsn.org) | 4.0 | keine | 1 | Trauma bei Kindern; gratis Material |
|  | [Journal of Traumatic Stress](https://onlinelibrary.wiley.com/journal/15736598) | 3.8 | keine | 2 · Nur indirekt über Crossref / PubMed | Teils Open Access, sonst über die ZB |
|  | [PTSD Repository](https://www.ptsd.va.gov/ptsdrepository/) | 3.8 | keine | 1 | Daten aus rund 600 RCTs zu PTBS-Therapien |
|  | [AWMF-Leitlinie PTBS](https://register.awmf.org) | 3.5 | keine | 1 | Deutschsprachige S3-Leitlinie |
|  | [Scand. J. of Trauma, Resuscitation & Emergency Med.](https://sjtrem.biomedcentral.com) | 3.5 | [Key](https://dev.springernature.com) | 3 · Springer Nature API (Key) | Medizinische Traumatologie (Unfallmedizin), Open Access |
|  | [World Journal of Emergency Surgery](https://wjes.biomedcentral.com) | 3.5 | [Key](https://dev.springernature.com) | 3 · Springer Nature API (Key) | Medizinische Traumatologie (Unfallmedizin), Open Access |
|  | [DeGPT](https://www.degpt.de) | 3.0 | keine | 1 | Deutschsprachige Fachgesellschaft |
