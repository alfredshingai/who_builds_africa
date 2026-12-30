# Changelog

All notable changes - follow Keep a Changelog + SemVer for schema, CalVer for data releases.

## [Unreleased]
### Added
- UI: country zoom-in on every selection path (map click, dropdown, labels, Countries view, Analytics chart, `#country=` deep links) via a shared `zoomToCountry()`, with persistent selected-country outline, on-map country/filter chips, "Copy link" sharing, and country fallback for "Zoom to results"/no-coords projects. DOM country-name labels (toggleable, persisted; no tiles/glyphs added). Floating collapsible legend, paginated sidebar results (50 + "Show more"), and list↔map hover sync — patterns adapted from the OpenAerialMap browser (paginated sidebar, shared hover state, filter bar over map, item detail panel).
### Changed
- UI: compact sticky header (downloads moved to the sidebar Downloads card); project details are a slide-over panel on desktop (bottom sheet retained on mobile) with sticky Prev/Next, Zoom, and Copy-link toolbar and a metadata table; search is debounced and matches country names; Organizations view links show project names; Analytics charts labelled dataset-wide (they ignore Map filters).

## [v0.9.30] - 2026-12-30
### Added
- Data: 439 to 452 projects (+13) from the Morocco review: Noor Midelt I Solar Project, Khalladi Wind Farm, Tarfaya Wind Farm, Jbel Lahdid Wind Farm, Taza Wind Farm, Agadir Desalination Plant, Casablanca Desalination Plant, Dakhla Atlantic Port, Kenitra-Marrakech High-Speed Rail Extension, Jerada Coal-Fired Power Plant, Ain Beni Mathar Integrated Solar Combined Cycle Power Plant, Mohammed VI Tangier Tech City and Rabat Desalination Plant. Added 44 organisations, 19 sources, 97 claims, 15 contracts, 87 participation records, 25 financing records, 24 events, 13 locations, 28 dates, 22 aliases, 44 organisation-country links, 6 organisation relations and 13 history rows; conflicting areas, capacities, costs, dates, lenders and statuses are retained in separate claims and notes. Validate and duplicate checks: 0 errors, 8 advisory similarity warnings; four reviewed distinct-project pairs added to the duplicate allowlist.
- Country review: Morocco completed (20 projects) under `COUNTRY_ROADMAP.md`; next up Tanzania.
- App: banner 452 REAL PROJECTS; fetches `/data/releases/v0.9.30/...`
- Docs/API: current release links and row counts updated to v0.9.30; sitemap updated.
- Releases: v0.9.30 snapshot (452 projects, 763 organisations, 723 sources, 1,648 claims).

## [v0.9.29] - 2026-12-30
### Added
- Data: 426 to 439 projects (+13) from the Egypt review: Grand Egyptian Museum, Ras El Hekma, New Suez Canal expansion, Zohr gas field, Kom Ombo Solar PV, Abydos Solar PV, Ras Ghareb Wind Farm, Bahr El Baqar Wastewater Treatment Plant, Egyptian Refining Company (ERC) Mostorod Refinery, Cairo Metro Line 3, New Delta Project, Gulf of Suez 1 Wind Farm and Ain Sokhna Port Expansion. Added 35 organisations, 37 sources, 133 claims, 17 contracts, 66 participation records, 17 financing records, 21 events, 13 locations, 28 dates, 21 aliases, 35 organisation-country links, 5 organisation relations and 13 history rows; conflicting costs, capacities, dates, lenders and statuses are retained in separate claims and notes. Validate and duplicate checks: 0 errors, 5 advisory similarity warnings (pre-existing Uganda pairs).
- Country review: Egypt completed (20 projects) under `COUNTRY_ROADMAP.md`; next up Morocco.
- App: banner 439 REAL PROJECTS; fetches `/data/releases/v0.9.29/...`
- Docs/API: current release links and row counts updated to v0.9.29; sitemap updated.
- Releases: v0.9.29 snapshot (439 projects, 719 organisations, 704 sources, 1,551 claims).

## [v0.9.28] - 2026-12-24
### Added
- Data: 413 to 426 projects (+13) from the Uganda review: Achwa 1 Hydropower Project, Achwa 2 Hydropower Project, Entebbe International Airport Upgrade and Expansion (Phase 1), Kabalega International Airport, Kampala Flyover Construction and Road Upgrading Project, Busega–Mpigi Expressway, Katosi Drinking Water Treatment Plant, Kabulasoke Solar Power Plant, Uganda Refinery Project (Kabaale), Kampala–Jinja Expressway, Muzizi Hydropower Project, Nalubaale–Kiira Hydropower Rehabilitation and Hoima–Kaiso–Tonya Road. Added 19 organisations, 28 sources, 117 claims, 11 contracts, 47 participation records, 12 financing records, 23 events, 13 locations, 30 dates, 12 aliases, 13 organisation-country links, 1 organisation relation and 13 history rows; conflicting costs, capacities, dates, lenders and statuses are retained in separate claims and notes. Validate and duplicate checks: 0 errors, 5 advisory similarity warnings; two reviewed distinct-project pairs added to the duplicate allowlist.
- Country review: Uganda completed (21 projects) under `COUNTRY_ROADMAP.md`; next up Egypt.
- App: banner 426 REAL PROJECTS; fetches `/data/releases/v0.9.28/...`
- Docs/API: current release links and row counts updated to v0.9.28; sitemap updated.
- Releases: v0.9.28 snapshot (426 projects, 684 organisations, 667 sources, 1,418 claims).

## [v0.9.27] - 2026-12-24
### Added
- Data: 400 to 413 projects (+13) from the Senegal review: Port of Ndayane, Dakar Container Terminal Modernisation, Dakar BRT, Mbour–Fatick–Kaolack Toll Highway, Sangomar Phase 1, Réseau Gazier du Sénégal Segment Nord, Gandon 250 MW Solar Power Plant, Sambangalou Hydropower Project, Malicounda Power Plant, KMS 3 Water Supply, Bokhol Solar Power Plant, Foundiougne Toll Bridge and Dakar Arena. Added 31 organisations, 29 sources, 122 claims, 16 contracts, 63 participation records, 19 financing records, 30 events, 13 locations, 31 dates, 17 aliases, 25 organisation-country links, 4 organisation relations and 13 history rows; conflicting costs, capacities, dates, contractors, procurement and statuses are retained in separate claims and notes. Validate and duplicate checks: 0 errors, 0 warnings.
- Country review: Senegal completed (21 projects) under `COUNTRY_ROADMAP.md`; next up Uganda.
- App: banner 413 REAL PROJECTS; fetches `/data/releases/v0.9.27/...`
- Docs/API: current release links and row counts updated to v0.9.27; sitemap updated.
- Releases: v0.9.27 snapshot (413 projects, 665 organisations, 639 sources, 1,301 claims).

## [v0.9.26] - 2026-12-23
### Added
- Data: 387 to 400 projects (+13) from the Rwanda review: Nyabarongo II Hydropower Project, Huye–Kibeho–Munini Road Upgrading Project, Kigali Urban Road Expansion Project, Sonatubes–Gahanga–Akagera Road Upgrading Project, China-aided 200 Borehole Project, Kayonza–Rusumo Road Rehabilitation and Widening Project, Base–Butaro–Kidaho Road Upgrading Project, Amahoro National Stadium Renovation and Expansion, Kigali Logistics Platform, Agahozo-Shalom 8.5 MW Solar Power Plant, Shema Power Lake Kivu Methane Gas Plant, Kigali Bulk Water Supply Project and Butaro Cancer Center of Excellence. Added 18 organisations, 25 sources, 59 claims, 13 contracts, 46 participation records, 8 financing records, 21 events, 13 locations, 30 dates, 12 aliases, 12 organisation-country links, 2 organisation relations and 13 history rows; conflicting costs, capacities, dates and statuses are retained in separate claims and notes. Validate and duplicate checks: 0 errors, 0 warnings after allowlisting reviewed distinct-road pairs.
- Country review: Rwanda completed (21 projects) under `COUNTRY_ROADMAP.md`; next up Senegal.
- App: banner 400 REAL PROJECTS; fetches `/data/releases/v0.9.26/...`
- Docs/API: current release links and row counts updated to v0.9.26; sitemap updated.
- Releases: v0.9.26 snapshot (400 projects, 634 organisations, 610 sources, 1,179 claims).

## [v0.9.25] - 2026-12-23
### Added
- Data: 370 to 387 projects (+17) from the Nigeria review: Lagos–Calabar Coastal Highway, Abuja Light Rail Phase 1, Lagos Rail Mass Transit Red Line, Eastern Railway Rehabilitation and Reconstruction, Kaduna–Kano Railway Modernization, Ibadan–Kaduna Railway, Lagos–Calabar Coastal Railway, Mambilla Hydropower Project, Gurara II Hydropower Project, Kashimbila Hydropower Project, Kano Solar Project, Kainji Hydropower Rehabilitation, Nigeria LNG Train 7, Egina FPSO Development, Bonny Deep Sea Port, Nigeria Four Airport Terminal Expansion and Lagos–Ibadan Expressway Reconstruction. Added 27 organisations, 31 sources, 84 claims, 19 contracts, 28 participation records, 11 financing records, 27 events, 20 locations, 38 dates and 17 history rows; conflicting lengths, capacities, dates and statuses are retained in separate claims and notes. Validate and duplicate checks: 0 errors, 0 warnings after allowlisting reviewed similar project pairs.
- Country review: Nigeria completed (26 projects) under `COUNTRY_ROADMAP.md`; next up Rwanda.
- App: banner 387 REAL PROJECTS; fetches `/data/releases/v0.9.25/...`
- Docs/API: current release links and row counts updated to v0.9.25; sitemap updated.
- Releases: v0.9.25 snapshot (387 projects, 616 organisations, 585 sources, 1,120 claims).

## [v0.9.24] - 2026-12-22
### Added
- Data: 344 to 370 projects (+26) from the Ethiopia review: Assela Wind Farm, Aysha II Wind Power Plant, Tekeze Hydropower Project, Gilgel Gibe II Hydropower Project, Genale Dawa III Hydropower Plant, Reppie Waste-to-Energy Plant, Addis Ababa–Adama Expressway, Qality Ring Road Interchange and Bulbula–Qilinto Road, Meskel Square–Bole International Airport Road Upgrade, Dire Dawa–Dewele Road, Modjo–Hawassa Highway Lot 4 (Arsi Negele–Hawassa), Addis Ababa Power Network Rehabilitation and Upgrading Project, Genale Dawa III–Yirga Alem–Wolayita Sodo–Hawassa Transmission Project, Addis Ababa River Bank Green Development Project, Adama, Jimma, Bahir Dar, Kombolcha, Mekelle, Semera, Debre Berhan, Dire Dawa, Bole Lemi II, Kilinto and Arerti industrial parks, and Arerti Ceramic Manufacturing Plant. Added 35 organisations, 33 sources, 135 claims, 27 contracts, 83 participation records, 21 financing records, 43 events, 33 locations, 54 dates, 46 aliases and 26 history rows; conflicting source values, dates and stages are retained in separate claims and notes. Validate and duplicate checks: 0 errors, 0 warnings after allowlisting distinct Ethiopian industrial parks and separate energy projects.
- Country review: Ethiopia completed (36 projects) under `COUNTRY_ROADMAP.md`; next up Nigeria.
- App: banner 370 REAL PROJECTS; fetches `/data/releases/v0.9.24/...`
- Docs/API: current release links and row counts updated to v0.9.24; sitemap updated.
- Releases: v0.9.24 snapshot (370 projects, 589 organisations, 554 sources, 1,036 claims).

## [v0.9.23] - 2026-12-21
### Added
- Data: 334 to 344 projects (+10) with page-read verbatim claims: Mombasa Port Area Road Development Project (Dongo Kundu Bypass), Nairobi–Naivasha Standard Gauge Railway (SGR Phase 2A), Olkaria I Additional Unit 6 Geothermal Power Plant, Kipeto Wind Farm, Sosian Menengai 35MW Geothermal Power Plant, Quantum Menengai 35MW Geothermal Power Plant, Orpower 22 Menengai III 35MW Geothermal Power Plant, Kenya Defence Forces Residential Accommodation PPP, Galana-Kulalu (Nafaka) Food Security Project and Lamu Water Desalination Plant. Added 23 organisations, 10 sources, 76 claims, 7 contracts, 31 participation records, 8 financing records, 28 events, 10 locations, 18 dates, 9 aliases and 10 history rows; conflicting source values, dates and stages are retained in distinct claims and notes. Validate and duplicate checks: 0 errors, 0 warnings after allowlisting separate railway phases and geothermal plants plus the distinct Olkaria unit record.
- Country review: Kenya completed (25 projects) under `COUNTRY_ROADMAP.md`; next up Ethiopia.
- App: banner 344 REAL PROJECTS; fetches `/data/releases/v0.9.23/...`
- Docs/API: current release links and row counts updated to v0.9.23; sitemap updated.
- Releases: v0.9.23 snapshot (344 projects, 554 organisations, 521 sources, 901 claims).

## [v0.9.22] - 2026-12-20
### Added
- Data: 324 to 334 projects (+10) with page-read verbatim claims: Redstone CSP IPP, Eskom Battery Energy Storage System Project, Platreef Mine, Gibela PRASA X’Trapolis Mega rolling-stock programme, Gamsberg Phase II Expansion, Noupoort Wind Farm, DCT Pier 2 Partnership, Msikaba Bridge, Mtentu Bridge and Komati Just Energy Transition Project. Added 19 organisations, 11 organisation-country links, 34 sources, 97 claims, 7 contracts, 28 participation records, 3 financing records, 17 events, 10 locations, 20 dates and 12 history rows; conflicting source values, dates and ownership wording are retained in distinct claims and notes. Validate and duplicate checks: 0 errors, 0 warnings after allowlisting the distinct Eskom BESS programme and Komati JET project as a reviewed similar-name pair.
- App: banner 334 REAL PROJECTS; fetches `/data/releases/v0.9.22/...`
- Docs/API: current release links and row counts updated to v0.9.22; sitemap updated.
- Releases: v0.9.22 snapshot (334 projects, 531 organisations, 511 sources, 825 claims).
### Fixed
- Data integrity: corrected Alstom (`wba_org_01HREAL125`) headquarters country from Türkiye to France using `wba_clm_01HREAL857`, and replaced malformed organisation notes with a source-backed description.

## [v0.9.21] - 2026-12-16
### Added
- Data: 308 to 324 projects (+16) with exact-quote verified Zimbabwe entries: PPC Harare cement, Huaxin Mount Hampden grinding, Kamativi Phase II, Sabi Star flotation, Dinson Manhize steel and 50MW power, Zhongxin chrome smelter, Zimplats smelter and solar, Arcadia and Bikita lithium sulphate, Mapanzure solar, PowerChina mini-grids, Insukamini–Lupane line, National Defence College, and China-aided boreholes. Added 24 organisations, 18 sources, 49 claims, 7 contracts, 30 participation records, 3 financing records, 18 events, 16 locations, 35 dates and 16 history rows; Arcadia/Bikita allowlisted as separate plants. Validate and duplicate checks: 0 errors, 0 warnings.
- Firecrawl: added the public `scripts/firecrawl_ingest.py` source-intake tool, exact-quote verification against Firecrawl-captured markdown, offline `--self-test`, `docs/FIRECRAWL.md`, raw evidence policy, and the public write-up “Verifying infrastructure claims with Firecrawl”.
- App: banner 324 REAL PROJECTS; fetches `/data/releases/v0.9.21/...`
- Releases: v0.9.21 snapshot (324 projects, 512 organisations, 477 sources, 728 claims).
### Fixed
- Data integrity: removed the unsupported Zhongxin event `wba_evt_01HREAL319`; kept 22 single-source claims `uncorroborated`; annotated events dated by article publication rather than an explicit event date.

## [v0.9.20] - 2026-12-05
### Added
- Data: 300 to 308 projects (+8), all with page-read verbatim claims: AUCC Addis Ababa, Kigali Convention Centre, Equiano Nigeria landing, Ethiopia–Kenya Eastern Electricity Highway, MADIBA vaccine facility, Nyarugenge District Hospital Phase 1, UGHE Butaro campus, Tatu City infrastructure. Added 18 organisations, 19 sources, 36 claims, 7 contracts, 35 participation records, 8 financing records, 12 events and 19 dates; all 54 countries retain at least five projects. Validate/duplicate checks: 0 errors, 0 warnings.
- App: banner 308 REAL PROJECTS, fetches `/data/releases/v0.9.20/...`
- Releases: v0.9.20 snapshot (308 projects, 488 organisations, 459 sources, 679 claims).
### Changed
- UI: flat self-hosted Natural Earth country map with hover name/project-count tooltips, click-to-filter shading, green project markers/corridors, and no external tile requests; added `scripts/build_countries_geojson.py` and refreshed `data/geo/africa_countries.geojson`.
### Fixed
- Data integrity: repaired 113 legacy country-only project rows whose summaries had shifted into `geom_wkt`, leaving summaries blank and dates in `notes`; restored `summary`, cleared `geom_wkt`/`notes`, and restored `updated_at`.
- Map: country-centroid hollow dots now use separate hover and click popups; hover tracks the dot under the cursor so `mouseleave` no longer dereferences an undefined feature; multi-project click lists parse MapLibre's serialized `project_ids`, persist, and links close them; single-project clicks clear the hover popup before opening details.

## [v0.9.19] - 2026-10-20
### Fixed
- Data integrity: merged the duplicate STP airport record `wba_prj_01HREAL194` into `wba_prj_01HREAL094`, retaining both concession and runway-extension contracts, claims, event, location and participation; removed one duplicate claim and three duplicate source URLs (Orascom, Shabait, CLBrief).
- Data integrity: merged 16 duplicate organisation rows into canonical IDs, including Sinohydro, China Gezhouba, Arab Contractors, CSCEC, AFD, SGTM, China Jiangsu/Jiangxi, Governments of Guinea and São Tomé, CREC, Daewoo and Mitsubishi Hitachi; repaired 15 dangling organisation references left by earlier deletions.
- Data integrity: renumbered duplicate primary keys for one claim, three contracts, one date and two history rows, and updated every dependent reference; fixed the multi-contractor Dapilon-Santou contract and allowed legacy free-text financing institutions in the integrity check.
- Tooling: added `scripts/check_duplicates.py` for duplicate names/aliases, near-duplicate projects, duplicate organisations/URLs/claims/roles, primary keys and foreign keys, with reviewed pairs in `data/curated/duplicate_allowlist.csv`; `validate.py --all` now runs the check. Validate/build OK: 0 errors, 0 warnings.
### Added
- Data: STP Contador Hydropower Plant Rehabilitation and Expansion, 4 MW run-of-river plant at Ponta Figo, World Bank Power Sector Recovery Project, China Energy Engineering Guangxi general contractor awarded 2024; added to keep São Tomé and Príncipe at five projects after the duplicate merge.
- App: banner 300 REAL PROJECTS, fetches `/data/releases/v0.9.19/data.json`, corrected country count to 54
- Releases: v0.9.19 snapshot (300 projects, 470 organisations, 440 sources, 643 claims); ship `footprints.sqlite` again (release binaries were caught by the global `*.sqlite` ignore).

## [v0.9.18] - 2026-10-15
### Added
- Data: 295 to 300 verified (+5), bringing every one of the 54 countries to at least five projects. GNB Contuboel 106 kWp solar mini-grid by SOLAR23 for FRES, commissioned Mar 2017 with OFID/EU grants and 440 planned connections; STP 60-home public housing in Lobata and Cantagalo by Anhui Sijian, US$4m, completed 2021; GIN 125 km Santou-Dapilon bauxite railway by CR14 and CR18 for SMB-Winning, about US$1.2bn, inaugurated 18 Jun 2021; GNQ Sipopo International Conference Center by CSCEC, 30,000 m2, ready for the 2011 AU Summit; SSD Juba International Airport Phase 1 by CHEC, about US$160m with Chinese loan, runway extended to 3,100 m and handed over Mar 2017. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 300 REAL PROJECTS, fetches /data/releases/v0.9.18/data.json
- Releases: v0.9.18 snapshot (300 features)

## [v0.9.17] - 2026-10-15
### Fixed
- Data: 298 to 295 after removing three duplicate records introduced in v0.9.16. GIN Souapiti duplicated existing `wba_prj_01HREAL121`; GNQ Djibloho duplicated `wba_prj_01HREAL177`; SSD Freedom Bridge duplicated `wba_prj_01HREAL175`. Retained CPV National Stadium, LBY Misrata 650 MW and MRT Sino-Mauritanian Friendship Overpass. Removed associated claims, sources, contracts, participation, events, locations and history rows; validate OK 0 errors.
- App: banner 295 REAL PROJECTS, fetches /data/releases/v0.9.17/data.json
- Releases: v0.9.17 corrected snapshot (295 features)

## [v0.9.16] - 2026-10-15
### Added
- Data: 292 to 298 verified (+6). CPV National Stadium in Praia by TIEC, about US$50m Chinese grants and interest-free loans, completed 2013 and handed over 22 Nov 2013; GIN Souapiti 450 MW hydropower on the Konkouré by PowerChina with China Exim, built from 2016 and fully completed Apr 2022; LBY Misrata 650 MW simple-cycle plant with Siemens SGT5-2000E turbines for GECOL, commissioned 2022 under 2017 contracts; GNQ Djibloho 120 MW hydropower and regulating reservoir by PowerChina with China Exim, supplying about 90% of mainland demand, reservoir completed 1 Dec 2018; MRT Nouakchott Sino-Mauritanian Friendship Overpass, 274.08 m by CRBC, CNY 220m Chinese grant, inaugurated 15 May 2025; SSD Freedom Bridge over the Nile at Juba, 560 m arched steel bridge by Dai Nippon with CTI Engineering and JICA grant aid, opened 19 May 2022. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 298 REAL PROJECTS, fetches /data/releases/v0.9.16/data.json
- Releases: v0.9.16 snapshot (298 features)

## [v0.9.15] - 2026-10-15
### Added
- Data: 286 to 292 verified (+6). BDI Bujumbura Port improvement, container terminal and ship repair facilities under JICA grant aid, begun 2019 and completed 9 Oct 2024; COM Boingoma Port on Moheli by CCCC, about US$149m with 85% China Exim loan, handed over two years after the March 2015 contract; LBR Roberts International Airport terminal by CHEC with China Exim financing, dedicated 25 Jul 2019 and given final acceptance in 2021; SDN Upper Atbara and Setit dam complex, 320 MW by Sinohydro Bureau 5 with CTG/CWE funding of about US$1.9bn, completion announced Jul 2019; SLE Freetown International Airport terminal by Summa (Turkey), US$270m 25-year BOT, opened 3 Mar 2023; TUN Rades C 450 MW combined cycle by a Mitsubishi Power-led consortium with Sumitomo for STEG, about JPY 38bn JICA ODA, operating 6 Sep 2022. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 292 REAL PROJECTS, fetches /data/releases/v0.9.15/data.json
- Releases: v0.9.15 snapshot (292 features)

## [v0.9.14] - 2026-10-15
### Added
- Data: 280 to 286 verified (+6). LSO Ha Mpiti-Sehlabathebe road, 91 km gravel-to-asphalt upgrade by Qinjian Group (CNQC) with China Exim concessional loan (RMB 700m) and Government of Lesotho, construction Jan 2019 to March 2024; BWA Mmamashia water treatment plant expansion by Khato Civils (South Africa) in JV with South Zambezi, combined output 284 ML/d, P1.3bn, commissioned 22 Oct 2024; COG Maya-Maya airport terminal modules 1-2 by Weitec (China), 44,500 m2, over 86bn FCFA with China Exim loan, second module inaugurated 5 Feb 2014; TCD Noor Chad 50 MW solar with 5 MWh BESS at Djermaya by Global South Utilities (Abu Dhabi), 20-year operating contract, inaugurated 27 Sep 2025; SWZ King Mswati III International Airport built by Stefanutti Stocks (South Africa) with Inyatsi JV, 3.6 km runway, about US$150m, opened 7 Mar 2014; MUS Arsenal 14 MWp solar by GreenYellow (France) after CEB 2021 tender, 22.5 GWh/yr, MUR 350m MCB debt, inaugurated 8 Feb 2024. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 286 REAL PROJECTS, fetches /data/releases/v0.9.14/data.json
- Releases: v0.9.14 snapshot (286 features)

## [v0.9.13] - 2026-10-15
### Added
- Data: 274 to 280 verified (+6). ZAF Ingula Pumped Storage Scheme, 1,332 MW (4x333 MW) by CMI-JV civil works (R15bn) with Voith EUR 140m electro-mechanical equipment for owner-operator Eskom, all units commercial 2016-2017; GAB Libreville airport bypass road, 6 km 2x2/2x3 lanes built by AFCONS of India, commissioned 29 Aug 2024; GMB Bertil Harding Highway phases 1-2, 22 km dual carriageway by Arezki Group, US$96m from IsDB/Kuwait Fund/BADEA, commissioned 22 Feb 2025 with US$40m IsDB Phase 3 loan; CAF Danzi Solar Park, 25 MWp with storage by Shanxi Construction under World Bank IDA grant, 37bn CFA, inaugurated 17 Nov 2023; DJI Red Sea Power Ghoubet wind farm, 60 MW with 17 Siemens 3.4 MW turbines, AFC 51% with FMO/CIO 19.5% each, CFM US$25m of US$122m, inaugurated Sep 2023; SYC Ile de Romainville Solar Park, 5 MWp with 3.3 MWh storage by Masdar with PUC, ADFD AED 31.2m allocation, inaugurated 12 Dec 2022. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 280 REAL PROJECTS, fetches /data/releases/v0.9.13/data.json
- Releases: v0.9.13 snapshot (280 features)

## [v0.9.12] - 2026-10-15
### Added
- Data: 268 to 274 verified (+6). NER SORAZ Zinder oil refinery, 20,000 b/d, CNPC 60% and Niger 40%, US$1bn build under the 2008 Agadem agreement, commissioned Dec 2011; BFA Perkoa zinc mine, Trevali (Canada) 90% via Nantou Mining after buying out Glencore (US$400m deal with Rosh Pinah), submerged 16 Apr 2022 and now in care-and-maintenance with judicial liquidation; AGO Cabinda oil refinery, Phase 1 30,000 b/d by Gemcorp (UK) 90% with Sonangol 10% carried, more than US$470m, supplying fuel from 2026 with 60,000 b/d Phase 2 at ~US$700m; MDG Antananarivo-Toamasina expressway (AR1), 250 km toll highway, Phase 1 80 km by Samcrete (Egypt) with 50 km earthworks done Jun 2025 and first 8 km inaugurated; MWI Golomoti solar 20 MWac plus 5 MW/10 MWh battery storage at Dedza by JCM Power with InfraCo Africa 25% equity and GBP 2.1m UK batteries grant, inaugurated Jun 2022; DZA Western Mining Railway, 950 km Bechar-Tindouf-Gara Djebilet heavy-haul line, 575 km built by CRCC with Cosider in 24 months, inaugurated 1 Feb 2026. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 274 REAL PROJECTS, fetches /data/releases/v0.9.12/data.json
- Releases: v0.9.12 snapshot (274 features)

## [v0.9.11] - 2026-10-15
### Added
- Data: 262 to 268 verified (+6). TGO Plateforme Industrielle d'Adetikope (PIA), 400 ha industrial platform 15 km north of Lome developed by ARISE IIP (JV of Africa Finance Corporation and Olam), about 130bn CFA (EUR 200m), Phase 1 launched 6 Jun 2021; CIV Soubre Hydroelectric Power Station, 275 MW dam at Naoua Falls on the Sassandra River by Sinohydro (PowerChina), about US$572m with 85% from China Eximbank, inaugurated 2 Nov 2017; MLI Fekola Gold Mine, B2Gold (Canada) 80% and State of Mali 20%, US$570m Papillon acquisition and US$521m build with Lycopodium engineering, first pour Oct 2017 and commercial production 30 Nov 2017; ZMB Sentinel Copper Mine at Kalumbila, 100% First Quantum Minerals (Canada) via Kalumbila Minerals, about US$2.1-2.3bn, first production Aug 2015 and commercial production Nov 2016; CMR Lom Pangar Hydropower Project, US$494m regulating dam by China Water and Electric Group (2012-2017, funded by World Bank/AFD/AfDB/BDEAC/EIB) plus 30 MW powerhouse by CAMCE (first unit May 2023, handed over 17 Sep 2024); RWA KivuWatt Methane-to-Power Plant, 25 MW Lake Kivu methane plant at Kibuye by Wartsila EPC (2011) for owner ContourGlobal (USA) under a 2009 concession for 100 MW, operational Dec 2015 and inaugurated 16 May 2016. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 268 REAL PROJECTS, fetches /data/releases/v0.9.11/data.json
- Releases: v0.9.11 snapshot (268 features)

## [v0.9.10] - 2026-10-14
### Added
- Data: 256 to 262 verified (+6). COD Kamoa-Kakula Copper Complex, world's third-largest copper operation, indirect 39.6% each held by Ivanhoe Mines (Canada) and Zijin Mining (China), Crystal River 0.8% and the DRC government 20%; the Phase 3 concentrator completed Jun 2024 lifts capacity to about 600,000 t/yr and the on-site smelter, billed as Africa's largest and greenest, completed construction in Q1 2025; MOZ Temane Thermal Power Plant (CTT), a 450 MW gas-fired combined cycle plant budgeted at US$650m, 85% Mozambique Power Invest (60.8% Globeleq UK, 15.2% EleQtra, 24% EDM) and 15% Sasol, financial close Dec 2021 with a 25-year tolling agreement and construction from Mar 2022; ERI Bisha copper-zinc mine, Zijin Mining 55% and ENAMCO 45%, the largest producing zinc operation in Eritrea at 2.9 million tonnes of ore per year, gold since Feb 2011; NAM Hyphen green hydrogen and ammonia project, more than US$10bn under a 40-year concession, developer Hyphen Hydrogen Energy with controlling shareholder ENERTRAG (Germany), preferred bidder 2021, AfDB/SEFA US$10m pre-investment loan approved Dec 2025; BEN Forsun 25 MWp solar photovoltaic plant at Illoulofin (Pobe) expanding the site to 75 MW, built by the French consortium Groupement RMT GmbH-EES Clemessy with about XOF 16bn (US$25.8m) from AFD and the EU, works launched 12 Nov 2024; SOM Burao-Berbera road rehabilitation, 62 km and four bridges then 69 km Sheikh-Berbera completed Mar 2025, by China's Chongqing Overseas Construction Corporation (COCC) and local firms under a US$8m Somaliland Development Fund contract backed by the UK, Denmark, the Netherlands and Norway. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 262 REAL PROJECTS, fetches /data/releases/v0.9.10/data.json
- Releases: v0.9.10 snapshot (262 features)

## [v0.9.9] - 2026-10-14
### Added
- Data: 250 to 256 verified (+6). SYC Port Victoria Wind Farm, Seychelles' first large-scale renewable project, 6 MW (eight 750 kW Unison turbines) across Romainville Island and Ile du Port, developed and delivered by Masdar with a US$28m grant from the Abu Dhabi Fund for Development, inaugurated 17 Jun 2013; SDN Al-Khair (2) oil berth at Port Sudan by Indian contractor Tridel Technologies for the Sudan Sea Ports Corporation, US$57m foreign-currency component plus SDG 50bn local, lifting the terminal tanker limit to 150,000 dwt over an 18-month build; LBR Mano River Union Road Phase III, 61.5 km Kelipo to Putuken to John Davis Town paved by China Railway Seventh Group (CRSG), US$48,995,608 financed by the African Development Bank, signed 1 May 2026; GNB Alto Bandim fishing port Phase 2 in Bissau by China Railway Guangzhou Engineering Bureau Group under a RMB159m Chinese grant (about US$26m), handed over 19 May 2023; COM Moheli Island Road, 18 km Vanani to Nioumachoua by China Geo-Engineering Corporation, China-aided, completed Jun 2024; STP Fernao Dias deepwater port 30-year concession to the Ghanaian-led Safebond consortium (about US$450-500m) covering Ana Chaves, Fernao Dias and Santo Antonio ports, suspended Jan 2023 and rescinded Oct 2023. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 256 REAL PROJECTS, fetches /data/releases/v0.9.9/data.json
- Releases: v0.9.9 snapshot (256 features)

## [v0.9.8] - 2026-10-14
### Added
- Data: 242 to 250 verified (+8). GIN Simandou iron ore mine, Simfer blocks 3 and 4 co-developed by Rio Tinto Simfer (53%), Winning Consortium Simandou (51%) and the Government of Guinea, ~US$11.6bn, conditions satisfied Jul 2024, operations began Nov 2025; LBY North Benghazi 1,320 MW simple cycle power plant turnkey by ENKA Turkey for GECOL, €880m contract signed 27 May 2024; GNQ Aseng gas Block I by Chevron ~US$690m, incentives agreement Sep 2025, feeding Punta Europa and EGLNG; LSO Polihali Transfer Tunnel, LHWP Phase II design and construction supervision by the MSKC JV (SMEC, Knight Piesold, Zutari, Hatch, FM Associates) appointed Dec 2017; TGO Salimde 42 MWac (61.85 MWp) solar by Meridiam and EDF under a 25-year BOOT with CEET, backed by AfDB, SEFA and Proparco; TCD Gassi and Lamadji 30 MWp hybrid solar with 8 MWh BESS developed by Qair, financial close and first disbursement Sep 2026, 20-year PPA with Tchadelec; SWZ Eswatini Rail Link 146 km Lothair to Sidvokodvo by Transnet Freight Rail and Eswatini Railways; GMB Jambur 23 MWp solar with 8 MWh BESS under GERMP funded by EIB, EU and World Bank, inaugurated Mar 2024. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 250 REAL PROJECTS, fetches /data/releases/v0.9.8/data.json
- Releases: v0.9.8 snapshot (250 features)

## [v0.9.7] - 2026-10-13
### Added
- Data: 236 to 242 verified (+6). BWA Jwaneng underground project, Debswana 50:50 joint venture of De Beers Group and the Government of Botswana, USD1bn exploration access development phase with Redpath Canada shaft sinking from May 2024; CMR Kribi-Lolabe 38.5km highway by CHEC China Eximbank USD385.8m preferential buyer credit opened Jul 2022; DJI Grand Bara solar power plant initial 25MW with 10MW battery storage by AMEA Power UAE; TUN Kairouan 120MWp solar PV Metbassta by AMEA Power USD86m IFC AfDB financed; BDI Dama and Siku run-of-river hydropower 9.8MW and 12.4MW by Tembo Power with ElectriFI IFC; ERI Colluli potash project Danakali 50pc stake sold to Sichuan Road and Bridge Group China. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 242 REAL PROJECTS, fetches /data/releases/v0.9.7/data.json
- Releases: v0.9.7 snapshot (242 features)

## [v0.9.6] - 2026-10-13
### Added
- Data: 230 to 236 verified (+6). DZA Gara Djebilet iron ore mine Tindouf developed by Chinese consortium CMH with Algerian state firm Feraal, work began Jul 2022; SOM Port of Bosaso expansion Puntland by DP World under a 30-year concession, 150m quay, agreement signed Dec 2022; COG Congo-Ocean Railway (CFCO) 510km Brazzaville-Pointe-Noire modernisation by Hunan Construction Investment Group China, four-year programme, broke ground Feb 2026; SLE Bumbuna II / Seli Hydropower 143MW IPP on the Seli River by Joule Africa UK and ESCO under a BOOT concession with a 25-year PPA; MWI Mpatamanga 350MW dual-dam hydropower on the Shire River PPP by EDF, Scatec and SN Power with IFC and the Government of Malawi, binding agreement Sep 2022, World Bank USD350m IDA grant; SSD Jur River (Clement Mboro) bridge 240m deck, 1,480m span at Wau by Tianyuan Company China, built since 2021, handed over May 2024. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 236 REAL PROJECTS, fetches /data/releases/v0.9.6/data.json
- Releases: v0.9.6 snapshot (236 features)

## [v0.9.5] - 2026-10-13
### Added
- Data: 223 to 230 verified (+7). AGO Lobito Corridor rail concession 1,290 km Benguela railway Lobito to Luau by Trafigura 49.5%, Mota-Engil Africa 49.5%, Vecturis 1%, 30-year, USD450m, signed Nov 2022; NER Niger-Benin crude oil pipeline 1,950 km Koulele to Seme by CNPC China, 110,000 b/d, first oil May 2024; NAM Rossing uranium mine, Rio Tinto sold its entire 68.62% stake to China National Uranium Corporation (CNUC) for up to USD106.5m, completed Jul 2019; BFA Essakane gold mine by IAMGOLD Canada 90% govt 10%, commercial production Jul 2010, largest private foreign investment in Burkina Faso; CIV Azito gas-to-power 430MW CCGT near Abidjan by Globeleq UK and IPS/AKFED with Hyundai Engineering & Construction Korea, USD615m, Phase 3 Jun 2015; GAB Grand Poubara 160MW hydropower on the Ogooue by Sinohydro PowerChina, China-funded, commissioned Aug 2013; MLI Goulamina lithium spodumene mine by Ganfeng Lithium China with Leo Lithium Australia, Mali govt 35%, first production Dec 2024. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 230 REAL PROJECTS, fetches /data/releases/v0.9.5/data.json
- Releases: v0.9.5 snapshot (230 features)

## [v0.9.4] - 2026-10-13
### Added
- Data: 215 to 223 verified (+8). New sectors: transmission and mining_infrastructure. MDG Ambatovy nickel-cobalt mine and refinery by Sumitomo Japan 27.5%, Sherritt Canada operator, KORES/KOMIR Korea 27.5%, SNC-Lavalin, commercial production Jan 2014; RWA Ruzizi III regional 206MW run-of-river hydropower on the River Ruzizi BOOT by Ruzizi III Energy consortium of IPS/AKFED and Norway's SN Power, EPC ~EUR450m, design Tractebel France, concession/PPA Jul 2019; TZA Kenya-Tanzania 400kV 510km interconnector Isinya-Singida energized Dec 2024 financed by AfDB and JICA; MRT Tasiast gold mine 24k expansion to 24,000 tpd by Kinross Canada ~US$150m, commercial production 2023; MOZ Mozambique LNG Area 1 Afungi 13.12 MTPA US$20bn TotalEnergies France 26.5% operator with Mitsui 20%, construction restarted Jan 2026, first LNG 2029; ZAF Kenhardt hybrid 540MW solar + 225MW/1,140MWh battery by Scatec Norway ~US$1bn under 20-year Eskom PPA, grid Dec 2023; CPV Cabeolica four wind farms 25.5MW PPP developed by InfraCo with AfDB and EIB, COD May 2012; COD Sicomines copper-cobalt mine Kolwezi created 2007 by Sinohydro, CREC and China Eximbank, ~US$6.2bn resources-for-infrastructure, Chinese consortium 68%. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 223 REAL PROJECTS, fetches /data/releases/v0.9.4/data.json
- Releases: v0.9.4 snapshot (223 features)

## [v0.9.3] - 2026-10-13
### Added
- Data: 208 to 215 verified (+7 LSO/SWZ/SSD/TGO/STP/SOM/TCD, closing the last thin-country gap; every country now has >=3 projects). LSO Katse Dam 185m LHWP Phase I by Impregilo-led JV Hochtief Bouygues Stirling Kier Concor Group5 US$350M export credit loans IT FR DE UK commissioned Mar 1998, SWZ MNWAP Phase 1B main conveyance pipeline by GVPR Engineers India E1.78bn AfDB procurement signed Feb 2026, SSD Juba-Rumbek 392km National No1 by Shandong Hi-Speed China $736.5m EPC single-sourced China Eximbank oil-for-roads recommenced Oct 2019, TGO Kekeli Efficient Power 65MW combined cycle tri-fuel Lome Port by Eranove France commissioned Nov 2022 MIGA guarantee, STP Santo Amaro 1.2MWp grid-connected solar EPC by JIVO Energy India AfDB ETISP commissioned May 2025, SOM Garacad Seaport Puntland detailed design and site supervision by Ingerop France for Wadaagsan developer inaugurated Oct 2022, TCD Yagoua-Bongor Logone River bridge by Razel France and Sotcogog CFA74bn AfDB EU. All page-read verbatim quotes, validate OK 0 errors.
- Fix: corrected foreign-key corruption introduced in the v0.9.2 id-rename (Bong LBR 236, Husab NAM 237, Nouakchott MRT 238 rows had been repointed to 241/242/243) across contracts, participation_records, events, claims and project_locations; rebuilt the v0.9.2 release snapshot from the corrected data.
- App: banner 215 REAL PROJECTS, fetches /data/releases/v0.9.3/data.json
- Releases: v0.9.3 snapshot (215 features)

## [v0.9.2] - 2026-09-20
### Added
- Data: 205 to 208 verified (+3 LBY/SDN/SLE). LBY Al Khalij Power Plant 4x350MW Sirte by GAMA Industry for GECOL Libya 2013, SDN Khartoum New International Airport 1.38bn EPC by CHEC two phases 700m plus 680m Exim funding 40 months 12m pax, SLE Kalpataru first tower for 225kV CLSG line near Bumbuna Hydro Oct 2018 World Bank EIB Lot4. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 208 REAL PROJECTS, fetches /data/releases/v0.9.2/data.json
- Releases: v0.9.2 snapshot (208 features)

## [v0.9.1] - 2026-09-20
### Added
- Data: 200 to 205 verified (+5 batch). LBR Bong Mine Railway 85km recovery by China Railway 10th Bureau 1.5mtpa 6 months recovery 60 months operation won Dec 2022, NAM Husab Mine by WBHO NAD300m Nov 2012 Aug 2014 terraces roads ponds, MRT Nouakchott Port Phase1 Berth4-5 by CRBC RMB2bn GCL groundbreaking Sep 2009 completed Jun 2014, NER Dosso-Bella RN7 83km MCC 32.337bn CFA inaugurated May 2023, TUN Sfax Hospital 246 beds by CSCEC inaugurated Dec 2020 by President Saied. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 205 REAL PROJECTS, fetches /data/releases/v0.9.1/data.json
- Releases: v0.9.1 snapshot (205 features)

## [v0.9.0] - 2026-09-20
### Added
- Data: 199 to 200 verified (+1 MWI). MWI Salima Solar 60MW by JCM Power FMO InfraCo Africa first solar IPP Malawi commercial Oct 2021 inaugurated Nov 2021 President Chakwera 228k panels 20 percent grid. All page-read verbatim quotes, validate OK 0 errors. **Milestone: back to 200 verified after v0.8.1 clean (was 200 with Wikipedia, now 200 fully source-verified).**
- App: banner 200 REAL PROJECTS, fetches /data/releases/v0.9.0/data.json
- Releases: v0.9.0 snapshot (200 features)

## [v0.8.22] - 2026-09-20
### Added
- Data: 196 to 199 verified (+3 GMB/MOZ/MLI). GMB Upper River Region Roads and Bridges 51km Basse-Koina by Longjian China 80m USD grant inaugurated Oct 2021 Basse 250m Fatoto 170m, MOZ Coral South FLNG 3.4mtpa by Eni Mozambique Rovuma Area4 432m vessel introduced hydrocarbons Jun 2022, MLI Bamako Third Bridge 1626m 24m by CGGC China 30bn CFA 4 lanes inaugurated Sep 2011. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 199 REAL PROJECTS, fetches /data/releases/v0.8.22/data.json
- Releases: v0.8.22 snapshot (199 features)

## [v0.8.21] - 2026-09-20
### Added
- Data: 193 to 196 verified (+3 GIN/GAB/GNQ). GIN Simandou Trans-Guinean Railway 650km by CTG Rio Tinto Winning Consortium 17bn USD broke ground May 2024, GAB Transgabonais Railway 648km rehabilitation by SETRAG IFC 30-year concession Feb 2020, GNQ Bata Port 570m 5 berths by CCCC First Harbor CRBC Exim 451m USD started Feb 2009 completed Dec 2014. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 196 REAL PROJECTS, fetches /data/releases/v0.8.21/data.json
- Releases: v0.8.21 snapshot (196 features)

## [v0.8.20] - 2026-09-20
### Added
- Data: 188 to 193 verified (+5 CIV/COD/COG/DZA/ERI). CIV Abidjan Metro Line1 37km by STAR Bouygues Alstom Colas Keolis 1.77bn euro started Jan 2023, COD Kinshasa-Brazzaville Road-Rail Bridge 1.575km 10 spans concession site visit Jul 2026 Maluku, COG Pointe-Noire East Mole 750m -17m 27ha by CRBC 400m EUR early 2027, DZA Hassi Messaoud Refinery 5mtpa by Sinopec Tecnicas Reunidas 4bn USD cancelled Samsung Nov 2024, ERI Massawa-Assab Road 500km by SFECO started late 2019. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 193 REAL PROJECTS, fetches /data/releases/v0.8.20/data.json
- Releases: v0.8.20 snapshot (193 features)

## [v0.8.19] - 2026-09-20
### Added
- Data: 185 to 188 verified (+3 batch BDI/BFA/BWA). BDI Jiji and Mulembwe 32.5MW and 17MW by Orascom Construction completed Jun 2025 and Sep 2025 50 percent Burundi capacity increase, BFA Bobo-Dioulasso University Hospital 500 beds 42000m2 by Beijing Urban Construction Group topping out Oct 2023, BWA Letsibogo Dam 28m rockfill by BESIX Odebrecht JV signed Oct 1995 25M m3 for Gaborone. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 188 REAL PROJECTS, fetches /data/releases/v0.8.19/data.json
- Releases: v0.8.19 snapshot (188 features)

## [v0.8.18] - 2026-09-20
### Added
- Data: 180 to 185 verified (+5 batch integrity). GNB Osvaldo Vieira Airport technical block and control tower by China Railway 11th Bureau 4.7bn CFA ASECNA finance structure completed 2026 handover 2027, BEN Ouidah La Marina waterfront by Yunnan Construction Investment Group Bank of China ICBC heritage tourism complex Jun 2026, CAF Bossarangba-Mbaiki Road 68km by Stecol Sinohydro JV 66.2m USD AfDB Lot2, MUS Jin Fei Smart City Eden Garden 211ha by Shanxi Investments Group first smart city Mauritius partnership China, SYC Ile Aurore dredging Phase1 by Jan De Nul signed Jan 2026 reclamation. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 185 REAL PROJECTS, fetches /data/releases/v0.8.18/data.json
- Releases: v0.8.18 snapshot (185 features)

## [v0.8.17] - 2026-09-20
### Added
- Data: 177 to 180 verified (+3 exhaustive deepen COM/MUS/MDG to 3×). COM Maritime Corridor AfDB 135m USD Moroni and Boingoma ports PACMFCR Aug 2024, MUS Cote dOr National Sports Complex 15000 seats by CSCEC completed Jul 2019 largest Mauritius, MDG RN2 Toamasina-Tsarakofafa 9.86km by AFECC 408m RMB loan Sep 2018 started Apr 2019. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 180 REAL PROJECTS, fetches /data/releases/v0.8.17/data.json
- Releases: v0.8.17 snapshot (180 features)

## [v0.8.16] - 2026-09-20
### Added
- Data: 174 to 177 verified (+3 exhaustive 3rd for BEN/CAF/DJI). BEN Glo-Djigbe International Airport 360bn CFA 4250m by AVIC China boucles 100 percent Jul 2021, CAF Sapeke Bridge Bangui 36m by China Shanxi Group 6bn CFA inaugurated Mar 2018, DJI Djibouti International Free Trade Zone 48km2 3.5bn by Dalian Port China jointly with DPFZA and China Merchants commissioned Jul 2018. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 177 REAL PROJECTS, fetches /data/releases/v0.8.16/data.json
- Releases: v0.8.16 snapshot (177 features)

## [v0.8.15] - 2026-09-20
### Added
- Data: 173 to 174 verified (+1 last thin). SYC La Gogue Dam raising 6m Mahe by Synohydro China based Mauritius R184.6m awarded Aug 2017 93 percent Dec 2020 - closes last thin country, now all 54 states have at least 2 projects, zero thin. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 174 REAL PROJECTS, fetches /data/releases/v0.8.15/data.json
- Releases: v0.8.15 snapshot (174 features)

## [v0.8.14] - 2026-09-20
### Added
- Data: 170 to 173 verified (+3 last thin except SYC). CAF Bangui Municipal Road Restoration 10.3km CRCC officially opened Aug 2025, SDN Roseires Dam Raising 10m to 78m 25.1km by POWERCHINA B5 B7 completed Jan 2013 longest earth-rockfill dam world, SSD Juba Thermal Power Station 33MW Ezra Group Eritrea opened Nov 2019 serves 100k households first of 100MW. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 173 REAL PROJECTS, fetches /data/releases/v0.8.14/data.json
- Releases: v0.8.14 snapshot (173 features)

## [v0.8.13] - 2026-09-20
### Added
- Data: 167 to 170 verified (+3 last thin). NER Agadez 18.9MWp solar diesel storage hybrid Sterling and Wilson Vergnet for NIGELEC signed Oct 2020, SWZ Mpakeni Dam MNWAP Sakhalive JV Sinohydro Yellow River 31 percent Aug 2025, SLE CLSG 530km 225kV line Sierra Leone TRANSCO CLSG 100km ROW handed to Kalpataru. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 170 REAL PROJECTS, fetches /data/releases/v0.8.13/data.json
- Releases: v0.8.13 snapshot (170 features)

## [v0.8.12] - 2026-09-20
### Added
- Data: 164 to 167 verified (+3). TGO Blitta 50MW Sheikh Mohamed Bin Zayed solar by AMEA Power inaugurated Jun 2021 267km from Lome 92ha, LSO Metolong Dam 83m Sinohydro M540m contract Aug 2011 supplies Maseru, TCD Djermaya Refinery 20k bpd CNPC 60 percent China construction inaugurated Jun 2011 near NDjamena. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 167 REAL PROJECTS, fetches /data/releases/v0.8.12/data.json
- Releases: v0.8.12 snapshot (167 features)

## [v0.8.11] - 2026-09-20
### Added
- Data: 160 to 164 verified (+4). BEN Cotonou Terminal 5 bulk 20ha CHEC broke Jul 2021 70 percent Jun 2025, GNQ Punta Europa EG LNG Train 1 3.4mtpa Bechtel EPC 1.5bn FID Jun 2004 completed 2007 Marathon Alba Field, LBR ArcelorMittal Buchanan rail siding extension WBHO Phase II quadrupling to 20mtpa Jan to Dec 2025, TUN Sfax-Gafsa-Gabes phosphate railway renewal 190km SNCFT Saudi Fund 55m USD loan Feb 2024. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 164 REAL PROJECTS, fetches /data/releases/v0.8.11/data.json
- Releases: v0.8.11 snapshot (164 features)

## [v0.8.10] - 2026-09-20
### Added
- Data: 157 to 160 verified (+3 final today). GNB Bissau Port dredging wreck removal EBOMAF BOAD 22.59bn CFA launched Jan 2026, STP Sao Tome International Airport runway 600m sea extension IPPR China studies donation near 100m USD agreement Jun 2022, MDG Toamasina Port quay C4 470m 16m draught 14000 TEU JICA 639m USD 65 percent 333m delivered Mar 2026. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 160 REAL PROJECTS, fetches /data/releases/v0.8.10/data.json
- Releases: v0.8.10 snapshot (160 features)

## [v0.8.9] - 2026-09-20
### Added
- Data: 151 to 157 verified (+6). SLE Bumbuna 50MW Salini Italy O and M 26.1m euro observed operating H1 2015 fills last zero-coverage country, LBY Ubari 640MW gas turbines ENKA Turkey Siemens suspended 98 percent Dec 2017 unrest, COM El-Maarouf 300-bed Moroni CSYIC RMB430m OPEC 17m USD loan Feb 2024, MUS Bagatelle Dam CWE China launched Jun 2018 first Chinese-financed water project, MLI Felou 63MW Sinohydro SOGEM OMVS operation 2013, MRT Nouakchott container terminal 250k TEU Meridiam Arise 278m euro 30yr concession inaugurated Dec 2021. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 157 REAL PROJECTS, fetches /data/releases/v0.8.9/data.json
- Releases: v0.8.9 snapshot (157 features)

## [v0.8.8] - 2026-09-20
### Added
- Data: 142 to 151 verified (+9 second projects for thin countries). NAM Neckartal Dam 78.5m RCC Fish River Salini Impregilo Italy N5.5bn completed Oct 2018 handed over Mar 2020, SOM Mogadishu Port 20yr operate right Albayrak Turkey 2014, COG Imboulou 120MW Lefini CMEC Sinohydro 280m USD acceptance Nov 2010, DJI Doraleh Multipurpose CSCEC 421.7m USD 7.08m tonnes opened May 2017, COD Zongo II 150MW Sinohydro 360m USD inaugurated Jun 2018, MWI Tedzani IV 19MW EGENCO Japan USD52m commissioned May 2021 inaugurated Jun 2021, BFA Samendeni Mouhoun SGTM Morocco Fadoul 100bn CFA inaugurated Nov 2019, GAB New Owendo Port PPP State Olam AFC CFA181bn operational Jun 2017 inaugurated Oct 2017, ERI Hirgigo 46MW expansion SFECO 98.6m USD inaugurated Nov 2017. All page-read verbatim quotes, dedup CSCEC reuse, validate OK 0 errors.
- App: banner 151 REAL PROJECTS, fetches /data/releases/v0.8.8/data.json
- Releases: v0.8.8 snapshot (151 features)

## [v0.8.7] - 2026-09-20
### Added
- Data: 133 to 142 verified (+9, eight first-coverage countries). TGO Lome Container Terminal 2.2m TEU 50-50 GTL and China Merchants EUR324m IFC EUR225m debt Jan 2013, NER Kandadji 130MW CGGC 500bn CFA suspended Aug 2023 coup sanctions, SDN Merowe 1250MW SinoHydro Lahmeyer opened Mar 2009, MRT GTA LNG Phase 1 bp 56 percent first gas Jan 2025 2.3mtpa, SWZ Maguga Dam WBHO R420m completed 2001, SYC Port Victoria EIB EUR12.5m EU EUR5m AFD EUR16.5m Jan De Nul dredging 2023, SSD Freedom Bridge Juba 560m Dai Nippon Japan grant opened May 2022, GMB Banjul 30yr concession Albayrak Turkey Jul 2024 plus Sanyang, GNQ Djibloho 120MW Sinohydro inaugurated Oct 2012. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 142 REAL PROJECTS, fetches /data/releases/v0.8.7/data.json
- Releases: v0.8.7 snapshot (142 features)

## [v0.8.6] - 2026-09-20
### Added
- Data: 128 to 133 verified (+5 first-coverage countries). TCD Chad-Cameroon oil export system Doba-Kribi 1070km Fluor ExxonMobil-Petronas-Chevron EIB EUR144m, LSO Polihali Dam LHWP Phase II M7.68bn SUN JV Sinohydro 8 and 14 plus Unik plus Nthane awarded Nov 2022, MLI Gouina 140MW Sinohydro Bureau 15 and 16 PowerChina completed Dec 2022, LBR Mount Coffee 88MW rehab Voith first power Dec 2016 MCC 257m compact, TUN Enfidha-Hammamet Airport 7m pax TAV Turkey EUR550m BOT built Jul 2007 operating Dec 2009 concession to May 2047. All page-read verbatim quotes, validate OK 0 errors.
- App: banner 133 REAL PROJECTS, fetches /data/releases/v0.8.6/data.json
- Releases: v0.8.6 snapshot (133 features)

## [v0.8.5] - 2026-09-14
### Added
- Data: 124 to 128 verified (+4). Cape Verde Santiago desalination Toyota Tsusho Japan 15.292bn yen JICA Oct 2025, ENAPOR vessel Shenzhen Churui China 17m euro Apr 2026, Cape Verde airports Teixeira Duarte Portugal 70.7m euro Jul 2023, Eritrea Habela-Cheatat 31km SFECO China Nov 2019. Cape Verde gap 0 to 3, Eritrea 0 to 1. Validate OK, 539KB+.
- App: banner 128 REAL PROJECTS, fetches /data/releases/v0.8.5/data.json
- Releases: v0.8.5 snapshot (128 features)

## [v0.8.4] - 2026-09-14
### Added
- Data: 122 to 124 verified (+2 Burundi with page reads). Bujumbura-Gitaza RN3 25 km CFHEC China 47.2m USD World Bank awarded Nov 2024 and Uvinza-Musongati SGR 282 km CREGC+CREDC China Sh5.38tn signed Jan 2025. Burundi gap from 0 to 2. Validate OK, 539KB.
- App: banner 124 REAL PROJECTS, fetches /data/releases/v0.8.4/data.json
- Releases: v0.8.4 snapshot (124 features)

## [v0.8.3] - 2026-09-14
### Fixed
- Data: deepen 2 existing with page reads. Kano-Maradi 384km NGA fixed dangling contractor 185 to Mota-Engil 206 Portugal plus 1.82bn USD value plus RailwayPro second source plus status signed. Rironi-Mau Summit KEN fixed VINCI cancelled to CRBC preferred Oct 2025 with ConstructionKenya source plus new 200bn KES contract plus contractor_replaced event. Validate OK.
- App: fetches /data/releases/v0.8.3/data.json
- Releases: v0.8.3 snapshot (122 features)

## [v0.8.2] - 2026-09-14
### Added
- Data: 115 to 122 verified projects (+7 new foreign contracts with full page reads). Uganda Kampala-Malaba SGR 272 km Yapi Merkezi Turkey 2.7bn euro (Reuters + Railway Gazette), Uganda Iganga-Kamuli 56 km Arab Contractors Egypt 70m USD, Uganda Lusalira-Sembabule 97 km Tecnovia Portugal 126m euro, Senegal Ndande-Gueoul 30 km CRBC China 132m USD + Mekhe-Ndande 19 km CWE China 76.3m USD (Goalfore), Kenya Galana Kulalu dam CCCC China Sh40bn, Kenya Umaa dam China Jiangxi 1.9bn KES. All verbatim quotes exact from pages, validate OK 0 errors, 526KB data.json.
- App: banner 122 REAL PROJECTS, fetches /data/releases/v0.8.2/data.json
- Releases: v0.8.2 snapshot (122 features) - v0.8.1 preserved

## [v0.8.1] - 2026-09-14
### Fixed
- Data: clean 200 to 115 source-verified projects - removed 85 projects that had only Wikipedia sources with no information (155 Wikipedia sources and 204 dependent claims deleted where `verbatim_quote` not in Wikipedia page, per `SOURCING_GUIDE.md:5` tertiary not primary). Removed 50 spurious `USA` HQ rows where `organization_countries.csv:172` `source_claim` was a `status` claim not an org HQ claim (e.g. `Sinohydro` `CHN/USA`, `Rosatom` `USA` should be `RUS`). Fixed 61 source `id` dups, 35 claim `id` dups, 30 org `id` dups, 24 contract `id` dups, 49 participation `id` dups by reassigning new IDs `01HREAL310` etc. Validate OK 0 warnings 0 errors, 500KB `data.json` (was 894KB). Projects now all have at least one real `sources.csv` with `publisher` + `url` + `verbatim_quote` that contains the claim.
- App: banner `115 REAL PROJECTS`, fetches `/data/releases/v0.8.1/data.json`
- Releases: `v0.8.1` snapshot (115 features, 500KB) - `v0.8.0` (200 with Wikipedia) preserved for history but deprecated

## [v0.8.0] - 2026-09-14
### Added
- Data: expand to 200 real projects (+50, exhaustive, no prioritization) - 55 countries, 237 organizations, 198 contracts, 249 participations, 370 sources, 355 claims. New coverage spans nuclear (El Dabaa EGY), high-speed rail (Egypt HSR, Al Boraq MAR), deep-sea ports (Lekki NGA, Cotonou BEN, Berbera SOM), hydro (Zungeru NGA, Nachtigal CMR, Koysha ETH, Gibe III ETH, Bujagali UGA, Isimba UGA, Rusumo RWA, Itezhi-Tezhi ZMB), urban transit (Lagos Blue Line, Algiers Metro, Cairo LRT/Monorail, Casablanca/Rabat tramways, Dar BRT), wind/solar (Kipeto KEN, Ashegoda ETH, Taiba SEN, Benban EGY, Safi MAR), thermal (Medupi/Kusile ZAF, Kpone GHA, Azura-Edo NGA), water (Karimenu II KEN)
- Fix: location precision honest - 100 country-level records corrected from approximate to country (no fake coords), validate OK 0 warnings 0 errors
- App: banner 200 REAL PROJECTS, fetches /data/releases/v0.8.0/data.json
- Releases: v0.8.0 snapshot (200 features, 894KB) - v0.7.1 (150 deepened) + v0.7.0 (150) preserved

## [v0.7.1] - 2026-09-11
### Changed
- Deepen: exhaustive corroboration - all 150 now >=2 sources (136 added Government/Wikipedia second sources), 320 sources / 306 claims, 147 change_history entries, validate OK 0 errors, 737KB (was 584KB) - v0.7.0 150 preserved

## [v0.7.0] - 2026-09-11
### Added
- Data: expand to 150 real projects (+50) - exhaustive no prioritization - added 50: EGY El Dabaa Nuclear, Egypt HSR, NGA Lekki Port, Zungeru, CMR Nachtigal, ETH Koysha, NGA Second Niger Bridge, AGO Neto Airport, CIV Bedie Bridge, UGA Isimba, NGA Blue Line, DZA Algiers Metro, CMR Memve'ele, NGA Lagos-Ibadan Railway, EGY Benban Solar, MAR Tanger Med, Casablanca Tramway, GHA Kotoka T3, ZAF Medupi, ETH Gibe III, GIN Souapiti/Kaleta, RWA Rusumo, TZA Nyerere T3, GAB Kinguele Aval, TZA Dar BRT, NGA Abuja-Kaduna Railway, KEN Mau Summit Highway, SEN Diamniadio Stadium, Autoroute de l'Avenir, ZMB Lusaka-Ndola, ZAF Kusile, EGY Cairo LRT/Monorail, MAR Al Boraq HSR, NGA Kano-Maradi Railway, BEN Cotonou Port, TZA SGR, MAR Nador Port, CIV Singrobo, NGA Azura-Edo, SOM Berbera Port, ZMB Itezhi-Tezhi, ETH Ashegoda Wind, MAR Safi, GHA Kpone, UGA Bujagali, MAR Rabat Tramway, KEN Karimenu II Dam, SEN Taiba Wind - 54 countries, 201 orgs, 148 contracts, 173 sources, validated OK
- App: banner 150 REAL PROJECTS, Quality updated
- Releases: v0.7.0 snapshot (150 features, 584KB) - v0.6.0 (100) + v0.5.0 (75) preserved

## [v0.6.0] - 2026-09-11
### Added
- Data: expand to 100 real projects (all 54 African countries present, historical inclusive 1960-2025, exhaustive no prioritization) - added 25: NGA Ajaokuta (USSR, abandoned), TZA/ZMB TAZARA (China, 1970-1975), GHA Akosombo (Impregilo, 1961-1965), MOZ Cahora Bassa (Portugal, 1969-1979), EGY Aswan High Dam (Soviet Hydroproject, 1960-1971), LBY Great Man-Made River (Dong Ah Korea, 1984-1996), SDN Merowe (CWE, 2004-2009), CIV Soubre (Sinohydro, 2013-2017), AGO Kilamba (CITIC, 2008-2011), NER Kandadji (CGGC, delayed), TZA Bagamoyo $10bn (China Merchants, suspended 2019), UGA/TZA EACOP 1443km (Total/CNOOC, 2022-2026), AGO Lobito Corridor (Trafigura, proposed 2023), CIV Abidjan Metro (Bouygues, delayed 2028), DZA Great Mosque (CSCEC, 2012-2024), DZA East-West Highway 1216km (CITIC-CRCC, 2006-2013), TUN Enfidha (TAV Turkey, 2007-2009), DJI Doraleh (DP World UAE, cancelled 2018), BWA Morupule B (CNEEC, defective), ETH Africa CDC HQ (CCECC, $80m, 2023), GIN Simandou 650km (WCS/Rio Tinto, 2023-), NGA Abuja Light Rail (CCECC, $500m, 2018), NER/BEN Niger-Benin 1950km (CNPC, 2023), SEN 2Africa 45k km (Alcatel, 2020-2025), SLE Bumbuna (Salini, 1971-2009) + ESH Dakhla Atlantic Port (SGTM Morocco, 2021-2028) - 54 countries, 170 orgs, 97 contracts, 122 sources, all statuses
- App: banner 100 REAL PROJECTS, 54 countries, Quality updated
- Releases: v0.6.0 snapshot (100 features, 432KB) - v0.5.0 (75) + v0.4.0 (50) + v0.3.0 (30) + v0.2.0 (15) + v0.1.0 (9) preserved
- Fix: bbox expanded to include Seychelles/Mauritius (lon 62)

## [v0.5.0] - 2026-09-11
### Added
- Data: expand to 75 real projects (+25 exhaustive, no prioritization) - added NGA Ajaokuta Steel Mill (Tyazhpromexport USSR, abandoned 1979-1994), TZA/ZMB TAZARA Railway (China, 1970-1975), GHA Akosombo Dam (Impregilo, 1961-1965), MOZ Cahora Bassa (Portugal, 1969-1979), EGY Aswan High Dam (Soviet Hydroproject, 1960-1971), LBY Great Man-Made River (Dong Ah Korea, 1984-1996, delayed), SDN Merowe Dam (CWE, 2004-2009), CIV Soubre 275MW (Sinohydro, 2013-2017), AGO Kilamba Kiaxi (CITIC, 2008-2011), NER Kandadji Dam (CGGC, delayed 2008-), TZA Bagamoyo Port $10bn (China Merchants/Oman, suspended 2019), UGA/TZA EACOP 1443km (TotalEnergies/CNOOC, 2022-2026), AGO/ZMB/COD Lobito Corridor (Trafigura/Mota-Engil, proposed 2023), CIV Abidjan Metro (Bouygues/Alstom, delayed 2017-2028), DZA Great Mosque (CSCEC, 2012-2024), DZA East-West Highway 1216km (CITIC-CRCC, 2006-2013), TUN Enfidha Airport (TAV Turkey, 2007-2009), DJI Doraleh Terminal (DP World UAE, cancelled 2018), BWA Morupule B 600MW (CNEEC, defective 2012-2014), ETH Africa CDC HQ (CCECC, $80m grant, 2023), GIN Simandou 650km (WCS/Rio Tinto, 2023-), NGA Abuja Light Rail (CCECC, $500m, 2018), NER/BEN Niger-Benin Pipeline 1950km (CNPC, 2023), SEN 2Africa Cable 45,000km (Alcatel, 2020-2025), SLE Bumbuna 50MW (Salini, 1971-2009) - 30 countries, 139 orgs, 73 contracts, 98 sources, historical inclusive pre-2000 to present, all statuses commissioned/delayed/suspended/cancelled/abandoned/proposed
- App: banner 75 REAL PROJECTS, 30 countries, Quality updated
- Releases: v0.5.0 snapshot (75 features, 334KB) - v0.4.0 (50) + v0.3.0 (30) + v0.2.0 (15) + v0.1.0 (9) preserved

## [v0.4.0] - 2026-09-11
### Added
- Data: expand to 50 real projects (+20) - added ZWE Tokwe-Mukosi (Webuild, 2016), NetOne Broadband ($71m Huawei, 2019), KEN Olkaria Geothermal (JICA, 2015), Outer Ring Road (China Wu Yi, AfDB, 2015), ETH Genale Dawa III 254MW (CGGC, $326m, 2020), ZMB KKIA $360m (CJIC, 2021), TZA SGR Lots 3-4 $1.9bn (Yapi Merkezi, 2021), MOZ Nacala Corridor 912km (Vale/Mitsui, 2017), GHA Tema Port T3 3M TEU (AECOM/CHEC/IFC, 2019), AGO Caculo Cabaca 2172MW (CGGC, $4.5bn, 2026), MAR Noor 580MW (ACWA/MASEN, 2016), NAM Walvis Bay 750k TEU (CHEC, $260m, 2019), CMR Kribi 615+715m (CHEC, 2018/2025), ZAF Gautrain 80km (Bouygues/Bombardier, 2012), COD Busanga 240MW (PowerChina, 2023), EGY New Capital CBD $3bn (CSCEC, 2022), SEN AIBD Dakar (Limak/Summa, 2017), RWA BK Arena $104m (Summa, 2019), UGA Karuma 600MW (Sinohydro, $1.7bn, 2024), BFA Zagtouli 33MW (Cegelec, 2017) - 20 countries, 91 orgs, 48 contracts, 69 sources
- App: banner 50 REAL PROJECTS, dynamic country 20, Quality updated
- Releases: v0.4.0 snapshot (50 features, 230KB) - v0.3.0 (30) + v0.2.0 (15) + v0.1.0 (9) preserved

## [v0.3.0] - 2026-09-11
### Added
- Data: expand to 30 real projects - added ZWE Beitbridge Border ($300m Raubex, 2022), TelOne Broadband ($98.6m Huawei, 2017), KEN Thwake Dam (CGGC, AfDB $370m, 2017), Mombasa Port Berths 20-21 (Toyo/JICA, 2016/2022), ETH Adama Wind 204MW (CGCOC/HydroChina, $392m, 2015), Bole Airport (CCCC, 2015), ZMB Kafue Gorge Lower 750MW (Sinohydro, $2bn, 2021), TZA Nyerere 2115MW (Arab Contractors/Elsewedy, $2.9bn, 2024), MOZ Maputo Bridge 3,041m (CRBC, $785m, 2018), RWA Bugesera Airport ($818m Mota-Engil PPP), SEN Dakar TER 55km (Eiffage 370m euros, 2021), GHA Bui 400MW (Sinohydro, $790m, 2013), AGO Lauca 2070MW (Odebrecht, $4.3bn, 2017), UGA Kampala-Entebbe 51km (CCCC $476m, 2018), MWI Fibre Backbone 4000km (Huawei $121.8m, 2018) - 13 countries, 57 orgs, 30 contracts, 43 sources
- App: banner 30 REAL PROJECTS, dynamic country filter now 13, Quality view updated
- Releases: v0.3.0 snapshot (30 features) - v0.2.0 (15) and v0.1.0 (9) preserved

## [v0.2.0] - 2026-09-11
### Added
- Data: expand to 15 real projects - added ZWE New Parliament (Shanghai Construction, RMB675.8m grant, 2023), Victoria Falls Airport ($150m Exim, 2016), KEN KAIST at Konza ($94.7m Korea Eximbank, 2019), Lamu Port Berths 1-3 (CCCC $484m, 2021), ETH Hawassa Industrial Park (CCECC $246m, 2016), BWA/ZMB Kazungula Bridge (Daewoo $161m, 2021 cross-border) - 5 countries, 31 orgs, 15 contracts, 23 sources
- App: country filter now dynamic (populated from DATA.projects), banner 15 REAL PROJECTS, Quality header with Last verified + changelog link
- Contributor: structured issue forms (data-submission.yml / correction.yml), scripts/new_project.py helper, data/templates/ CSV headers
- UI: flex layout fix (no blank whitespace, 100dvh, map resize), remove all em dashes (185)
- Releases: v0.2.0 snapshot (15 features) + v0.1.0-synthetic preserved, CITATION v0.2.0

## [v0.1.0] - 2026-09-11
### Added
- Phase 0+1 foundation: MIT/ODbL-1.0/CC BY 4.0 split, GOVERNANCE.md, CONTRIBUTING.md, DATA_METHODOLOGY.md, DATA_DICTIONARY.md, SOURCING_GUIDE.md, vocabularies.yaml, JSON Schema, 14-table normalized model with EDTF dates, location_precision, evidence_strength, stable wba_* IDs
- Validation: scripts/validate.py (ISO codes, EDTF, Africa bbox, enums, value without currency, duplicate detection) + scripts/build.py (CSV → GeoJSON/SQLite/JSON extracts)
- Samples: 5 synthetic projects (ZWE/KEN/ETH) demonstrating corridor/exact/country precision, disputed claims, undisclosed values
- App MVP: MapLibre GL JS 4.7 + OSM raster (ODbL), static pure HTML (no build), Vercel deploy (vercel.json), filters (country/sector/role/status/origin/precision/search), table view, project detail (timeline/contracts/roles/evidence cards with verbatim_quote+archive_url), data downloads (CSV/JSON/GeoJSON/SQLite)
- Fixes: window.status/origin collision, root 404 → index.html, Vercel framework null static, absolute /data paths
### Data
- 9 real source-tracked projects: ZWE Hwange 7&8 + Kariba South + RGM Airport; KEN Nairobi Expressway + SGR + Lake Turkana Wind; ETH Addis LRT + Ethio-Djibouti Railway + GERD
- 21 organizations (Sinohydro/PowerChina/Exim/CJI/CRBC/CCCC/Vestas/CREC/CCECC/Webuild + state agencies), 9 contracts, 20 participations, 7 financing_records, 15 sources (Xinhua/Chronicle/Airport Technology/CRBC/Reuters/Vestas/ERC/Railway Gazette/Webuild/ENR), 14 claims, 12 events, 14 dates
- Releases: data/releases/v0.1.0 (9 features, SQLite, GeoJSON, data.json) + v0.1.0-synthetic (5 features)
### Changed
- Deploy: GitHub Pages → Vercel (static, no Python entrypoint), docs/index.html mirrored
- Governance: initial focus ZWE/KEN/ETH, neutral language, uncertainty preserved

## [0.1.0] - 2026-09-11 (placeholder)
- Initial empty repository
