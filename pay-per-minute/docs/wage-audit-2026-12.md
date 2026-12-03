# Wage audit, December 2026

Working record for "all players in, every wage checked" (PROGRESS.md, Next up 1). **Not finished**: see "Still to do".
All wages are reported estimates. Nothing here uses SalaryLeaks, and nothing is guessed.

## Where it stands (after turn 1, 3 December 2026)

- FPL players with 1+ league minutes this season: 464. In `wages.csv` before: 311 rows (302 with minutes). Now: 359 rows.
- Regulars (180+ minutes) missing at the start: 68. All 68 researched: **48 added**, **20 held back** (below).
- Fringe players (1 to 179 minutes) still to research: 94 (listed below). Six of them have left the league.
- Audit of the 311 existing rows: script flags done (below); re-research not started.

## How figures were accepted this turn

- No major outlet (BBC, Sky, Guardian, Athletic) reported a wage for any of the 68, so every figure is an estimate from Capology, Spotrac, Salarysport or a club wage list.
- Capology and Spotrac were nearly always identical, so they are treated as one source, not two.
- Salarysport proved erratic: its club pages and player pages disagree with each other (Harry Wilson £110,000 and £76,000; Steur £48,000 and £5,600). So a Salarysport figure alone was not enough to add a player, and Salarysport alone disagreeing with Capology/Spotrac was not enough to block one when the Capology/Spotrac figure was a current 2026/27 entry that fits the player's history.
- Added: a 2026/27 Capology or Spotrac figure for the current club with no other outlet more than about 30% away, or a Salarysport figure backed by a second list within 15%.
- Held back: figures that look stale (old club, pre-promotion, 2025/26 page), placeholders, sources a factor of about two apart, or Salarysport-only figures.
- Capology's player profile pages are often stale after a 2026 transfer (still showing the old club); its club pages are more current. This matters for the audit of existing rows.
- Agents read Capology, Spotrac, FBref and bet365 from search snippets (the sites cannot be fetched from the cloud environment); Salarysport pages were fetched directly.

## Added (48)

| Team | Player (FPL name) | Weekly | Source | Second source / notes |
|---|---|---|---|---|
| ARS | Konsa | £180,000 | [Capology estimate, 2026/27](https://www.capology.com/player/ezri-konsa-35726/) | Salarysport 2026/27: £150,000 https://salarysport.com/football/premier-league/arsenal-f.c./ |
| ARS | Tzolis | £90,000 | [Capology estimate, 2026/27](https://www.capology.com/player/christos-tzolis-37286/) | Salarysport 2026/27: £90,000 https://salarysport.com/football/player/christos-tzolis/ ; The National Arsenal salaries 2026/27 list also £90,000 https://thenationalnews.com/sport/football/2026/07/30/arsenal-salaries-202627-declan-rice-and-kai-havertz-on-big-money-but-bukayo-saka-is-top-earner |
| AVL | N.Jackson | £180,000 | [Capology estimate, 2026/27](https://www.capology.com/player/nicolas-jackson-37062/) | Salarysport 2026/27: £180,000 https://salarysport.com/football/player/nicolas-jackson/ |
| AVL | Wan-Bissaka | £100,000 | [Capology estimate, 2026/27 (West Ham wage; on loan at Villa)](https://www.capology.com/player/aaron-wan-bissaka-35760/) | Salarysport 2026/27 Villa page: £63,000 https://salarysport.com/football/premier-league/aston-villa/. On loan from West Ham United |
| AVL | Mbaye | £90,000 | [Capology estimate, 2026/27](https://www.capology.com/player/ibrahim-mbaye-39471/) | Salarysport 2026/27: £76,000 https://salarysport.com/football/premier-league/aston-villa/ |
| BHA | Andrés | £40,000 | [Capology estimate, 2026/27](https://www.capology.com/club/brighton/salaries/) | Spotrac 2026-27: £40,000 https://www.spotrac.com/epl/player/contracts/_/id/110107/chema-andres |
| BHA | Costinha | £35,000 | [Capology estimate, 2026/27](https://www.capology.com/club/brighton/salaries/) | Salarysport 2026/27: £35,000 https://salarysport.com/football/premier-league/brighton-&-hove-albion/ |
| BHA | Struijk | £80,000 | [Capology estimate, 2026/27](https://www.capology.com/club/brighton/salaries/) | Salarysport 2026/27: £64,000 https://salarysport.com/football/premier-league/brighton-&-hove-albion/ |
| BOU | Hill | £50,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/afc-bournemouth/payroll/_/year/2026) | Salarysport 2026/27: £55,000 https://salarysport.com/football/premier-league/afc-bournemouth/ ; Capology 2025/26: £50,000 https://www.capology.com/club/bournemouth/salaries/2025-2026/ |
| BOU | Silva | £60,000 | [Capology estimate, 2026/27](https://www.capology.com/club/bournemouth/salaries/) | Salarysport 2026/27: £58,000 https://salarysport.com/football/premier-league/afc-bournemouth/ |
| BOU | Truffert | £65,000 | [Capology estimate, 2026/27](https://www.capology.com/club/bournemouth/salaries/) | Salarysport 2026/27: £78,000 https://salarysport.com/football/premier-league/afc-bournemouth/ |
| BOU | Kroupi.Jr | £35,000 | [Capology estimate, 2026/27; talks over a new deal reported](https://www.capology.com/club/bournemouth/salaries/) | Salarysport 2026/27: £47,000 https://salarysport.com/football/premier-league/afc-bournemouth/ |
| BRE | Ajer | £80,000 | [Capology estimate, 2026/27](https://www.capology.com/club/brentford/salaries/) | Salarysport 2026/27: £60,000 https://salarysport.com/football/premier-league/brentford/ |
| BRE | Lewis-Potter | £70,000 | [Capology estimate, 2026/27](https://www.capology.com/club/brentford/salaries/) | Salarysport 2026/27: £60,000 https://salarysport.com/football/premier-league/brentford/ |
| BRE | Kayode | £70,000 | [Capology estimate, 2026/27](https://www.capology.com/club/brentford/salaries/) | Salarysport 2026/27: £74,000 https://salarysport.com/football/premier-league/brentford/ |
| BRE | O.Dango | £65,000 | [Capology estimate, 2026/27](https://www.capology.com/player/dango-ouattara-37298/) | Spotrac: 5-year contract averaging 3,380,000 a year (= 65,000 a week; labelled $ but matches Capology's sterling figure) https://www.spotrac.com/epl/player/_/id/80921/dango-ouattara |
| BRE | Collins | £30,000 | [Capology estimate, 2026/27](https://www.capology.com/player/nathan-collins-37011/) | Spotrac: 6-year contract totalling 9,360,000 (= 1,560,000 a year = 30,000 a week; labelled $) https://www.spotrac.com/epl/player/_/id/73190/nathan-collins |
| CHE | Martinez | £190,000 | [Salarysport estimate, 2026/27](https://salarysport.com/football/premier-league/chelsea-f.c.) | Legit.ng Chelsea 2026/27 salary list £180,000 (search snippet; wording ambiguous about whether it is the Villa wage) https://www.legit.ng/sports/football/1739448-chelsea-players-salary-20262027-how-top-talent-chelsea-fc-paid-contracts/ |
| CHE | Lacroix | £180,000 | [Salarysport estimate, 2026/27](https://salarysport.com/football/premier-league/chelsea-f.c.) | Legit.ng Chelsea 2026/27 salary list £190,000, eighth-highest at the club (search snippet) https://www.legit.ng/sports/football/1739448-chelsea-players-salary-20262027-how-top-talent-chelsea-fc-paid-contracts/ |
| COV | Cherif | £33,000 | [Salarysport estimate, 2026/27](https://salarysport.com/football/player/sidiki-cherif/) | TheSportsDB £1,560,000 a year = £30,000 a week (search snippet) https://www.thesportsdb.com/team_stats/133625 |
| CRY | Yeremy | £65,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/crystal-palace/payroll/_/year/2026) | Capology estimate £60,000-£65,000 https://www.capology.com/player/yeremi-pino-37549/ ; Salarysport £120,000 https://salarysport.com/football/premier-league/crystal-palace/ |
| CRY | McNeil | £70,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/player/_/id/32056/dwight-mcneil) | Salarysport £82,000 https://salarysport.com/football/premier-league/crystal-palace/ |
| CRY | Benitez | £35,000 | [Capology estimate, 2026/27](https://www.capology.com/player/walter-benitez-33988/) | Spotrac 2026-27 £35,000 https://www.spotrac.com/epl/crystal-palace/payroll/_/year/2026 ; Salarysport £66,000 https://salarysport.com/football/premier-league/crystal-palace/ |
| EVE | Johnson | £110,000 | [Capology estimate, 2026/27](https://www.capology.com/player/brennan-johnson-37034/) | Salarysport £125,000 https://salarysport.com/football/premier-league/everton-f.c./?mm-view=app ; Spotrac £110,000 https://www.spotrac.com/epl/everton-fc/payroll |
| FUL | Bobb | £75,000 | [Capology estimate, 2026/27](https://www.capology.com/giocatore/oscar-bobb-37814/) | Spotrac £75,000 https://www.spotrac.com/epl/fulham-fc/payroll ; Salarysport £64,000 https://salarysport.com/football/premier-league/fulham/ |
| FUL | Sessegnon | £50,000 | [Capology estimate, 2026/27](https://www.capology.com/player/ryan-sessegnon-36664/) | Salarysport £63,000 https://salarysport.com/football/premier-league/fulham/ |
| IPS | Ouattara | £30,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/ipswich-town-fc/payroll/_/year/2026) | Salarysport £38,000 https://salarysport.com/football/player/abdoul-ouattara/ |
| LEE | Wilson | £80,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/leeds-united-fc/payroll/_/year/2026) | Salarysport player page £76,000 https://salarysport.com/football/player/harry-wilson/ ; Salarysport club page £110,000 https://salarysport.com/football/premier-league/leeds-united/ |
| LEE | Rodon | £75,000 | [Spotrac payroll, 2026/27; new contract August 2026](https://www.spotrac.com/epl/leeds-united-fc/payroll/_/year/2026) | Salarysport £65,000 https://salarysport.com/football/premier-league/leeds-united/ |
| LIV | Jacquet | £150,000 | [Capology estimate, 2026/27](https://www.capology.com/player/jeremy-jacquet-38546/) | Spotrac £150,000 https://www.spotrac.com/epl/liverpool-fc/payroll/_/year/2026 ; Salarysport £150,000 https://salarysport.com/football/premier-league/liverpool-f.c. |
| LIV | Araujo | £210,000 | [Spotrac payroll, 2026/27 (Barcelona wage; on loan at Liverpool, who reportedly cover it)](https://www.spotrac.com/epl/liverpool-fc/payroll/_/year/2026) | Salarysport £206,000 https://salarysport.com/football/premier-league/liverpool-f.c. ; Planet Football £205,197 https://www.planetfootball.com/liverpool/ronald-araujo-wages-compared-liverpool-squad. On loan from Barcelona |
| LIV | Munoz | £120,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/liverpool-fc/payroll/_/year/2026) | Capology £120,000 https://www.capology.com/club/liverpool/salarios/ ; Salarysport £120,000 https://salarysport.com/football/premier-league/liverpool-f.c. |
| MCI | Ndiaye | £180,000 | [Capology estimate, 2026/27](https://www.capology.com/player/iliman-ndiaye-36591/) | Salarysport 2026/27 £180,000 https://salarysport.com/football/premier-league/manchester-city-f.c./ |
| MCI | Bouaddi | £150,000 | [Capology estimate, 2026/27](https://www.capology.com/player/ayyoub-bouaddi-39357/) | bet365 News £150,000 https://news.bet365.com/en-gb/article/manchester-city-salaries-and-player-wages-premier-league/2026072308574416590 |
| MUN | Tielemans | £250,000 | [Capology estimate, 2026/27 (United In Focus lists £200,000)](https://www.capology.com/player/youri-tielemans-35557/) | United In Focus £200,000 https://www.unitedinfocus.com/news/all-manchester-united-player-wages-for-the-2026-27-season-ranked/ |
| MUN | Andrey Santos | £120,000 | [Capology estimate, 2026/27](https://www.capology.com/player/andrey-santos-38110/) | Yardbarker £120,000 https://www.yardbarker.com/soccer/articles/every_manchester_united_players_wage/s1_17898_44630497 |
| NEW | Horníček | £80,000 | [Capology estimate via FBref, 2026/27](https://fbref.com/en/squads/b2b47a98/2026-2027/wages/Newcastle-United-Wage-Details) | Salarysport 2026/27 £80,000 https://salarysport.com/football/premier-league/newcastle-united-f.c./ |
| NEW | L.Miley | £45,000 | [Capology estimate, 2026/27; new contract May 2026](https://www.capology.com/club/newcastle/salaries/) | Spotrac 2026-27 payroll £45,000 https://www.spotrac.com/epl/newcastle-united-fc/payroll/_/year/2026 |
| NEW | Dedić | £90,000 | [Spotrac estimate, 2026/27](https://www.spotrac.com/epl/newcastle-united-fc/yearly) | Salarysport 2026/27 £93,000 https://salarysport.com/football/premier-league/newcastle-united-f.c./ |
| NEW | N.Gonzalez | £140,000 | [Capology estimate via FBref, 2026/27](https://fbref.com/en/squads/b2b47a98/2026-2027/wages/Newcastle-United-Wage-Details) | Salarysport 2026/27 £150,000 https://salarysport.com/football/premier-league/newcastle-united-f.c./ |
| NEW | Osula | £25,000 | [Capology estimate, 2026/27](https://www.capology.com/club/newcastle/salaries/) | Football FanCast £25,000 https://www.footballfancast.com/newcastle-united-player-wages-salaries-ranked/ |
| NEW | Steur | £35,000 | [Capology estimate via FBref, 2026/27](https://fbref.com/en/squads/b2b47a98/2026-2027/wages/Newcastle-United-Wage-Details) | Spotrac 2026-27 payroll £35,000 https://www.spotrac.com/epl/newcastle-united-fc/payroll |
| NEW | Fernandez-Pardo | £100,000 | [Capology estimate via FBref, 2026/27](https://fbref.com/en/squads/b2b47a98/2026-2027/wages/Newcastle-United-Wage-Details) | Spotrac 2026-27 payroll £100,000 https://www.spotrac.com/epl/newcastle-united-fc/payroll/_/year/2026 |
| NFO | Sels | £50,000 | [Spotrac estimate, 2026/27; contract extended July 2026](https://www.spotrac.com/epl/player/contracts/_/id/22918/matz-sels) | bet365 News £50,000 https://news.bet365.com/en-gb/article/nottingham-forest-salaries-and-player-wages/2025071708425031223 |
| NFO | Schlager | £79,000 | [Spotrac estimate, 2026/27](https://www.spotrac.com/epl/nottingham-forest-fc/payroll/_/year/2026) | Salarysport 2026/27 £100,000 https://salarysport.com/football/premier-league/nottingham-forest/ |
| NFO | Delap | £100,000 | [Capology estimate, 2026/27](https://www.capology.com/club/nottingham-forest/salaries/) | Salarysport 2026/27 £90,000 https://salarysport.com/football/premier-league/nottingham-forest/ |
| NFO | Muñoz | £120,000 | [Capology estimate, 2026/27](https://www.capology.com/club/nottingham-forest/salaries/) | Salarysport 2026/27 £92,000 https://salarysport.com/football/premier-league/nottingham-forest/ |
| NFO | Diomande | £90,000 | [Capology estimate, 2026/27](https://www.capology.com/club/nottingham-forest/salaries/) | Salarysport 2026/27 £100,000 https://salarysport.com/football/premier-league/nottingham-forest/ |

Rows to treat with care (worth a second look when a better source appears):
- **Wan-Bissaka, Benitez, Yeremy, Fernandez-Pardo, Bouaddi, Collins, O.Dango**: Capology/Spotrac figure used; Salarysport differs by more than 30%.
- **Tielemans**: Capology £250,000; United In Focus and Football FanCast say £200,000.
- **Araujo**: on loan from Barcelona; £210,000 appears to be his Barcelona wage, and ESPN reports he took a pay cut, so the true figure may be lower.
- **N.Gonzalez (£140,000), Delap (£100,000), Johnson (£110,000)**: the figure equals the reported wage at the previous club, so it may have been carried over.
- **Martinez, Lacroix, Cherif**: Salarysport figure, backed by one other list (Legit.ng, Legit.ng, TheSportsDB) within 15%.
- **Kroupi.Jr**: talks over a new deal that would roughly double his wage are reported; nothing signed.

## Researched but not added (20 regulars)

| Team | Player (FPL name) | Minutes | Best figure seen | Why not added |
|---|---|---|---|---|
| AVL | Harwood-Bellis | 292 | £120,000 | Capology and Spotrac list £120,000 but with a 2027 expiry against a reported five-year deal (looks like a placeholder); Salarysport says £77,000 |
| AVL | Goretzka | 268 | £220,000 | Capology and Spotrac £220,000, Salarysport £110,000: sources a factor of two apart |
| BRE | M.Sangaré | 775 | £54,000 | Only Salarysport (£54,000); no second source |
| BRE | Anthony | 717 | £55,000 | Only Salarysport (£55,000); Capology still shows his Burnley wage |
| BRE | Van den Berg | 588 | £20,000 | Capology £20,000 (2025/26 page) against Salarysport £40,000 |
| BRE | Schuster | 298 | £30,000 | Only Salarysport (£30,000); no second source |
| BRE | Wilson | 199 | £25,000 | Only Salarysport (£25,000); Capology still shows his West Ham wage |
| CHE | Henderson | 659 | £85,000 | Salarysport £85,000; the only other figure (£75,000) looks like his old Brentford wage |
| CHE | Penders | 285 | £10,000 | TEAMtalk and Spotrac £10,000 (both 2025/26) against Salarysport £27,000 |
| CHE | Emegha | 201 | £62,000 | Salarysport £62,000 against Planet Football £50,000 (24% apart); Capology has a £0 placeholder |
| COV | Rudoni | 972 | £12,500 | bet365 News and Capology £12,500 (may predate promotion) against Salarysport £30,000 |
| COV | Yirenkyi | 647 | £37,000 | Salarysport £37,000 against TheSportsDB £30,000 (23% apart); both aggregators |
| COV | Mfuni | 577 | £13,000 | On loan from Manchester City; only Salarysport (£13,000), unclear whose wage it is |
| COV | Gboho | 315 | £36,000 | Salarysport £36,000 against TheSportsDB £45,000 (25% apart); both aggregators |
| CRY | Tomiyasu | 189 | £70,000 | Capology and Spotrac £70,000, Salarysport £32,000; terms undisclosed, and £70,000 looks high for a free agent returning from injury |
| HUL | Belloumi | 933 | £15,000 | Capology and Spotrac £15,000 (may predate promotion), Salarysport £33,000 |
| HUL | Gourna-Douath | 369 | £20,000 | Capology and Spotrac £20,000, Salarysport £30,000; joining date not confirmed |
| IPS | Emersonn | 811 | £20,000 | Capology figure (£20,000) read from a garbled snippet; Salarysport £52,000 |
| LEE | Elvedi | 938 | £45,000 | Capology and Spotrac £45,000, Salarysport £79,000; his old Gladbach wage was about £59,000, so £45,000 looks low |
| TOT | Van Hecke | 1080 | £170,000 | Capology, Spotrac and bet365 News £170,000, but Salarysport £120,000 and Football FanCast £100,000 |

## Still missing: fringe players not yet researched (94)

| Team | Player (FPL name) | Full name | Minutes | Note |
|---|---|---|---|---|
| ARS | Mosquera | Cristhian Mosquera | 168 |  |
| ARS | Zubimendi | Martín Zubimendi Ibáñez | 100 |  |
| ARS | Dowman | Max Dowman | 29 |  |
| ARS | Arrizabalaga | Kepa Arrizabalaga Revuelta | 20 |  |
| AVL | Ruggeri | Matteo Ruggeri | 158 |  |
| AVL | M.Bizot | Marco Bizot | 90 |  |
| AVL | Abraham | Tammy Abraham | 71 |  |
| AVL | Madjo | Brian Madjo | 52 |  |
| AVL | Garnacho | Alejandro Garnacho Ferreyra | 34 |  |
| AVL | Bogarde | Lamare Bogarde | 16 |  |
| BHA | Svoboda | Michael Svoboda | 95 |  |
| BHA | Hadjam | Jaouen Hadjam | 57 |  |
| BHA | Minteh | Yankuba Minteh | 54 |  |
| BHA | Osman | Ibrahim Osman | 53 |  |
| BHA | David | Promise David | 23 |  |
| BHA | Yohanna | Zadok Yohanna | 12 |  |
| BHA | Azeez | Femi Azeez | 11 |  |
| BHA | O'Riley | Matt O'Riley | 10 |  |
| BOU | Brooks | David Brooks | 125 |  |
| BOU | Gannon-Doak | Ben Gannon-Doak | 97 |  |
| BOU | Adli | Amine Adli | 88 |  |
| BOU | Rodríguez | Álvaro Rodríguez | 74 |  |
| BOU | Diakité | Bafodé Diakité | 33 |  |
| BOU | Jebbison | Daniel Jebbison | 31 |  |
| BOU | Sanchez | Juanlu Sánchez | 18 |  |
| BOU | Tóth.A | Alex Tóth | 17 |  |
| BOU | Soler | Julio Soler Barreto | 6 |  |
| BRE | Carvalho | Fábio Freitas Gouveia Carvalho | 17 |  |
| BRE | Henry | Rico Henry | 2 |  |
| CHE | Quenda | Geovany Quenda | 133 |  |
| CHE | Barco | Valentín Barco | 124 |  |
| CHE | Sánchez | Robert Lynch Sánchez | 90 | Has joined Como on loan for the rest of the season |
| CHE | Nicoll-Jazuli | Mahdi Nicoll-Jazuli | 3 |  |
| COV | Hamer | Gustavo Hamer | 152 |  |
| COV | Kesler-Hayden | Kaine Kesler-Hayden | 3 |  |
| COV | Latibeaudiere | Joel Latibeaudiere | 1 |  |
| CRY | Ahanor | Honest Ahanor | 160 |  |
| CRY | Guessand | Evann Guessand | 146 |  |
| CRY | Osorio | Darío Osorio | 90 |  |
| CRY | Chadi Riad | Chadi Riad Dnanou | 72 |  |
| CRY | Chilwell | Ben Chilwell | 69 |  |
| CRY | Hughes | Will Hughes | 44 |  |
| CRY | Gozo | Zavier Gozo | 36 |  |
| EVE | Beto | Norberto Bercique Gomes Betuncal | 31 | Has joined Fiorentina permanently |
| EVE | Alcaraz | Carlos Alcaraz Durán | 23 |  |
| EVE | Nørgaard | Christian Nørgaard | 10 |  |
| FUL | Larsson | Hugo Larsson | 155 |  |
| FUL | J.Cuenca | Jorge Cuenca Barreno | 90 |  |
| FUL | Kevin | Kevin Santos Lopes de Macedo | 75 |  |
| FUL | Cairney | Tom Cairney | 54 |  |
| FUL | Ángel | Manuel Ángel Morán Ibáñez | 19 |  |
| HUL | Gelhardt | Joe Gelhardt | 128 |  |
| HUL | Morita | Hidemasa Morita | 106 |  |
| HUL | Drameh | Cody Drameh | 65 | Has joined Genoa permanently |
| HUL | Millar | Liam Millar | 50 | Has joined Birmingham on loan for the rest of the season |
| HUL | Vaz | Robinio Vaz | 50 |  |
| HUL | Hjertø-Dahl | Jens Hjertø-Dahl | 30 |  |
| HUL | McNair | Paddy McNair | 26 |  |
| HUL | Mouzakitis | Christos Mouzakitis | 18 |  |
| HUL | Ansah | Ilyas Ansah | 6 |  |
| IPS | Akpom | Chuba Akpom | 124 |  |
| IPS | Furlong | Darnell Furlong | 107 |  |
| IPS | Matusiwa | Azor Matusiwa | 48 |  |
| IPS | McAteer | Kasey McAteer | 42 |  |
| IPS | Walle Egeli | Sindre Walle Egeli | 19 |  |
| LEE | James | Daniel James | 161 |  |
| LEE | Bard | Melvin Bard | 161 |  |
| LEE | Bahoya | Jean-Mattéo Bahoya | 11 |  |
| LEE | Gruev | Ilia Gruev | 1 |  |
| LIV | Koumas | Lewis Koumas | 148 |  |
| LIV | Tsimikas | Kostas Tsimikas | 137 |  |
| MCI | Lewis | Rico Lewis | 101 |  |
| MCI | Allan | Allan Andrade Elias | 41 |  |
| MCI | McAidoo | Ryan McAidoo | 32 |  |
| MCI | Vitor Reis | Vitor de Oliveira Nunes dos Reis | 1 |  |
| MCI | Braithwaite | Kaden Braithwaite | 1 |  |
| MUN | Lacey | Shea Lacey | 66 |  |
| NEW | Touré | Bazoumana Touré | 118 |  |
| NEW | Bamba | Aladji Bamba | 34 |  |
| NEW | Woltemade | Nick Woltemade | 19 | Has joined Juventus on loan for the rest of the season |
| NFO | I.Sangaré | Ibrahim Sangaré | 170 |  |
| NFO | Netz | Luca Netz | 76 |  |
| NFO | Dominguez | Nicolás Domínguez | 74 |  |
| SUN | Fofana | Malick Fofana | 145 |  |
| SUN | Methalie | Dayann Méthalie | 108 |  |
| SUN | Tutierov | Tymur Tutierov | 83 |  |
| SUN | Jocelin.T | Djiamgone Jocelin Ta Bi | 25 |  |
| SUN | J.Angulo | Juan Angulo | 9 |  |
| SUN | Mundle | Romaine Mundle | 1 |  |
| TOT | Bergvall | Lucas Bergvall | 169 |  |
| TOT | Williams-Barnett | Luca Williams-Barnett | 91 |  |
| TOT | Moore | Mikey Moore | 89 | Has joined FC Köln on loan for the rest of the season |
| TOT | Tosin | Tosin Adarabioyo | 75 |  |
| TOT | Davies | Ben Davies | 22 |  |

Players marked "Has joined ..." have left the league; `build.py` skips departed players, so they will be listed here but not added.

## Audit of the 311 existing rows

### Script flags (turn 1; no changes made yet)

Checked by script: annual figures entered as weekly (none: highest is Haaland £525,000), wages under £10,000 or over £300,000, wages far from the club median, missing source or link (none), SalaryLeaks (none), duplicate players (none: Gomez, Thomas and Palacios are different players at different clubs), `unmatched_wages` (0), `left_league` (0), 2025/26-dated sources, loans, and rows whose own source text says "unconfirmed", "low confidence" or "new wage not yet reported".

| Team | Player | Weekly | Flag |
|---|---|---|---|
| AVL | George Hemmings | £2,200 | under 10k; <1/5 club median 100000; odd figure (currency conversion?) |
| AVL | Pau | £100,000 | source season 2025/26 |
| AVL | Suzuki | £15,000 | <1/5 club median 100000 |
| CHE | Acheampong | £5,000 | under 10k; <1/5 club median 110000 |
| CHE | Chavarria | £10,000 | <1/5 club median 110000 |
| COV | Sakamoto | £7,500 | under 10k |
| COV | Thomas | £9,000 | under 10k |
| CRY | Wharton | £35,000 | source season 2025/26 |
| EVE | Grealish | £270,000 | loan mentioned in source |
| FUL | Leno | £130,000 | FPL price 4.5 but high wage |
| IPS | Clarke | £25,000 | source season 2025/26 |
| IPS | Greaves | £25,000 | source season 2025/26 |
| IPS | Philogene | £40,000 | source season 2025/26 |
| LEE | Bijol | £45,000 | source season 2025/26 |
| LEE | Bogle | £30,000 | source season 2025/26 |
| LIV | Ngumoha | £25,000 | <1/5 club median 175000 |
| LIV | Nyoni | £25,000 | <1/5 club median 175000 |
| LIV | Virgil | £350,000 | over 300k |
| MCI | Enzo | £350,000 | over 300k |
| MCI | Haaland | £525,000 | over 300k |
| MCI | O'Reilly | £30,000 | <1/5 club median 190000 |
| MUN | Heaven | £25,000 | <1/5 club median 135000 |
| MUN | Maguire | £150,000 | FPL price 4.5 but high wage |
| MUN | Mazraoui | £135,000 | FPL price 4.3 but high wage |
| MUN | Rashford | £325,000 | over 300k |
| MUN | Shaw | £150,000 | FPL price 4.2 but high wage |
| NFO | Jair Cunha | £35,000 | source season 2025/26 |
| NFO | McAtee | £40,000 | source season 2025/26 |
| NFO | Yates | £50,000 | source season 2025/26 |
| SUN | Danso | £70,000 | loan mentioned in source |
| SUN | Hume | £45,000 | source season 2025/26 |
| TOT | Mudryk | £97,000 | loan mentioned in source |
| TOT | Robertson | £160,000 | FPL price 4.3 but high wage |

Rows whose source text admits doubt (31), all to be re-researched:

| Team | Player | Weekly | Source text |
|---|---|---|---|
| ARS | J.Timber | £90,000 | Reported estimate; new contract agreed November 2026, new wage not yet reported |
| AVL | Mings | £70,000 | Reported estimate (unconfirmed; Salarysport lists £105,000) |
| AVL | Barkley | £60,000 | Reported estimate (unconfirmed; Aston Villa News lists £60,000) |
| CHE | João Pedro | £80,000 | Reported estimate; new contract signed August 2026, new wage not yet reported |
| MCI | Foden | £225,000 | Reported estimate; new contract signed July 2026, terms undisclosed |
| MCI | Doku | £120,000 | Reported estimate; new contract signed August 2026, new wage not yet reported |
| MUN | Mount | £250,000 | Reported estimate; estimates conflict (about £150k to £270k) |
| NEW | Pope | £100,000 | Reported estimate (unconfirmed; Salarysport lists £100,000) |
| NEW | Livramento | £100,000 | Reported estimate (unconfirmed; Salarysport (aggregator) lists £72,000) |
| NEW | Hall | £75,000 | Reported estimate; new contract signed September 2026, new wage not yet reported |
| TOT | Van de Ven | £100,000 | Reported estimate; new contract signed August 2026, new wage not yet reported |
| BOU | Petrović | £70,000 | SalarySport estimate (low confidence) |
| BRE | Thiago | £110,000 | Reported estimate; new contract to 2031 signed February 2026, terms undisclosed |
| BHA | Gomez | £25,000 | Capology estimate (low confidence) |
| BHA | Ayari | £20,000 | Reported estimate (unconfirmed; SalarySport lists £8,300) |
| COV | Simms | £35,000 | Spotrac estimate (low confidence) |
| COV | Wright | £21,000 | Reported estimate (unconfirmed; Spotrac lists £35,000) |
| CRY | Henderson | £100,000 | Reported estimate; new contract to 2030 signed September 2026, reportedly making him Palace's top earner; new wage not yet reported |
| CRY | Richards | £50,000 | Reported estimate (unconfirmed; Spotrac lists £60,000) |
| HUL | Targett | £75,000 | Reported estimate (unconfirmed; SalarySport lists £79,000) |
| HUL | Ömür | £35,000 | bet365 News July estimate (low confidence) |
| HUL | McBurnie | £30,000 | Reported estimate; new contract signed September 2026, new wage not yet reported |
| HUL | Butland | £30,000 | Reported estimate (unconfirmed; SalarySport lists £25,000) |
| HUL | Slater | £12,500 | Reported estimate; new contract signed September 2026, new wage not yet reported |
| IPS | Palacios | £100,000 | Reported estimate (unconfirmed; SalarySport lists £124,000) |
| IPS | Enciso | £60,000 | Reported estimate; signed permanently August 2026, wage not yet reported |
| IPS | Fatawu | £40,000 | Reported estimate (unconfirmed; SalarySport lists £43,000) |
| IPS | Núñez | £30,000 | Reported estimate (unconfirmed; SalarySport lists £27,000) |
| NFO | Kalimuendo | £60,000 | Spotrac Forest estimate (low confidence) |
| SUN | E.Le Fée | £75,000 | Reported estimate; new contract signed September 2026, new wage not yet reported |
| SUN | Roefs | £35,000 | Reported estimate; new contract to 2031 signed in 2026, new wage not yet reported |

### Changes to existing rows

None yet.

## Still to do

1. Research the 94 fringe players (about five batches of 20).
2. Re-research the flagged existing rows above, plus every existing row that cites a Capology player profile for a player who moved club in 2026.
3. Light second-source check on the remaining rows, highest earners first.
4. Second pass on the 20 held-back regulars if a better source appears (The National's club salary lists are the best candidate, but thenationalnews.com is blocked from the cloud environment).
5. Rebuild, render, spot-check pages, then deploy.
