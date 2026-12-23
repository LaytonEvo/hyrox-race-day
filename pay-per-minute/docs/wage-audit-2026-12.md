# Wage audit, December 2026

Working record for "all players in, every wage checked" (PROGRESS.md, Next up 1). **Not finished**: see "Still to do".
All wages are reported estimates. Nothing here uses SalaryLeaks, and nothing is guessed.

## Where it stands (after turn 3, 3 December 2026)

- FPL players with 1+ league minutes this season: 464. In `wages.csv` at the start: 311 rows. Now: 402 rows after the merge below.
- Coverage: all 162 missing players researched once: **87 added**, **69 held back** (reasons below), **6 have left the league**.
- Audit: all 311 original rows checked once against the current club wage lists. **194 confirmed**, **78 corrected**, **11 relabelled** (figure unchanged, better source), **11 proposed changes not applied** (evidence too thin), **28 doubtful but kept** (no reliable replacement).

## How figures were accepted

- No major outlet (BBC, Sky, Guardian, Athletic) reported a wage for any of the 68, so every figure is an estimate from Capology, Spotrac, Salarysport or a club wage list.
- Capology and Spotrac were nearly always identical, so they are treated as one source, not two.
- Salarysport proved erratic: its club pages and player pages disagree with each other (Harry Wilson £110,000 and £76,000; Steur £48,000 and £5,600). So a Salarysport figure alone was not enough to add a player, and Salarysport alone disagreeing with Capology/Spotrac was not enough to block one when the Capology/Spotrac figure was a current 2026/27 entry that fits the player's history.
- Added: a 2026/27 Capology or Spotrac figure for the current club with no other outlet more than about 30% away, or a Salarysport figure backed by a second list within 15%.
- Held back: figures that look stale (old club, pre-promotion, 2025/26 page), placeholders, sources a factor of about two apart, or Salarysport-only figures.
- Capology's player profile pages are often stale after a 2026 transfer (still showing the old club); its club pages are more current. This matters for the audit of existing rows.
- Agents read Capology, Spotrac, FBref and bet365 from search snippets (the sites cannot be fetched from the cloud environment); Salarysport pages were fetched directly.

## Added: regulars (48)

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

## Added: fringe players (39)

| Team | Player (FPL name) | Weekly | Source | Second source / notes |
|---|---|---|---|---|
| ARS | Mosquera | £55,000 | [Capology estimate, 2026/27](https://www.capology.com/player/cristhian-mosquera-38165/) | The National, Arsenal salaries 2026/27: £55,000 https://www.thenationalnews.com/sport/football/2026/07/30/arsenal-salaries-202627-declan-rice-and-kai-havertz-on-big-money-but-bukayo-saka-is-top-earner/ ; Salarysport 2026/27 club page: £62,000 https://salarysport.com/football/premier-league/arsenal-f.c./ |
| ARS | Zubimendi | £75,000 | [The National, Arsenal salaries 2026/27](https://www.thenationalnews.com/sport/football/2026/07/30/arsenal-salaries-202627-declan-rice-and-kai-havertz-on-big-money-but-bukayo-saka-is-top-earner/) | bet365 News 2026 Arsenal guide: £90,000 https://news.bet365.com/en-gb/article/arsenal-salaries-and-player-wages-premier-league/2026071414114171507 ; Salarysport 2026/27 club page: £220,000 (its player page says £140,000) https://salarysport.com/football/premier-league/arsenal-f.c./ |
| ARS | Arrizabalaga | £60,000 | [The National, Arsenal salaries 2026/27](https://www.thenationalnews.com/sport/football/2026/07/30/arsenal-salaries-202627-declan-rice-and-kai-havertz-on-big-money-but-bukayo-saka-is-top-earner/) | bet365 News 2026 Arsenal guide: £60,000 https://news.bet365.com/en-gb/article/arsenal-salaries-and-player-wages-premier-league/2026071414114171507 ; Salarysport 2026/27 club page: £100,000 https://salarysport.com/football/premier-league/arsenal-f.c./ |
| AVL | M.Bizot | £45,000 | [Capology estimate, 2026/27](https://www.capology.com/player/marco-bizot-33307/) | Salarysport 2026/27 club page: £34,000 https://salarysport.com/football/premier-league/aston-villa/ |
| AVL | Abraham | £140,000 | [Capology estimate, 2026/27](https://www.capology.com/player/tammy-abraham-35705/) | Salarysport 2026/27 club page: £130,000 https://salarysport.com/football/premier-league/aston-villa/ |
| AVL | Garnacho | £110,000 | [Capology estimate, 2026/27 (Chelsea wage; on loan at Villa)](https://www.capology.com/player/alejandro-garnacho-38169/) | bet365 News Villa wage table: £120,000 https://news.bet365.com/en-gb/article/aston-villa-salaries-and-player-wages/2025070814594864990 ; Salarysport 2026/27 club page: £93,000 https://salarysport.com/football/premier-league/aston-villa/. On loan from Chelsea |
| BHA | Svoboda | £30,000 | [bet365 News club wage list, 2026/27](https://news.bet365.com/en-gb/article/brighton-salaries-and-player-wages-premier-league/2026072015185995537) | Salarysport 2026/27 club page: £34,000 https://salarysport.com/football/premier-league/brighton-&-hove-albion/ |
| BHA | Minteh | £50,000 | [bet365 News club wage list, 2026/27](https://news.bet365.com/en-gb/article/brighton-salaries-and-player-wages-premier-league/2026072015185995537) | Salarysport 2026/27 club page: £61,000 (its player page: £37,000) https://salarysport.com/football/premier-league/brighton-&-hove-albion/ |
| BOU | Brooks | £80,000 | [bet365 News Bournemouth wage list (updated for 2026 signings)](https://news.bet365.com/en-gb/article/bournemouth-salaries-and-player-wages/2025070816213362248) | Salarysport 2026/27 club page: £72,000 https://salarysport.com/football/premier-league/afc-bournemouth/ |
| BOU | Gannon-Doak | £30,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/player/_/id/94530/ben-doak) | Salarysport 2026/27 club page: £63,000 (player page £43,000) https://salarysport.com/football/premier-league/afc-bournemouth/ |
| BOU | Adli | £70,000 | [bet365 News Bournemouth wage list (updated for 2026 signings)](https://news.bet365.com/en-gb/article/bournemouth-salaries-and-player-wages/2025070816213362248) | Capology player page: £60,000 (labelled 2025-26) https://www.capology.com/player/amine-adli-36656/ ; Salarysport 2026/27 club page: £88,000 https://salarysport.com/football/premier-league/afc-bournemouth/ |
| BOU | Rodríguez | £35,000 | [bet365 News Bournemouth wage list (updated for 2026 signings)](https://news.bet365.com/en-gb/article/bournemouth-salaries-and-player-wages/2025070816213362248) | Salarysport 2026/27 club page: £45,000 https://salarysport.com/football/premier-league/afc-bournemouth/ |
| BOU | Diakité | £90,000 | [Capology estimate, 2026/27](https://www.capology.com/club/bournemouth/salaries/) | Salarysport 2026/27 club page £83,000 https://salarysport.com/football/premier-league/afc-bournemouth/ |
| BOU | Tóth.A | £40,000 | [Capology estimate, 2026/27](https://www.capology.com/club/bournemouth/salaries/) | Salarysport 2026/27 club page £48,000 https://salarysport.com/football/premier-league/afc-bournemouth/ |
| BRE | Carvalho | £40,000 | [Capology estimate, 2026/27](https://www.capology.com/player/fabio-carvalho-37498/) | Spotrac 2026-27 Brentford payroll £45,000 https://www.spotrac.com/epl/brentford-fc/payroll; Salarysport 2026/27 club page £57,000 https://salarysport.com/football/premier-league/brentford/ |
| BRE | Henry | £50,000 | [Capology estimate (current contract)](https://www.capology.com/player/rico-henry-35619/) | Salarysport 2026/27 club page £48,000 https://salarysport.com/football/premier-league/brentford/ |
| CHE | Quenda | £90,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/chelsea-fc/payroll/_/year/2026) | Salarysport 2026/27 club page £61,000 https://salarysport.com/football/premier-league/chelsea-f.c./ |
| CHE | Barco | £110,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/chelsea-fc/payroll/_/year/2026) | Salarysport 2026/27 club page £87,000 https://salarysport.com/football/premier-league/chelsea-f.c./ |
| COV | Hamer | £40,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/coventry-city/payroll/_/year/2026) | Salarysport 2026/27 club page £39,000 https://salarysport.com/football/premier-league/coventry-city/ |
| COV | Kesler-Hayden | £25,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/coventry-city/payroll/_/year/2026) | Salarysport 2026/27 club page £22,000 https://salarysport.com/football/premier-league/coventry-city/ |
| COV | Latibeaudiere | £15,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/coventry-city/payroll/_/year/2026) | Salarysport 2026/27 club page £12,000 https://salarysport.com/football/premier-league/coventry-city/ |
| CRY | Guessand | £80,000 | [Spotrac payroll, 2026/27 (Aston Villa wage; on loan at Palace)](https://www.spotrac.com/epl/crystal-palace/payroll) | Salarysport 2026/27 club page £54,000 https://salarysport.com/football/premier-league/crystal-palace/. On loan from Aston Villa |
| CRY | Chadi Riad | £35,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/crystal-palace/payroll) | Salarysport 2026/27 club page £42,000 https://salarysport.com/football/premier-league/crystal-palace/ |
| CRY | Chilwell | £80,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/crystal-palace/payroll) | Salarysport 2026/27 club page £68,000 https://salarysport.com/football/premier-league/crystal-palace/ |
| CRY | Hughes | £60,000 | [Capology estimate (current contract)](https://www.capology.com/player/will-hughes-34806/) | Salarysport 2026/27 club page £56,000 https://salarysport.com/football/premier-league/crystal-palace/ |
| CRY | Gozo | £20,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/crystal-palace/payroll) | Salarysport 2026/27 club page £25,000 https://salarysport.com/football/premier-league/crystal-palace/ |
| EVE | Nørgaard | £70,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/everton-fc/payroll) | Salarysport 2026/27 club page £77,000 https://salarysport.com/football/premier-league/everton-f.c./ |
| FUL | Cairney | £35,000 | [Capology estimate; one-year extension January 2026](https://www.capology.com/player/tom-cairney-33258/) | Salarysport Fulham 2026/27 club page: £52,000/wk (player page £47,000), https://salarysport.com/football/premier-league/fulham/ |
| HUL | McNair | £12,500 | [bet365 News Hull wages, July 2026](https://news.bet365.com/en-gb/article/hull-city-salaries-and-player-wages-premier-league/2026072311471311988) | Salarysport Hull 2026/27 club page: £15,000/wk, https://salarysport.com/football/premier-league/hull-city/ |
| IPS | Furlong | £27,500 | [bet365 News Ipswich wages, July 2026](https://news.bet365.com/en-gb/article/ipswich-town-salaries-and-player-wages-premier-league/2026072311024223856) | Salarysport player page: £27,000/wk, https://salarysport.com/football/player/darnell-furlong/ (its club page says £37,000) |
| IPS | McAteer | £20,000 | [Capology estimate, 2026/27](https://www.capology.com/player/kasey-mcateer-37217/) | Salarysport player page: £30,000/wk, https://salarysport.com/football/player/kasey-mcateer/ (its club page says £35,000) |
| LEE | James | £75,000 | [Capology estimate (current contract)](https://www.capology.com/player/daniel-james-35744/) | Salarysport Leeds 2026/27 club page: £67,000/wk, https://salarysport.com/football/premier-league/leeds-united/ |
| LEE | Gruev | £15,000 | [Capology estimate, 2026/27](https://www.capology.com/player/ilia-gruev-36652/) | bet365 News Leeds Premier League list (July 2026, citing Capology): £15,000/wk, https://news.bet365.com/en-gb/article/leeds-united-salaries-and-player-wages-premier-league/2026072310114762496 |
| LIV | Tsimikas | £75,000 | [The National, Liverpool salaries 2026/27](https://www.thenationalnews.com/sport/football/2026/08/25/liverpool-salary-202627/) | Salarysport 2026/27 club page £130,000 (its player page says £110,000) https://salarysport.com/football/premier-league/liverpool-f.c./ |
| MCI | Vitor Reis | £40,000 | [The National, Man City salaries 2026/27](https://www.thenationalnews.com/sport/football/2026/08/25/manchester-city-player-salaries-erling-haaland-leads-the-way-by-a-distance-in-202627/) | Salarysport 2026/27 club page £57,000 https://salarysport.com/football/premier-league/manchester-city-f.c./; Spotrac 2025-26 payroll £40,000 (£2,080,000 a year, to 2029) https://www.spotrac.com/epl/manchester-city-fc/payroll |
| NFO | Netz | £35,000 | [Spotrac payroll; contract signed February 2026](https://www.spotrac.com/epl/nottingham-forest-fc) | Salarysport 2026/27 club page £40,000 https://salarysport.com/football/premier-league/nottingham-forest/; Capology player page £35,000 https://www.capology.com/player/luca-netz-37756/ |
| NFO | Dominguez | £35,000 | [Capology estimate, 2026/27](https://www.capology.com/player/nicolas-dominguez-35974/) | Salarysport 2026/27 club page £59,000 https://salarysport.com/football/premier-league/nottingham-forest/; Spotrac 2025-26 £35,000 https://www.spotrac.com/epl/nottingham-forest-fc |
| TOT | Bergvall | £60,000 | [Capology estimate, 2026/27](https://www.capology.com/player/lucas-bergvall-38750/) | Salarysport 2026/27 club page £85,000 https://salarysport.com/football/premier-league/tottenham-hotspur-f.c./; TEAMtalk contract list £60,000 (2025/26) https://www.teamtalk.com/tottenham-hotspur/the-key-contract-details-every-tottenham-first-team-player-expiry-dates-weekly-wages-agents |
| TOT | Davies | £80,000 | [Capology estimate (current contract)](https://www.capology.com/player/ben-davies-34083/) | Salarysport 2026/27 club page £85,000 https://salarysport.com/football/premier-league/tottenham-hotspur-f.c./; TEAMtalk £80,000 https://www.teamtalk.com/tottenham-hotspur/spurs-wages-top-10-highest-paid-players |

Fringe rows to treat with care: **Garnacho** and **Guessand** are on loan (parent-club wage shown; Villa reportedly want to end Garnacho's loan in January). **Henry, Hughes, James, Davies, Netz, McNair, Furlong** use a figure first published for 2025/26 on a contract that has not changed. **Gannon-Doak, Dominguez, Bergvall, Tsimikas, Vitor Reis**: Salarysport differs by more than 30%. **Zubimendi**: The National £75,000, bet365 News £90,000.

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

## Researched but not added (49 fringe players)

Mostly academy players and new signings for whom the only figure is Salarysport's, which is not reliable on its own.

| Team | Player (FPL name) | Minutes | Best figure seen | Why not added |
|---|---|---|---|---|
| ARS | Dowman | 29 | £35,000 | Capology £35,000 is his professional deal, which only starts on his 17th birthday (31 December 2026); he is a scholar until then. Add in January |
| AVL | Ruggeri | 158 | none | No usable 2026/27 figure. bet365 table snippet lists £120,000 (the URL is dated July 2025 but the table includes 2026 signings, so it has been updated; snippet only). Salarysport club page £89,000, Salarysport player page... |
| AVL | Madjo | 52 | £5,500 | Only Salarysport lists him (£5,500), and it looks auto-generated. No Capology, Spotrac, bet365 or press figure found. A blog (iconpolls) quotes a video-game figure: ignored. Treat as effectively unknown. |
| AVL | Bogarde | 16 | £30,000 | Salarysport club page £30,000 but its own player page says £8,000 (pre-April-2025 contract, as does Capology-based 2024-25 data of £416,000 a year). No current Capology/Spotrac figure seen (Spotrac lists a 2025 extension, no... |
| BHA | Hadjam | 57 | £33,000 | Only Salarysport gives a figure (£33,000, contract to 2031). Not in the bet365 2026/27 Brighton table; no Capology or Spotrac figure seen. |
| BHA | Osman | 53 | £30,000 | Conflicting. Two search summaries of the same bet365 page gave £30,000 and £20,000, so the snippet reading is unreliable; Salarysport says £16,000. Spotrac shows a 2025-26 figure of 2.34m a year (currency unclear in snippet;... |
| BHA | David | 23 | £2,800 | Stale and almost certainly not his real pay: the £2,800 is Salarysport's figure from his Union SG contract. Capology's page for him is paywalled. No Brighton wage reported anywhere. I would treat this as 'none' for publishing... |
| BHA | Yohanna | 12 | £40,000 | 2026/27 figures for the current club, but they conflict by 2x (bet365 £40,000 snippet v Salarysport £20,000) and no Capology/Spotrac figure was found. Club said terms undisclosed. |
| BHA | Azeez | 11 | £45,000 | bet365 News £45,000, but the list is dated before he signed; Salarysport £37,000; Capology still shows his Millwall wage |
| BHA | O'Riley | 10 | £75,000 | Conflicting. bet365 2026/27 table snippet £75,000; Salarysport £55,000 / £49,000; Capology-based 2024-25 figures were £50,000 to £65,000 and Spotrac 2024-25 £50,000. No current Capology figure seen. Several content-farm 'leak'... |
| BOU | Jebbison | 31 | £30,000 | Sources conflict: Capology club page and Spotrac multi-year table £30,000/wk (£1.56m); Spotrac 2026-27 payroll table and Salarysport £20,000/wk. Labelled 2026/27 for Bournemouth but unresolved, hence low. Loan status this season... |
| BOU | Sanchez | 18 | £45,000 | 2026/27 figure for current club, but sources conflict badly: Capology £45,000/wk (£2.34m, and it shows expiry 2027, which is wrong: deal runs to 2031), Spotrac payroll about £48,000 (£2.5m/52, my conversion), Salarysport £80,000.... |
| BOU | Soler | 6 | £30,000 | Capology snippet (£30,000) had the first name cut off; Spotrac shows £20,000 |
| CHE | Nicoll-Jazuli | 3 | £1,400 | 16-year-old on a scholarship deal agreed July 2026 (David Ornstein, via footballtransfers.com); expected to sign professional terms when he turns 17 in January 2027. No press or Capology/Spotrac wage. The £1,400 Salarysport... |
| CRY | Ahanor | 160 | £20,000 | On loan from Atalanta for 2026/27; Chelsea have agreed to sign him in 2027 (ESPN, theScore). Spotrac lists £20,000/wk (£1.04m) with no expiry, the same placeholder-looking figure as Osorio. No Atalanta wage or press figure found. |
| CRY | Osorio | 90 | £20,000 | On loan from Midtjylland. Spotrac £20,000/wk with no expiry (placeholder-looking); Salarysport £7,500 (probably his Midtjylland wage). Sources conflict badly; no press figure. An emol.com article (2 Sept 2026) appears to discuss... |
| EVE | Alcaraz | 23 | £25,000 | Sources conflict badly: Spotrac £25,000/wk (£1.3m, expiry 2027) and Capology English profile £25,000 (other-language Capology profiles £20,000) against Salarysport £57,000. No press wage figure found. |
| FUL | Larsson | 155 | £46,800 | On loan from Eintracht Frankfurt; only a converted euro figure (about £46,800) with no season stated |
| FUL | J.Cuenca | 90 | £25,000 | Capology £25,000 against Salarysport £60,000 |
| FUL | Kevin | 75 | £70,000 | No Capology or Spotrac figure surfaced. Salarysport's club page says £70,000 but its own player page says £60,000; TransferFeed implies about £50,000. Sources disagree by up to 40%. Figure is labelled 2026/27 for Fulham but is... |
| FUL | Ángel | 19 | £21,000 | Only Salarysport gives a figure (£21,000). No Capology, Spotrac or press wage found. Labelled 2026/27 for Fulham but aggregator-only. |
| HUL | Gelhardt | 128 | £15,000 | Capology says £15,000/wk for 2026-27 but lists him as a Leeds player, i.e. the old Leeds contract; he signed a new Hull deal in August 2026, so this is STALE. Yorkshire Evening Post noted matching his Leeds terms would be a... |
| HUL | Morita | 106 | £39,000 | Salarysport's club page says £39,000 but another Salarysport page says £26,000. Capology profile exists but the figure is behind its paywall. No other source. |
| HUL | Vaz | 50 | £24,800 | On loan: parent-club wage. FootMercato gives EUR 1.5m/yr at Roma (/52 x0.86 = about £24,800/wk); Salarysport gives £44,000. They conflict by about 75%. The only other figure seen was on SalaryLeaks and was ignored. Not a reliable... |
| HUL | Hjertø-Dahl | 30 | £33,000 | Only Salarysport gives a figure. No Capology, Spotrac or press wage found. |
| HUL | Mouzakitis | 18 | £28,000 | Only Salarysport gives a figure (£28,000 on both club and player pages). No Capology, Spotrac or press wage found. |
| HUL | Ansah | 6 | £45,000 | Salarysport's own pages disagree badly (£45,000 on the club page, about £21,000 implied by its US page). No Capology, Spotrac or press wage found. |
| IPS | Akpom | 124 | £57,000 | Sources conflict badly. Capology's £26,000 is the 2025-26 loan-era figure (expiry shown as June 2026) and predates the permanent contract. Salarysport says £57,000 on its club page and £80,000 on its player page. He was reported... |
| IPS | Matusiwa | 48 | £30,000 | Capology/bet365 £30,000 is a 2025/26 (Championship) figure; Salarysport £43,000 |
| IPS | Walle Egeli | 19 | £15,000 | bet365 £15,000 is a 2025/26 (Championship) figure; Salarysport £20,000 or more |
| LEE | Bard | 161 | £17,000 | On loan, so the parent-club (Nice) wage is what is wanted; none found. Only Salarysport gives a figure (£17,000 under Leeds). |
| LEE | Bahoya | 11 | £21,000 | On loan with an obligation to buy. Only Salarysport gives a figure (£21,000 under Leeds); no Capology, Spotrac or press wage found. |
| LIV | Koumas | 148 | £7,200 | Only Salarysport gives a figure and its pages disagree (£7,200 v £5,000). He is not on The National's 2026/27 Liverpool list, which stops at £25,000/wk. No Capology or Spotrac figure surfaced. |
| MCI | Lewis | 101 | £25,000 | The National lists £25,000 for 2026/27 and Spotrac 2025-26 shows the same, but £25,000 is the figure the Daily Star reported for his 2023 contract; he signed a new five-year deal to 2030 in September 2025, so it is probably... |
| MCI | Allan | 41 | £59,000 | Salarysport only (aggregator; never medium alone). It is a 2026/27 figure for the current club. No Capology/Spotrac/press wage figure found; transfer reports give only fee and contract length. |
| MCI | McAidoo | 32 | £13,000 | Salarysport only and its own pages disagree (£13,000 vs £2,700). Looks auto-generated. No Capology/Spotrac figure found. |
| MCI | Braithwaite | 1 | £6,000 | Salarysport only, and the fetched page (£6,000) disagrees with a search snippet of it (£3,000). No Capology/Spotrac figure found. |
| MUN | Lacey | 66 | £3,100 | Salarysport only and its pages disagree (£3,100 vs £1,600; contract end 2029 vs 2027). No Capology/Spotrac or press figure found. (A SalaryLeaks figure appeared in results and was ignored.) |
| NEW | Touré | 118 | none | No figure given because the only source contradicts itself: Salarysport club page £120,000, its player page £28,000 (contract to 2029). No Capology/Spotrac or press wage figure found in search snippets. |
| NEW | Bamba | 34 | none | No figure given: Salarysport club page says £53,000 but its player page says £100 a week, clearly a placeholder. No Capology/Spotrac or press wage figure found. |
| NFO | I.Sangaré | 170 | £75,000 | STALE: he signed a new contract to June 2029 on 28 July 2026 (terms undisclosed). Capology's £75,000 is labelled 2025-26 and still shows a 2028 expiry, so it predates the new deal. One report on the extension quoted an annual... |
| SUN | Fofana | 145 | none | No figure given: the fetched Salarysport club page read £69,000 but search snippets of Salarysport's Sunderland table and player page say £16,000 (about $21,280). Neither is reliable for a club-record signing. No Capology/Spotrac... |
| SUN | Methalie | 108 | none | No figure given: fetched Salarysport club page read £67,000, another Salarysport page says £844 a week (carried over from Toulouse). No Capology/Spotrac or press wage figure found. |
| SUN | Tutierov | 83 | £7,600 | Salarysport only; looks auto-generated. No other source found. Join date not researched. |
| SUN | Jocelin.T | 25 | £15,000 | Salarysport only (consistent across its pages at £15,000) so capped at low. No Capology/Spotrac figure seen. |
| SUN | J.Angulo | 9 | £15,000 | Salarysport only. Do not confuse with Nilson Angulo (Capology £25,000) or Capology's 'Juan Angulo' profile, which is a 36-year-old Colombian defender. No press wage figure found. |
| SUN | Mundle | 1 | £10,000 | bet365 £10,000 may be from the July 2025 list; Salarysport £21,000 to £28,000 |
| TOT | Williams-Barnett | 91 | £19,000 | Salarysport only; looks auto-generated. PA reported in November 2026 that he has agreed a new long-term deal, terms unknown, so any figure may already be out of date. |
| TOT | Tosin | 75 | £77,000 | The £77,000 is a 2026/27 figure for Spurs but Salarysport only. Capology's player page (£120,000, £6.24m a year) still shows Chelsea, so it is his OLD wage. No report of his Spurs terms found. |

## Left the league (6; not added, `build.py` skips departed players)

| Team | Player | Minutes | FPL note |
|---|---|---|---|
| CHE | Sánchez | 90 | Has joined Como on loan for the rest of the season |
| EVE | Beto | 31 | Has joined Fiorentina permanently |
| HUL | Drameh | 65 | Has joined Genoa permanently |
| HUL | Millar | 50 | Has joined Birmingham on loan for the rest of the season |
| NEW | Woltemade | 19 | Has joined Juventus on loan for the rest of the season |
| TOT | Moore | 89 | Has joined FC Köln on loan for the rest of the season |

## Audit of the 311 existing rows

### Script flags (turn 1; figures shown are those before the audit)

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

### How the audit was done (turn 3)

Every original row was compared, club by club, with Capology's 2026/27 club page, Spotrac's 2026-27 payroll and Salarysport's club page, and flagged rows were searched individually. Capology, Spotrac, FBref and bet365 News were read from search-result snippets, because those sites cannot be fetched from the cloud environment; no figure was confirmed on the page itself.

Main finding: Capology and Spotrac have raised many 2026/27 figures since the July and August snapshots most rows were taken from. For Chelsea, Capology's weekly wage bill went from £2,845,500 (17 August) to £3,595,500, and the gap matches the sum of the individual increases. Forest's went from £1,520,500 to £1,807,750. Rows were corrected where the current lists were seen in at least two sources or two searches, or where the old row was stale, unsourced or Salarysport-only and a current list gave a figure. No major outlet figure was found for any change except where noted.

### Changes to existing rows (78)

| Team | Player | Old | New | New source | Why |
|---|---|---|---|---|---|
| ARS | Saliba | £250,000 | £270,000 | [Capology/Spotrac estimate, 2026/27](https://www.capology.com/club/arsenal/salaries/) | Capology 2026-27 club table £270k; Spotrac 2026-27 payroll £270k; bet365 (Jul) £250k; Salarysport £220k. Row cites an older Capology profile snapshot; both current club lists now show £270k (8% higher). |
| ARS | Ødegaard | £240,000 | £260,000 | [Capology/Spotrac estimate, 2026/27](https://www.capology.com/player/martin-odegaard-36146/) | Capology profile fixed £260k (+£78k max bonus); Spotrac 2026 £13.52m = £260k; The National/bet365 (Jul) £240k; Salarysport £225k. Row's own source (Capology profile) now shows £260k and Spotrac agrees. |
| ARS | Gabriel | £150,000 | £180,000 | [Capology/Spotrac estimate, 2026/27](https://www.capology.com/club/arsenal/salaries/) | Capology 2026-27 club table £180k; Spotrac 2026 £9.36m = £180k; Salarysport £190k; The National (Jul) £150k. Both current club lists give £180k (20% above the TEAMtalk estimate in the row). |
| ARS | Madueke | £150,000 | £160,000 | [Capology estimate, 2026/27](https://www.capology.com/player/noni-madueke-37325/) | Capology profile (two separate searches): 2026-27 fixed £160k (£8.32m) + up to £48k bonus; Salarysport £100k. Spotrac figure not seen. Row's own source (Capology profile) now shows £160k for 2026/27. Small change, Capology only. |
| ARS | Merino | £130,000 | £140,000 | [Capology/Spotrac estimate, 2026/27](https://www.capology.com/club/arsenal/salaries/) | Capology 2026-27 club table £140k; Spotrac 2026 £7.28m = £140k; Salarysport £140k. All three current lists show £140k; row cites an older Capology snapshot. |
| ARS | Calafiori | £120,000 | £140,000 | [Capology/Spotrac estimate, 2026/27](https://www.capology.com/player/riccardo-calafiori-37395/) | Capology profile 'currently £140,000 gross per week'; Spotrac 2026 £7.28m = £140k; Salarysport £63k. Row's own source (Capology profile) now shows £140k and Spotrac agrees. |
| ARS | J.Timber | £90,000 | £120,000 | [Capology/Spotrac estimate, 2026/27; new contract agreed November 2026, wage not reported](https://www.capology.com/club/arsenal/salaries/) | Capology 2026-27 club table £120k; Spotrac 2026 £6.24m = £120k; Salarysport £110k; one Capology profile snippet and Goal still £90k (old deal); De Telegraaf via Goal.... £90k is the superseded deal. Both current club lists show £120k; it is not certain that this is the new-contract wage, so the source text should still say the new deal's wage is unreported. Medium... |
| ARS | Hincapie | £65,000 | £120,000 | [Capology/Spotrac estimate, 2026/27](https://www.capology.com/club/arsenal/salaries/) | Capology 2026-27 club table £120k (£6.24m); Spotrac 2026 £6.24m = £120k; Salarysport £150k; FootballTransfers (Feb 2026, pre-deal) about £100k. bet365 July figure (£65k) looks like his loan-season/Leverkusen wage; both current club lists give £120k after the permanent deal. |
| BHA | F.Kadıoğlu | £87,500 | £95,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/brighton-hove-albion/payroll/_/year/2026) | Spotrac 2026-27 £95k (expiry 2029) and FBref 2026-27 £95k, seen in two separate searches; Capology player profile still £87.5k; Salarysport £59k. Row cites the Capology player profile; the current 2026-27 club lists show £95k. Small (9%) difference, medium confidence: figures read from search snippets, pages not fetchable. |
| BHA | Mitoma | £80,000 | £90,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/brighton-hove-albion/payroll/_/year/2026) | Spotrac 2026-27 £90k and FBref 2026-27 £90k (two searches); one snippet of the Capology profile also £90k; Goal/Capology older articles £80k; Salarysport £100k. £80k is the older Capology figure; current 2026-27 lists show £90k. Medium confidence (snippets only). |
| BHA | Gomez | £25,000 | £60,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/brighton-hove-albion/payroll/_/year/2026) | Spotrac 2026-27 £60k (contract to 2032) and FBref 2026-27 £60k, seen in two searches; Capology player profile £25k; Salarysport £65k. Row is a low-confidence figure from a stale Capology profile; current 2026-27 club lists give £60k and a contract to 2032 (suggests a new deal). Medium confidence (snippets). |
| BHA | Yalcouyé | £15,000 | £25,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/brighton-hove-albion/payroll/_/year/2026) | Spotrac 2026-27 £25k (expiry 2029) and FBref 2026-27 £25k, two searches; Spotrac 2024 loan-era figure £15k; Salarysport £9.5k. £15k looks like the older loan-era figure; current 2026-27 lists show £25k. Medium confidence (snippets). |
| BOU | Adams | £60,000 | £80,000 | [Capology/Spotrac estimate, 2026/27](https://www.spotrac.com/epl/afc-bournemouth/payroll/_/year/2026) | Capology 2026-27 club table £80k (to 2028); Spotrac 2026-27 £4.16m = £80k (2025-26 was £60k); Salarysport £62k. £60k is the 2025/26 figure; both current club lists show £80k. |
| BOU | Cook | £60,000 | £80,000 | [Capology/Spotrac estimate, 2026/27](https://www.spotrac.com/epl/afc-bournemouth/payroll/_/year/2026) | Capology 2026-27 club table £80k; Spotrac 2026-27 £4.16m = £80k (2025-26 was £60k); Salarysport £70k. £60k is the 2025/26 figure; both current club lists show £80k. |
| BOU | Smith | £40,000 | £60,000 | [Capology/Spotrac estimate, 2026/27](https://www.spotrac.com/epl/afc-bournemouth/payroll/_/year/2026) | Capology 2026-27 club table £60k (to 2027); Spotrac 2026-27 £3.12m = £60k; Salarysport £53k. Spotrac notes one-year extension Feb 2026. Both current club lists show £60k after his February 2026 extension. |
| BRE | Thiago | £110,000 | £75,000 | [Capology estimate, 2026/27 (via Football Whispers)](https://footballwhispers.com/blog/premier-league-wages-2026-27-highest-paid-players-at-every-club/) | Capology 2026-27 £75k (Football Whispers, updated 17 Aug 2026, joint top earner with Damsgaard); Salarysport £77k; Spotrac shows pre-extension £50k. Row's £110k comes from a weak site (iconpolls) and the source text admits doubt. Capology's 2026/27 figure after the February 2026 extension is £75k, and Salarysport agrees. |
| CHE | Rogers | £150,000 | £280,000 | [Capology estimate, 2026/27](https://www.capology.com/club/chelsea/salaries/) | Capology club page £280k (top earner); FBref £280k; bet365 £280k; legit.ng £280k; HITC 'absolute minimum £200,000 per week'; The National 2 Aug £150k; Salarysport £220k. Capology revised its Chelsea 2026-27 list upward after the August snapshots (The National 2 Aug, Football Whispers 17 Aug: wage bill £2,845,500/wk; Capology club page now £3,595,500/wk, +£750k, which... |
| CHE | Caicedo | £180,000 | £250,000 | [Capology estimate, 2026/27](https://www.capology.com/club/chelsea/salaries/) | Capology club page £250k; FBref 2026-27 £250k; bet365 £250k; The National Aug 2026 £180k; Salarysport £250k. Capology revised its Chelsea 2026-27 list upward after the August snapshots (The National 2 Aug, Football Whispers 17 Aug: wage bill £2,845,500/wk; Capology club page now £3,595,500/wk, +£750k, which... |
| CHE | James | £200,000 | £230,000 | [Capology estimate, 2026/27](https://www.capology.com/club/chelsea/salaries/) | Capology/FBref and Spotrac 2026-27 £230k (contract to 2032), bet365 same; Capology in Aug 2026 £200k (Football Whispers, The National); Salarysport £250k. Capology revised its Chelsea 2026-27 list upward after the August snapshots (The National 2 Aug, Football Whispers 17 Aug: wage bill £2,845,500/wk; Capology club page now £3,595,500/wk, +£750k, which... |
| CHE | Fofana | £200,000 | £220,000 | [Capology estimate, 2026/27](https://www.capology.com/club/chelsea/salaries/) | Spotrac 2026-27 £220k (to 2029); Capology profile snippet £220k; Capology ranking $291,218 (=£220k); one older FBref snippet £200k; Salarysport £200k. Capology revised its Chelsea 2026-27 list upward after the August snapshots (The National 2 Aug, Football Whispers 17 Aug: wage bill £2,845,500/wk; Capology club page now £3,595,500/wk, +£750k, which... |
| CHE | Neto | £160,000 | £220,000 | [Capology estimate, 2026/27](https://www.capology.com/club/chelsea/salaries/) | FBref 2026-27 £220k; bet365 £220k; The National Aug 2026 and Spotrac 2025-26 £160k; Salarysport £150k. Capology revised its Chelsea 2026-27 list upward after the August snapshots (The National 2 Aug, Football Whispers 17 Aug: wage bill £2,845,500/wk; Capology club page now £3,595,500/wk, +£750k, which... |
| CHE | Palmer | £130,000 | £220,000 | [Capology estimate, 2026/27](https://www.capology.com/club/chelsea/salaries/) | bet365 £220k; FBref 2026-27 £220k; Capology ranking $291,218 (=£220k); The National Aug 2026 £130k; Salarysport £200k. Capology revised its Chelsea 2026-27 list upward after the August snapshots (The National 2 Aug, Football Whispers 17 Aug: wage bill £2,845,500/wk; Capology club page now £3,595,500/wk, +£750k, which... |
| CHE | João Pedro | £80,000 | £200,000 | [Capology estimate via bet365 News, 2026/27 (new contract Aug 2026)](https://news.bet365.com/en-gb/article/chelsea-salaries-and-player-wages-premier-league/2026072015441949475) | bet365 (Capology data) £200k; Sports Mole: previous deal about £125k, extension 'closer to top earners at £200,000'; The National/TEAMtalk £125k (old deal); Salarysport.... Capology revised its Chelsea 2026-27 list upward after the August snapshots (The National 2 Aug, Football Whispers 17 Aug: wage bill £2,845,500/wk; Capology club page now £3,595,500/wk, +£750k, which... |
| CHE | Hato | £120,000 | £130,000 | [Capology estimate via bet365 News, 2026/27](https://news.bet365.com/en-gb/article/chelsea-salaries-and-player-wages-premier-league/2026072015441949475) | bet365 (Capology data) £130k, seen in two searches; The National Aug £120k; Salarysport £100k. Capology revised its Chelsea 2026-27 list upward after the August snapshots (The National 2 Aug, Football Whispers 17 Aug: wage bill £2,845,500/wk; Capology club page now £3,595,500/wk, +£750k, which... |
| CHE | Estêvão | £60,000 | £120,000 | [Capology estimate, 2026/27](https://www.capology.com/club/chelsea/salaries/) | bet365 £120k; FBref 2026-27 £120k; The National Aug £60k; Salarysport £72k. Capology revised its Chelsea 2026-27 list upward after the August snapshots (The National 2 Aug, Football Whispers 17 Aug: wage bill £2,845,500/wk; Capology club page now £3,595,500/wk, +£750k, which... |
| CHE | Colwill | £100,000 | £110,000 | [Capology estimate via bet365 News, 2026/27](https://news.bet365.com/en-gb/article/chelsea-salaries-and-player-wages-premier-league/2026072015441949475) | bet365 (Capology data) £110k, two searches; The National Aug £100k; Salarysport £75k. Capology revised its Chelsea 2026-27 list upward after the August snapshots (The National 2 Aug, Football Whispers 17 Aug: wage bill £2,845,500/wk; Capology club page now £3,595,500/wk, +£750k, which... |
| CHE | Welbeck | £60,000 | £90,000 | [Capology/Spotrac estimate, 2026/27](https://www.spotrac.com/epl/chelsea-fc/payroll/_/year/2026) | Spotrac 2026-27 £90k (to 2028); FBref 2026-27 £90k; Salarysport £82k. Row is his previous Brighton deal. Joined Chelsea Aug 2026 (Sky, chelseafc.com) on a deal to 2028; current club lists give £90k. |
| CHE | Gusto | £45,000 | £90,000 | [Capology estimate, 2026/27](https://www.capology.com/club/chelsea/salaries/) | Spotrac 2026-27 £90k (to 2030); FBref £90k; Capology profile snippet £90k; The National Aug £45k; Salarysport £89k. Capology revised its Chelsea 2026-27 list upward after the August snapshots (The National 2 Aug, Football Whispers 17 Aug: wage bill £2,845,500/wk; Capology club page now £3,595,500/wk, +£750k, which... |
| CHE | Lavia | £45,000 | £70,000 | [Capology/Spotrac estimate, 2026/27](https://www.spotrac.com/epl/chelsea-fc/payroll/_/year/2026) | Spotrac 2026-27 £70k (to 2030); FBref 2026-27 £70k; The National Aug £45k; Salarysport £68k. Capology revised its Chelsea 2026-27 list upward after the August snapshots (The National 2 Aug, Football Whispers 17 Aug: wage bill £2,845,500/wk; Capology club page now £3,595,500/wk, +£750k, which... |
| CHE | Chavarria | £10,000 | £70,000 | [Capology estimate, 2026/27](https://www.capology.com/club/chelsea/salaries/) | Spotrac 2026-27 £70k (to 2031); Capology club page (Spanish edition) £70k; Salarysport club page £59k, player page £10k. Row is a Salarysport player-page figure that its own club page contradicts; Capology/Spotrac club lists give £70k. |
| CHE | Acheampong | £5,000 | £35,000 | [Capology/Spotrac estimate, 2026/27](https://www.spotrac.com/epl/chelsea-fc/payroll/_/year/2026) | Spotrac 2026-27 £35k (to 2029); bet365 £35k; The National Aug £5k; Salarysport £15k. Capology revised its Chelsea 2026-27 list upward after the August snapshots (The National 2 Aug, Football Whispers 17 Aug: wage bill £2,845,500/wk; Capology club page now £3,595,500/wk, +£750k, which... |
| COV | Wright | £21,000 | £35,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/coventry-city/payroll/_/year/2026) | Spotrac 2026-27 £35k (to 2027); bet365 News (Capology) July 2026 £25k; Salarysport £36k; TransferFeed EUR1.6m a year (2025/26). Row's £21k has no named source. Spotrac 2026-27 lists £35k and Salarysport agrees. |
| COV | Pinnock | £42,000 | £30,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/coventry-city/payroll/_/year/2026) | Spotrac 2026-27 £30k (deal to 2029); Salarysport club page £47k. Row rests on Salarysport alone; Spotrac 2026-27 club list gives £30k. |
| COV | Amenda | £23,000 | £25,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/coventry-city/payroll/_/year/2026) | Spotrac 2026-27 £25k (to 2030); Salarysport club page £48k (player page was £23k). Row rests on a Salarysport player page that Salarysport's own club page contradicts; Spotrac 2026-27 gives £25k. |
| COV | Torp | £17,500 | £25,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/coventry-city/payroll/_/year/2026) | Spotrac 2026-27 £25k; bet365 News (Capology) July 2026 £17.5k; Salarysport £17.5k. Row rests on Salarysport; Spotrac 2026-27 lists £25k. Medium confidence: Capology's July list still had £17.5k. |
| CRY | Mateta | £60,000 | £65,000 | [Capology/Spotrac estimate, 2026/27](https://www.capology.com/club/crystal-palace/salaries/) | Capology 2026-27 club table £65k (2025-26 was £60k); Spotrac 2026-27 £65k; Salarysport £55k. £60k is the 2025/26 Capology figure; both current lists show £65k. |
| CRY | Richards | £50,000 | £60,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/crystal-palace/payroll/_/year/2026) | Spotrac 2026-27 £60k (to 2027; 2025-26 was £55k); Capology profile £55k; Salarysport £52k. Row admits the £50k is unconfirmed. Spotrac 2026/27 gives £60k and Capology £55k; no named source gives £50k. |
| EVE | Grealish | £270,000 | £300,000 | [Reported Manchester City wage; on loan at Everton for 2026/27, who reportedly pay about 90% of it](https://www.livescore.com/en/news/football/more/jack-grealish-agreement-reached-over-season-long-loan-medical-to-take-place-today-caughtoffside/) | City wage widely reported as £300k/wk (Sky, Athletic, Goal, Football365); talkSPORT: Everton cover about 90% (= £270k); another report says three-quarters (= £225k);.... Row holds Everton's reported share (90% of £300k), not the parent-club wage the brief asks for. Medium confidence: the £300k figure is consistent across outlets but I could not open the Sky/Athletic... |
| HUL | Targett | £75,000 | £50,000 | [Capology/Spotrac estimate, 2026/27](https://www.spotrac.com/epl/hull-city-fc/payroll/_/year/2026) | Spotrac 2026-27 payroll £2.6m = £50k; Capology 2026-27 £50k; Salarysport: £79k in page headline but £31k in its table. Row admits doubt; both Capology and Spotrac list £50k. Free-agent signing 2026. |
| HUL | Ömür | £35,000 | £40,000 | [Capology/Spotrac estimate, 2026/27](https://www.capology.com/player/abdulkadir-omur-36336/) | Capology profile 2026-27 fixed £40k (£50k with bonus); Spotrac 2026-27 £40k; bet365 (Jul) £35k; Salarysport £35k. Row is flagged low confidence; Capology and Spotrac 2026/27 both give £40k. |
| HUL | Butland | £30,000 | £40,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/hull-city-fc/payroll/_/year/2026) | Spotrac 2026-27 payroll £2.08m = £40k (two searches; contract 2026-2028/29); Salarysport £29k. Row admits the £30k is unconfirmed; Spotrac 2026/27 gives £40k. Capology figure not seen. |
| HUL | Egan | £17,500 | £25,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/hull-city-fc/payroll/_/year/2026) | Spotrac 2026-27 £25k (to 2028); Salarysport £25k; Capology £15k (2024-25 page only). Spotrac 2026/27 and Salarysport both give £25k; the Capology figure seen is from 2024/25. |
| HUL | Slater | £12,500 | £20,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/hull-city-fc/payroll/_/year/2026) | Spotrac 2026-27 £20k (to 2028); bet365/Capology (Jul 2026) £15k; Salarysport £25k. Row admits doubt (new contract Sept 2026). Every current source is above £12.5k; Spotrac 2026/27 gives £20k. |
| IPS | O'Shea | £35,000 | £50,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/ipswich-town-fc/payroll/_/year/2026) | Capology club page, FBref and Spotrac 2026-27 £50k (two searches); older Capology page and Football Whispers Aug 2026 £35k; Salarysport £57k. Capology player profile is stale; current 2026-27 club lists give £50k. |
| IPS | Davis | £35,000 | £40,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/ipswich-town-fc/payroll/_/year/2026) | Spotrac 2026-27 £40k (£2.08m a year) and bet365 £40k, two searches; Capology in Aug 2026 £35k (Football Whispers); Salarysport £40-60k. Club lists have been revised since the July/August figure. |
| IPS | Walton | £27,500 | £35,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/ipswich-town-fc/payroll/_/year/2026) | FBref 2026-27 £35k; Spotrac 2026-27 £35k; bet365 £35k (two searches); Salarysport £37k. Capology player profile is stale; current 2026-27 club lists give £35k. |
| IPS | Philogene | £40,000 | £30,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/ipswich-town-fc/payroll/_/year/2026) | Spotrac 2026-27 £30k and bet365 £30k (two searches); Salarysport £40-60k. Row cites the 2025/26 and 2027/28 Spotrac pages; the 2026-27 page shows £30k. |
| IPS | Greaves | £25,000 | £30,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/ipswich-town-fc/payroll/_/year/2026) | FBref 2026-27 £30k; Spotrac 2026-27 £30k; bet365 £30k (three searches); older Capology page £25k; Salarysport £28-40k. Row cites the 2025/26 Spotrac page; 2026-27 page shows £30k. |
| IPS | Clarke | £25,000 | £30,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/ipswich-town-fc/payroll/_/year/2026) | Spotrac 2026-27 £30k and bet365 £30k (two searches); Salarysport £50k. Row cites the 2025/26 Spotrac page; 2026-27 page shows £30k. |
| LEE | Bogle | £30,000 | £55,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/leeds-united-fc/payroll/_/year/2026) | Spotrac 2026-27 £55k (to 2028); Spotrac 2025-26 £30k; Salarysport £55k. Row cites the 2025/26 payroll; the 2026-27 page lists £55k and Salarysport agrees. |
| LEE | Bijol | £45,000 | £50,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/leeds-united-fc/payroll/_/year/2026) | Spotrac 2026-27 £50k (to 2030); Spotrac 2025-26 £45k; Salarysport £45k. Row cites the 2025/26 payroll; the 2026-27 page lists £50k. |
| LIV | Isak | £280,000 | £300,000 | [Capology/Spotrac estimate, 2026/27](https://www.capology.com/club/liverpool/salaries/) | Capology 2026-27 club page £300k; Spotrac 2026-27 £300k; Salarysport £300k; The National (Aug) £280k (Spotrac 2027-28 page also £280k). Both current club lists show £300k (7% above The National's August figure). Small change. |
| LIV | Ekitiké | £200,000 | £250,000 | [Capology/Spotrac estimate, 2026/27](https://www.capology.com/player/hugo-ekitike-37427/) | Capology profile: fixed £250k, 2026-27 £13.0m (+£75k bonus); Spotrac 2026-27 £250k; Salarysport £250k; Capology Portuguese page/older rows £200k-£230k. Row's own source (Capology profile) now shows £250k fixed for 2026/27, Spotrac agrees. Joined 2025, not a 2026 mover. |
| LIV | A.Becker | £150,000 | £250,000 | [Capology/Spotrac estimate, 2026/27](https://www.capology.com/player/alisson-33879/) | Capology profile: fixed £250k (+£75k bonus = £325k); Spotrac 2026-27 £250k; Salarysport £255k; The National (Aug) £150k. Three lists agree on about £250k, 67% above The National's figure (which appears to carry an old Capology number). |
| LIV | Mac Allister | £150,000 | £180,000 | [Capology/Spotrac estimate, 2026/27](https://www.capology.com/club/liverpool/salaries/) | Capology 2026-27 club table £180k (£9.36m); Spotrac 2026-27 £180k; Salarysport £190k; Capology Portuguese page £150k. Both current club lists show £180k (20% up); row cites an older Capology snapshot. |
| LIV | Chiesa | £150,000 | £160,000 | [Capology/Spotrac estimate, 2026/27](https://www.capology.com/club/liverpool/salaries/) | Capology 2026-27 club table £160k (£8.32m); Spotrac 2026-27 £160k; Salarysport £140k. Both current club lists show £160k. Small change. |
| LIV | Frimpong | £100,000 | £120,000 | [Capology/Spotrac estimate, 2026/27](https://www.capology.com/player/jeremie-frimpong-36870/) | Capology profile 'currently £120,000 gross per week'; Capology 2026-27 table £120k; Spotrac 2026-27 £120k; Salarysport £200k. Row's own source (Capology profile) now shows £120k, Spotrac agrees. |
| MCI | Foden | £225,000 | £300,000 | [Spotrac payroll, 2026/27; new contract July 2026 (estimates range from £250,000)](https://www.spotrac.com/epl/manchester-city-fc/payroll/_/year/2026) | Spotrac 2026-27 £300k (to 2030, i.e. the new deal); Salarysport £280k; LatestLY 'reportedly rising to £250,000' (unofficial); no major outlet gave a figure. Row is the pre-July-2026 contract. Spotrac's 2026-27 page reflects the new deal at £300k. Medium confidence: estimates range £250k-£300k. |
| MCI | Gvardiol | £200,000 | £260,000 | [Spotrac payroll, 2026/27; new contract July 2026](https://www.spotrac.com/epl/manchester-city-fc/payroll/_/year/2026) | Spotrac 2026-27 £260k (to 2031); Salarysport £225k; no press figure. Signed a new five-year deal on 28 July 2026, so the Capology-profile £200k is the superseded contract. Spotrac 2026-27 lists £260k. |
| MCI | O'Reilly | £30,000 | £60,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/manchester-city-fc/payroll/_/year/2026) | Spotrac 2026-27 £60k (to 2030); Salarysport £59-65k; five-year contract signed 26 September 2025. £30k looks like the pre-September-2025 academy-graduate deal. Spotrac 2026-27 and Salarysport both put the new contract at about £60k. |
| MUN | Rashford | £325,000 | £300,000 | [Capology estimate, 2026/27 (via Football Whispers); The National also lists £300,000](https://footballwhispers.com/blog/premier-league-wages-2026-27-highest-paid-players-at-every-club/) | Capology 2026-27 £300k (Football Whispers; Capology salary-profile snippet; Yardbarker 28 Nov 2026); The National £300k; Spotrac £15.6m/yr (= £300k); SI £315k; one site.... £325k rests on a single low-quality report of a Champions League escalator. Capology, Spotrac and The National all give £300k for 2026/27. Back at United after the Barcelona loan (option not taken). |
| MUN | Mount | £250,000 | £150,000 | [Capology estimate, 2026/27 (other estimates range up to £270,000)](https://www.capology.com/player/mason-mount-36170/) | Capology profile: £7.8m for 2026-2027 = £150k/wk; Yardbarker (Capology, 28 Nov 2026) £150k; Salarysport £200k; UnitedInFocus/ValuBall £270k; £250k is the 2023.... £250k is the original 2023 figure. Capology's 2026/27 estimate is £150k and a late-November Capology-based list agrees. Other estimates still vary (£150k to £270k), so medium confidence. |
| NEW | Willock | £80,000 | £90,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/newcastle-united-fc/payroll) | Spotrac 2026-27 £90k (to 2027); Salarysport £80k. Row rests on Salarysport alone; Spotrac 2026-27 lists £90k. Small change. |
| NEW | Livramento | £100,000 | £75,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/newcastle-united-fc/payroll) | Spotrac 2026-27 £75k (to 2028); The National/Capology 2025-26 £50k; Salarysport £72-92k. The Times (via SI) reported a planned extension that would make him a top.... Row's £100k has no named source. Spotrac 2026-27 lists £75k. |
| NEW | Schär | £60,000 | £70,000 | [Spotrac payroll, 2026/27; one-year extension June 2026](https://www.spotrac.com/epl/newcastle-united-fc/payroll) | Spotrac 2026-27 payroll £70k (to 2027, reflecting the extension); Salarysport £110k. Row predates the June 2026 one-year extension; Spotrac's 2026-27 page lists £70k. |
| NEW | Pope | £100,000 | £60,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/newcastle-united-fc/payroll) | Spotrac 2026-27 £60k (to 2027); The National/Capology 2025-26 £60k; Salarysport £100-120k. Row is an unconfirmed figure resting on Salarysport. Spotrac 2026-27 (and Capology last season) give £60k. |
| NFO | Gibbs-White | £110,000 | £140,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/nottingham-forest-fc/payroll/_/year/2026) | Spotrac 2026-27 £140k (£7.28m a year, to 2028); Capology club page £140k; FBref 2026-27 £140k; bet365 £140k; older Capology/Spotrac £110k; Salarysport £150k. Capology/Spotrac revised Forest's 2026-27 list upward in autumn 2026 (Capology club total £1,520,500/wk on an older cached page, now £1,807,750/wk); an earlier cached Spotrac snippet still showed the... |
| NFO | Hudson-Odoi | £90,000 | £120,000 | [Capology estimate, 2026/27](https://www.capology.com/club/nottingham-forest/salaries/) | FBref 2026-27 £120k; bet365 £120k (two searches); earlier Spotrac/Capology snippet £90k; Salarysport £130k. Capology/Spotrac revised Forest's 2026-27 list upward in autumn 2026 (Capology club total £1,520,500/wk on an older cached page, now £1,807,750/wk); an earlier cached Spotrac snippet still showed the... |
| NFO | Murillo | £90,000 | £120,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/nottingham-forest-fc/payroll/_/year/2026) | Spotrac 2026-27 £120k (£6.24m a year, to 2030); FBref 2026-27 £120k; bet365 £120k; older Capology/Spotrac £90k; Salarysport £110k. Capology/Spotrac revised Forest's 2026-27 list upward in autumn 2026 (Capology club total £1,520,500/wk on an older cached page, now £1,807,750/wk); an earlier cached Spotrac snippet still showed the... |
| NFO | N.Williams | £65,000 | £90,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/nottingham-forest-fc/payroll/_/year/2026) | Spotrac 2026-27 £90k (£4.68m a year, to 2029); bet365 £90k; Capology player profile £65k; Salarysport £89k. Capology/Spotrac revised Forest's 2026-27 list upward in autumn 2026 (Capology club total £1,520,500/wk on an older cached page, now £1,807,750/wk); an earlier cached Spotrac snippet still showed the... |
| NFO | Aina | £60,000 | £70,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/nottingham-forest-fc/payroll/_/year/2026) | Spotrac 2026-27 £70k (£3.64m a year, to 2028); FBref 2026-27 £70k; bet365 £70k; older figures £60k; Salarysport £79k. Capology/Spotrac revised Forest's 2026-27 list upward in autumn 2026 (Capology club total £1,520,500/wk on an older cached page, now £1,807,750/wk); an earlier cached Spotrac snippet still showed the... |
| NFO | Igor Jesus | £50,000 | £65,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/nottingham-forest-fc/payroll/_/year/2026) | Spotrac 2026-27 £65k (£3.38m a year, to 2029); bet365 £65k; older figures £50k; Salarysport £61k. Capology/Spotrac revised Forest's 2026-27 list upward in autumn 2026 (Capology club total £1,520,500/wk on an older cached page, now £1,807,750/wk); an earlier cached Spotrac snippet still showed the... |
| NFO | Yates | £50,000 | £60,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/nottingham-forest-fc/payroll/_/year/2026) | Spotrac 2026-27 £60k (£3.12m a year, to 2028); bet365 £60k; Capology profile £50k (2025/26); Salarysport £58k. Capology/Spotrac revised Forest's 2026-27 list upward in autumn 2026 (Capology club total £1,520,500/wk on an older cached page, now £1,807,750/wk); an earlier cached Spotrac snippet still showed the... |
| NFO | McAtee | £40,000 | £45,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/nottingham-forest-fc/payroll/_/year/2026) | Spotrac 2026-27 £45k; FBref 2026-27 £45k; bet365 £45k; row £40k is 2025/26; Salarysport £70k. Capology/Spotrac revised Forest's 2026-27 list upward in autumn 2026 (Capology club total £1,520,500/wk on an older cached page, now £1,807,750/wk); an earlier cached Spotrac snippet still showed the... |
| NFO | Jair Cunha | £35,000 | £40,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/nottingham-forest-fc/payroll/_/year/2026) | Spotrac 2026-27 £40k; FBref 2026-27 £40k; older Capology page £35k; Salarysport £40k. Capology/Spotrac revised Forest's 2026-27 list upward in autumn 2026 (Capology club total £1,520,500/wk on an older cached page, now £1,807,750/wk); an earlier cached Spotrac snippet still showed the... |
| SUN | E.Le Fée | £75,000 | £100,000 | [Spotrac payroll, 2026/27 (new contract Sept 2026)](https://www.spotrac.com/epl/sunderland-afc/payroll/_/year/2026) | Spotrac 2026-27 £100k (one search); FBref 2026-27 £100k (another search); a third search found only bet365 July £75k; Salarysport £77-92k. New five-year contract to 2031 signed 23 Sept 2026 (beIN, Flashscore; Sports Mole calls it 'bumper'); £75k is the pre-extension figure. £100k seen in two of three searches, snippets only: medium-low... |
| SUN | Reinildo | £63,000 | £50,000 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/sunderland-afc/payroll/_/year/2026) | Spotrac 2026-27 £50k (to 2027), seen in two searches; bet365 £50k; Salarysport £63k. Row rests on Salarysport alone; Spotrac and bet365 (Capology data) both give £50k. |
| TOT | Marmoush | £250,000 | £295,000 | [Capology estimate, 2026/27 (Man City contract; on loan at Spurs)](https://www.capology.com/player/omar-marmoush-36198/) | Spotrac 2026-27 Spurs payroll £250k; Capology player profile £295k (his Man City contract), repeated by Planet Football; Salarysport £260k. He is on a season-long loan from Man City (announced 27 August 2026, obligation to buy next summer), which the row does not say. Parent-club wage per Capology is £295k. If you would rather keep... |

### Relabelled, figure unchanged (11)

| Team | Player | Weekly | Old source text | New source |
|---|---|---|---|---|
| COV | Simms | £35,000 | Spotrac estimate (low confidence) | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/coventry-city/payroll/_/year/2026) |
| LEE | Okafor | £80,000 | bet365 News estimate, 2026/27 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/leeds-united-fc/payroll/_/year/2026) |
| LEE | Ampadu | £80,000 | bet365 News estimate, 2026/27 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/leeds-united-fc/payroll/_/year/2026) |
| BHA | Ayari | £20,000 | Reported estimate (unconfirmed; SalarySport lists £8,300) | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/brighton-hove-albion/payroll/_/year/2026) |
| IPS | Palacios | £100,000 | Reported estimate (unconfirmed; SalarySport lists £124,000) | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/ipswich-town-fc/payroll/_/year/2026) |
| IPS | Enciso | £60,000 | Reported estimate; signed permanently August 2026, wage not yet reported | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/ipswich-town-fc/payroll/_/year/2026) |
| IPS | Fatawu | £40,000 | Reported estimate (unconfirmed; SalarySport lists £43,000) | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/ipswich-town-fc/payroll/_/year/2026) |
| IPS | Núñez | £30,000 | Reported estimate (unconfirmed; SalarySport lists £27,000) | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/ipswich-town-fc/payroll/_/year/2026) |
| BOU | Petrović | £70,000 | SalarySport estimate (low confidence) | [Capology estimate, 2026/27](https://capology.com/player/djordje-petrovic-36441/) |
| BOU | Scott | £40,000 | bet365 News Bournemouth wages, July 2025 | [Spotrac payroll, 2026/27](https://www.spotrac.com/epl/afc-bournemouth/payroll/_/year/2026) |
| HUL | McBurnie | £30,000 | Reported estimate; new contract signed September 2026, new wage not yet reported | [Capology estimate, 2026/27; new contract September 2026](https://www.capology.com/player/oliver-mcburnie-35220/) |

### Proposed changes not applied (11)

These need the figure confirmed on the page itself (or a second source) before changing.

| Team | Player | Current | Proposed | Evidence | Why not applied |
|---|---|---|---|---|---|
| COV | Dasilva | £15,000 | £20,000 | Spotrac 2026-27 £20k; bet365 News (Capology) July 2026 £15k; Salarysport £25k | Spotrac only, one snippet, against the bet365 News July 2026 list |
| COV | van Ewijk | £12,500 | £20,000 | Spotrac 2026-27 £20k; bet365 News (Capology) July 2026 £12.5k; Salarysport £34k | Spotrac only, one snippet, against the bet365 News July 2026 list |
| COV | Mason-Clark | £12,000 | £20,000 | Spotrac 2026-27 £20k (to 2028); bet365 News (Capology) July 2026 £12.5k; Salarysport £32k | Spotrac only, one snippet, against the bet365 News July 2026 list |
| COV | Thomas | £9,000 | £15,000 | Spotrac 2026-27 £15k (to 2029); bet365 News (Capology) July 2026 £9k; Salarysport £33k | Spotrac only, one snippet, against the bet365 News July 2026 list |
| COV | Sakamoto | £7,500 | £15,000 | Spotrac 2026-27 £15k (to 2027); bet365 News (Capology) July 2026 £7.5k; Salarysport £27k | Spotrac only, one snippet, against the bet365 News July 2026 list |
| MCI | Doku | £120,000 | £280,000 | Spotrac 2026-27 £280k (to 2031, i.e. the new deal); Salarysport £160k; no press figure for the new deal | Spotrac 2026-27 is the only source for the new deal and Salarysport says £160,000; no outlet has reported the wage |
| NEW | Barnes | £80,000 | £125,000 | Spotrac 2026-27 £125k (to 2028); Salarysport £120-130k | Spotrac only, one snippet, and no new contract reported; Spotrac runs higher than Capology for several Newcastle players |
| TOT | Richarlison | £90,000 | £120,000 | Spotrac 2026-27 £120k; Salarysport £140k | Spotrac only, one snippet, and no new contract reported |
| TOT | Pedro Porro | £85,000 | £150,000 | Spotrac 2026-27 £150k; Salarysport £180k | Spotrac only, one snippet, and no new contract reported; Spotrac runs higher than Capology for several Spurs players |
| CRY | Khalaili | £48,000 | £60,000 | Capology 2026-27 club table £60k (£3.12m); Salarysport £48k | Capology club page, seen in one search only |
| HUL | Ajayi | £17,500 | £25,000 | Spotrac 2026-27 £25k (to 2028); Salarysport £15k; Capology 2026-27 figure not seen | Spotrac only; Capology 2026/27 figure not seen |

### Doubtful but kept (28)

| Team | Player | Current | Figures seen | Note |
|---|---|---|---|---|
| AVL | Mings | £70,000 | Salarysport £105k (club and player page); 2024-25 list £100k; no Capology 2026-27 figure seen | Signed a one-year extension in June 2025 (to 2027); terms not reported. £70k has no named source; the only named figures are £100-105k, but Salarysport alone is not enough to change. Keep and flag. |
| AVL | Barkley | £60,000 | Salarysport £93k; Aston Villa News £60k (row); Spotrac lists contract to 2026 | No report of a new 2026 deal found although FPL still lists him at Villa. Figures conflict (60k vs 93k); no reliable replacement. |
| AVL | Suzuki | £15,000 | Capology profile still shows Parma: EUR 17,885/wk (2025-26); Salarysport player page £15k (old); Salarysport club page 2026/27 £75k | £15k is his Parma-era wage, so it is almost certainly stale for a £30m signing. The only 2026/27 figure is Salarysport's club page (£75k), which alone is not enough to change. No major outlet reported his Villa wage. |
| BRE | Schade | £35,000 | Capology profile snippet: £10k/wk for 2026-2027 (£520k/yr); Salarysport £50k; row £35k | Three different figures. Capology's own profile text for 2026-27 says £10k, which does not match the row's 'FBref/Capology £35k'. Could not open the Capology club page to settle it. Keep and re-check when Capology is reachable. |
| EVE | George | £60,000 | Row: Spotrac £60k; a Spotrac Everton table in search shows £7,500 (probably his old Chelsea deal); Salarysport club page £42k, player page £7k; another site EUR 39k | Figures range from £7k to £60k and I could not open the Spotrac 2026 payroll (HTTP 402) to confirm the row. Keep and flag. |
| FUL | Iwobi | £80,000 | Spotrac £4.16m/yr (= £80k); Afrik-Foot Fulham article £80k; a later Afrik-Foot 2026-27 list and Legit.ng say £110k; Salarysport £100k | Two newer secondary articles give £110k for 2026/27, which may reflect a new contract, but I could not open them (hosts blocked) or find a major outlet. Keep £80k and re-check. |
| FUL | Bassey | £45,000 | Spotrac £45k; Afrik-Foot Fulham article £45k; a later Afrik-Foot list £60k; Salarysport £72k | Row matches Spotrac, but a newer secondary list gives £60k and Salarysport £72k, so a 2026 contract change is possible. No reliable replacement. |
| MUN | Maguire | £150,000 | Capology profile: £170k for 2026-2027; Yardbarker (Nov 2026) £180k; old deal £190k; secondary reports of Romano saying £100-120k after the April 2026 extension;... | Signed a one-year extension in April 2026 on reduced terms, but the new wage is not agreed between sources (£100k to £180k). The row's £150k sits in the middle; Capology's 2026/27 figure is £170k. No single reliable replacement,... |
| MUN | Heaven | £25,000 | The National £25k (row); Yardbarker (Capology, 28 Nov 2026) £35k; Salarysport £15k; older TeamTalk £4k | A late-November Capology-based list gives £35k, 40% above the row, but I saw it only as a search snippet (yardbarker.com is blocked). Candidate change to £35k once the Capology club page can be read. |
| LEE | Aaronson | £48,000 | Spotrac 2026-27 £80k (to 2027); Spotrac 2025-26 £45k; bet365 July 2025 £45k; Salarysport club page £53k | Spotrac's 2026-27 page shows £80k, but no new contract was found and the expiry is unchanged, so the jump is unexplained. Keep until checked on the Spotrac page itself; if confirmed, £80,000 Spotrac 2026/27. |
| NEW | Joelinton | £150,000 | Spotrac 2026-27 £190k (to 2028); Capology/The National 2025-26 £150k; Salarysport £120k | Not a 2026 mover and no new contract found. Spotrac's 2026-27 page is 27% above Capology with nothing to explain it; keep £150k. |
| NEW | J.Ramsey | £120,000 | Spotrac 2026-27 £150k (to 2030), Spotrac 2025-26 £120k; Salarysport £100k | Joined in 2025. Spotrac raised him 25% between seasons with no reported new deal; keep £120k. |
| NEW | Elanga | £100,000 | Spotrac 2026-27 £150k (to 2030), Spotrac 2025-26 £100k; Salarysport £98k | Joined in 2025. Spotrac's 50% rise is unexplained and Salarysport still matches the row; keep £100k. |
| NEW | Hall | £75,000 | Spotrac 2026-27 £65k (to 2029, which looks like the old deal); Salarysport £50k player page / £110k club page; no press wage for the September 2026 contract | New-contract wage still unreported; no reliable replacement. Keep and keep the caveat. |
| TOT | Van de Ven | £100,000 | Spotrac 2026-27 £130k (to 2031); FootballTransfers (the row's own URL) reports EUR75m over five years = EUR15m a year, roughly £250k a week, 'best-paid player';... | £100k is certainly stale (new five-year deal, 10 August 2026), but the two named replacements are far apart (£130k Spotrac vs about £250k implied by FootballTransfers) and no major outlet gives a sterling weekly wage. Your call:... |
| NFO | Kalimuendo | £60,000 | Spotrac 2026-27 £35k (to 2030) and bet365 £35k (two searches); Spotrac 2025-26 snippets £60k in one reading and £30k 'on loan' in another; Salarysport £78k | Current club lists say £35k, well below the row, but the readings of the 2025-26 page conflict and a loan-split artefact is possible. Row already low confidence. Keep until one source is read directly; if the caller trusts the... |
| ARS | Gyökeres | £200,000 | Most snippets (Capology profile, Spotrac player page, Salarysport) £200k; Spotrac multi-year 2026 column £11.44m = £220k; Capology rankings page $291k/wk (about £220k at... | Possible uplift to £220k on current lists but snippets conflict; keep £200k until the club pages can be read directly. |
| ARS | Lewis-Skelly | £45,000 | Capology contract-extensions page £40k (2025-26); The National (Jul 2026) £40k; Salarysport £69k; no 2026-27 Capology/Spotrac figure seen | Could not confirm £45k; nearest figures are £40k. No reliable 2026/27 replacement, keep. |
| BOU | Evanilson | £85,000 | Spotrac 2026-27 £4.42m = £85k; Salarysport £87k; Capology profile and club page (two searches) £125k fixed (+£37.5k bonus), 'highest at Bournemouth' | Capology and Spotrac disagree by 47%. The row cites the Capology profile, which now appears to show £125k, while Spotrac supports £85k. Needs a direct read of the Capology page; keep for now (or relabel source to Spotrac). |
| CRY | Henderson | £100,000 | Capology and Spotrac still £100k with 2028 expiry (pre-extension); Salarysport £150k; Daily Mail: new deal makes him top earner (no figure) | New deal to 2030 signed 16 Sept 2026; no named source gives the new wage. Top earner would imply above £125k, but only Salarysport gives a number. Keep and keep the caveat. |
| CRY | Mingueza | £60,000 | Salarysport £60k only; no Capology/Spotrac figure surfaced | Single erratic source, could not corroborate. Keep. |
| CRY | Timber | £58,000 | Salarysport £58k only; no Capology/Spotrac figure surfaced | Single erratic source, could not corroborate. Keep. |
| CRY | Mitchell | £57,000 | Capology 2026-27: £50k (English page snippet) and £40k (German page and second search); Salarysport £57k | Capology suggests £40k-£50k but its snapshots conflict; Salarysport alone supports £57k. No single reliable replacement. |
| CRY | Wharton | £35,000 | Spotrac 2026-27 £45k (to 2029); Capology £35k (profile labelled 2025-26; German 2026-27 table, garbled); Salarysport £48k | Still at Palace, no new contract reported (contract to 2029). Capology and Spotrac disagree for 2026/27 (£35k vs £45k); keep, but the source label should not say 2025/26 only. |
| LIV | Szoboszlai | £250,000 | Capology 2026-27 £320k; Spotrac 2026-27 £320k; Salarysport £225k; no wage in Sky/ESPN/AP reports of the July 2026 five-year deal | Capology/Spotrac now list £320k after the new deal to 2031, 28% above the Blikk-sourced £250k. Estimate versus a tabloid report of the actual deal: flag for a decision. Note the row's URL (Sky) does not contain the wage. |
| LIV | Gakpo | £250,000 | Capology 2026-27 club table £310k (£16.12m); Spotrac 2026-27 £310k; Capology profile £250k (labelled 2025-26); TEAMtalk £250k basic + £62.5k bonuses; bet365 £250k;... | Current club lists show £310k, which is close to the reported basic-plus-bonus total (£312.5k), so it may not be a like-for-like basic wage. Keep £250k pending a direct read. |
| LIV | Wirtz | £200,000 | Capology English page and Spotrac 2026-27 £250k; Capology Portuguese page £200k; The National (Aug) £200k; Salarysport £200k; TEAMtalk: bonuses add about £50k | Current English lists show £250k but another Capology snapshot and the press say £200k (the gap equals the reported bonus). Keep pending a direct read. |
| LIV | Ngumoha | £25,000 | Capology profile 2026-27 fixed £35k (£1.82m); The National (Aug) £25k; Salarysport £25k; Goal: new contract 'quadrupled' wages (no figure seen) | Capology now lists £35k (40% above the row) after a reported new contract, but only one source; keep pending confirmation. |

Also updated: the hand-written Cole Palmer note in `player_notes.json`, which quoted the old £130,000 figure.

## Merged with a parallel session (4 December 2026)

Another session ran a first turn of this same task on 3 December and deployed it (commit `7a6d64a`: 4 corrections, 16 players added). The two were merged on 4 December. This document replaces that session's shorter report.

- Taken from the other session: **Foden £280,000** (The National's Man City list; this audit had Spotrac's £300,000) and **Van de Ven £240,000** (Salarysport and Capology; this audit had kept the stale £100,000 as doubtful).
- Four players the other session added and this one had held back are kept, and are the weakest rows in the file: **I.Sangaré £75,000** (Capology; may predate his July 2026 contract), **Kevin £50,000** (Spotrac), **Gelhardt £20,000** and **Touré £28,000** (Salarysport only; Salarysport's own pages disagree on Touré).
- Where both sessions had a figure for the same player and they differed, this audit's figure was kept: Simms £35,000 (not £25,000), James £75,000 (not £67,000), Quenda £90,000 (not £61,000), Adli £70,000 (not £60,000), Rodríguez £35,000 (not £45,000).
- `wages.csv` had 402 rows after the merge (401 after the verification below).

## Independent verification (4 December 2026)

A separate agent re-checked 108 live figures with instructions to try to prove each wrong: the 79 changed in the audit or merge, 4 weakly sourced additions and the 25 highest earners not changed. Result: 7 confirmed, 65 probably right, 31 doubtful, 5 wrong. As before, Capology, Spotrac and FBref were read from search snippets; only Football Whispers and Salarysport pages could be opened.

### Fixed after verification

| Team | Player | Was | Now | Why |
|---|---|---|---|---|
| LIV | Isak | £300,000 | £280,000 | £300,000 is the with-bonus figure; press reports and The National give £280,000 basic. Audit change reverted |
| LIV | A.Becker | £250,000 | £150,000 | Only the estimate sites show £250,000; press and The National say £150,000, and Liverpool only triggered an option year. Audit change reverted |
| TOT | Marmoush | £295,000 | £250,000 | £295,000 came from a stale Capology profile that still lists him at Man City; current Capology, FBref and Spotrac show £250,000. Loan now stated |
| BRE | Thiago | £75,000 | £110,000 | Capology's 2026/27 club table and FBref show £110,000; the £75,000 was the August snapshot and the player profile. Audit change reverted |
| HUL | Gelhardt | £20,000 | £35,000 | The cited Salarysport page shows £33,000, not £20,000; Spotrac 2026-27 shows £35,000 |
| FUL | Kevin | £50,000 | £80,000 | £50,000 was the 2025/26 figure; Capology 2026/27 (via FBref) shows £80,000 fixed |
| NEW | Touré | £28,000 | removed | £28,000 was his Hoffenheim wage. The only Newcastle figures are one FBref snippet (£75,000) and Salarysport (£120,000): not enough to publish |

Source labels fixed with the figure unchanged: João Pedro (now Spotrac; the bet365 article predates his new contract), Van de Ven (Capology does not show £240,000; now cites Salarysport and the reported €75m deal), Saka (label said BBC but the link was Sports Illustrated; now Capology via Football Whispers).

### Still doubtful after verification (not changed)

| Team | Player | Published | What was seen |
|---|---|---|---|
| MUN | Mount | £150,000 | Snippet only. Capology profile: about £150,000 a week excluding bonuses for 2026-27 (£7.8m), with a note that his salary was reduced after the club's Champions League salary cut (citing The Athletic). FBref 2026-27 (Capology): £150,000.... |
| CHE | Estêvão | £120,000 | Conflicting. Spotrac 2026-27 payroll snippet: £120,000/wk (to 2033); Legit.ng reported as £120,000. But FBref 2026-27 (Capology data, flagged unverified estimate): £60,000; Salarysport fetched page: £72,000. |
| MCI | Foden | £280,000 | Snippet only. Spotrac 2026-27 payroll: £300,000 (£15.6m, to 2030). FBref 2026-27 (Capology): £300,000, flagged unverified estimate. Press: Foden signed a new four-year contract to 2030 in 2026; no wage reported. The National article could... |
| LIV | Ekitiké | £250,000 | Snippet only. Spotrac 2026-27 payroll: £250,000 (row has an obvious data error, age "4"). No Capology English figure seen; a Capology Portuguese-language Liverpool page shows £200,000 and The National (3 Aug 2026) £200,000. Salarysport... |
| CHE | Lavia | £70,000 | Spotrac 2026-27 payroll table snippet: £70,000/wk (to 2030); but Spotrac's own Lavia player page shows £45,000 for 2026-27. Salarysport fetched page: £68,000. |
| CHE | Fofana | £220,000 | Spotrac 2026-27 payroll snippet: £220,000 (£11.44m, to 2029); Legit.ng: £220,000. But FBref 2026-27 table (Capology data): £200,000 weekly, £10.4m; The National 2 Aug 2026: £200,000; Salarysport fetched page: £200,000; Sports Mole (Aug... |
| BOU | Adams | £80,000 | Conflicting snippets. One Spotrac 2026-27 payroll snippet: £4,160,000 / £80,000 (to 2028); another reading of the same page gave £3,120,000 (= £60,000). Capology player profile: £60,000 gross a week (£3.12m), 3 years remaining. |
| BOU | Smith | £60,000 | Conflicting snippets. Spotrac 2026-27 payroll snippet: £3,120,000 / £60,000 (to 2027); another reading gave £2,080,000 (= £40,000). Capology profile: £40,000 gross a week, 1 year remaining. |
| BOU | Cook | £80,000 | Conflicting snippets. Spotrac 2026-27 payroll snippet: £80,000 (to 2028); another reading gave £3,120,000 (= £60,000). Capology profile: £60,000 gross a week, expires June 2028. |
| SUN | Reinildo | £50,000 | Snippet only. Capology profile: £2.6m for 2026-27, £50,000 per week excluding bonuses (Spotrac contract AAV £2.6m agrees). But a Guardian-sourced report at signing said around £65,000 per week on a two-year contract; Salarysport £63,000. |
| CRY | Richards | £60,000 | Snippet only. Spotrac 2026-27 payroll: £60,000 (£3.12m, to 2027). Capology player profile: £55,000 gross per week excluding bonuses (also FBref 2025-26, unverified). |
| CHE | Colwill | £110,000 | Spotrac 2026-27 payroll snippet: £110,000/wk (to 2029). But Capology player-profile snippet: estimated £100,000 per week excluding bonuses for 2026-27, and The National (Aug 2026): £100,000. Salarysport fetched: £75,000. |
| CHE | Hato | £130,000 | Spotrac 2026-27 payroll snippet: £130,000/wk (to 2032). The National (Aug 2026, Capology/Spotrac): £120,000. Salarysport fetched: £100,000. |
| BHA | F.Kadıoğlu | £95,000 | Snippet only. Spotrac 2026-27 payroll: £95,000 (£4.94m, to 2029). Capology profile: £87,500 fixed (+£21,875 bonus), to June 2028. |
| NFO | I.Sangaré | £75,000 | Snippet only. Spotrac 2026-27 payroll: £95,000. The only £75,000 sighting is FBref's 2023-24 table (Capology). |
| MUN | B.Fernandes | £300,000 | Conflict by date. Football Whispers FETCHED page (Capology, 17 Aug 2026) and bet365 (Jul 2026): £300,000. Current snippets: Capology club page names him top earner at £320,000 gross per week (£16.64m); Spotrac 2026-27 £320,000; United In... |
| LIV | Szoboszlai | £250,000 | Snippet only. Capology player profile: £250,000 fixed per week (£300,000 with bonus) for 2026-27. But Capology club table / FBref (flagged unverified) and Spotrac show £320,000 after his new five-year deal (17 Jul 2026). No press report of... |
| LIV | Gakpo | £250,000 | Snippet only. Planet Football lists Gakpo at £250,000; Empire of the Kop table £200,000 (to 2030); Capology club table / FBref (unverified) and Spotrac 2026-27 show £310,000. |
| MCI | Donnarumma | £250,000 | Snippet only. Spotrac 2026-27 payroll: £275,000 (£14.3m, to 2030). FBref 2026-27 (Capology): £275,000. |
| MCI | Rúben | £250,000 | Snippet only. Spotrac 2026-27 payroll: £260,000 (£13.52m). Not seen on Capology in snippets; The National article not readable. |
| MCI | Guéhi | £250,000 | Snippet only. Capology player profile: £270,000 per week, 5 years remaining worth about £70.2m. Spotrac 2026-27 payroll: £270,000 (£14.04m, to 2031). Salarysport: £300,000. |
| LIV | Barcola | £250,000 | Snippet only. Spotrac 2026-27 Liverpool payroll: £280,000. I could not find the Sportune/AnfieldWatch report or any other wage report in two searches; a Capology profile exists but no figure was shown. |
| ARS | Bruno G. | £250,000 | Snippet only. Planet Football: "Reports from The Telegraph, verified by SalaryLeaks, suggest [he] will now earn £250,000 every week" (up from £160,000 at Newcastle). An earlier Telegraph-based report had about £300,000 as his expectation.... |
| LIV | Araujo | £210,000 | Snippet only. Spotrac 2026-27 Liverpool payroll: £210,000. Capology: EUR 240,385 per week excluding bonuses for 2026-27 (Barcelona contract, roughly £205-210k). Press: Liverpool pay no loan fee and cover his entire salary, BUT he "has... |
| ARS | Gyökeres | £200,000 | Snippet only. Capology English player profile: £220,000 gross per week excluding bonuses (+£66,000 bonus = £286,000), 2026-27 fixed £11.44m, to June 2030. Spotrac 2026-27 payroll: £220,000. Older sightings at £200,000: Capology... |
| LIV | Wirtz | £200,000 | Snippet only. Capology player profile: currently earns an estimated £250,000 gross per week excluding bonuses; Capology 2026-27 club page £250,000; Spotrac 2026-27 £250,000. £200,000 appears only in the older National list (3 Aug 2026) and... |
| MUN | Šeško | £200,000 | Snippet only. FBref 2026-27 (Capology) and Capology profile: £210,000 fixed (+£63,000 bonus). United In Focus 2026/27: £225,000. bet365 (Jul 2026): £200,000. |
| MUN | De Ligt | £195,000 | Snippet only. FBref 2026-27 (Capology): £205,000. bet365 (Jul 2026) and TeamTalk: £195,000. United In Focus: £300,000 (outlier). Yardbarker list: £205,000. |
| CHE | Martinez | £190,000 | Salarysport FETCHED Chelsea page (2026/27): Emiliano Martínez £190,000. Spotrac 2026-27 payroll snippet: £180,000/wk, contract to 2029. |

Two need Layton's decision: **Bruno G. (£250,000)**: the Planet Football article says the Telegraph figure was "verified by SalaryLeaks", which may breach the no-SalaryLeaks rule; no Capology or Spotrac figure was found for him at Arsenal. **Van de Ven (£240,000)**: the same figure appears on SalaryLeaks, so Salarysport may have taken it from there; Capology still shows the old £130,000. **Rice (£300,000)** is reported as agreed but not yet signed.

## Still to do

1. Verify on the pages themselves. Every audit change was read from search snippets. Someone with a normal browser (or a session where capology.com and spotrac.com are reachable) should spot-check the biggest changes: Rogers, Caicedo, Palmer, João Pedro, A.Becker, Foden, Mount.
2. Resolve the 11 proposed changes not applied and the 28 doubtful rows (notably Van de Ven, Szoboszlai, Gakpo, Wirtz, Henderson (CRY), Maguire, Suzuki, Doku, Hall, Roefs: new contracts or figures that may include bonuses).
3. Second pass on the 69 held-back players if a better source appears. Add Dowman after 31 December 2026.
4. Deploy: push to the deploy branch and fast-forward main (needs Layton's go-ahead).

## Whole-squad pass (4 December 2026, second session of the day)

Scope widened from 'has played this season' to every player FPL lists at a club and has not left or gone out on loan (177 players had no wage). The National's five club salary guides (Arsenal, Chelsea, Man City, Liverpool, Man Utd; reachable from this environment with curl) gave 11. Eight research agents then covered the other 166 from Capology and Spotrac 2026/27 club lists as shown in search snippets (the sites themselves refuse automated readers: Capology with a Cloudflare challenge, Spotrac with a pay-per-crawl 402; neither was worked around). **90 added, 87 still without a publishable figure.** `wages.csv` now has 491 rows; `build.py` reports 0 unmatched.

Accepted: one named tracker with a clear 2026/27 figure for this player at this club (medium), or better. Held: Salarysport-only, Capology and Spotrac disagreeing by more than about 15%, figures from a previous club or before a 2026 contract, and anything whose only current figure is SalaryLeaks.

Flagged but added: Emersonn (IPS) £20,000 looks low for a record signing, both trackers agree; Xavi Simons (TOT) £195,000 rests on a July 2026 Capology-based list; Van den Berg (BRE) doubled to £40,000 with no new contract reported; Osorio (CRY, on loan) is a round £20,000; Coventry's Spotrac figures run above Capology's pre-promotion estimates; Beto (EVE) left on 1 September, the figure is his Everton contract. Held on the researcher's warning: Ruggeri (AVL, £120,000 conflicts with other reports), Dowman (ARS, £35,000 from 31 December 2026).

### Still without a publishable figure

| Club | Player | Mins | Best figure seen | Why not |
|---|---|---|---|---|
| ARS | Dowman | 29 | £35,000 | Capology lists an estimated gross fixed salary of £1,820,000 for 2026/27 (£35,000 a week); Sky Sports says the professional contract only takes effect on his 17th birthday, 31 December 2026, and until then he is on scholarship terms (widely reported as about £350 a week), so the figure is not yet in force on 4 December. |
| AVL | Harwood-Bellis | 292 | £120,000 | Capology's 2026/27 Villa table shows £120,000 in search snippets, but its own player profile is stale (still Southampton, £7,500 a week) and Salarysport shows about $36,450 a week, so the figures conflict; joined Villa from Southampton on 1 September 2026 and no press wage report was found. |
| AVL | Ruggeri | 158 | £120,000 | Capology's profile and 2026/27 Villa table agree on an estimated £120,000 gross a week excluding bonuses (deal signed 19 August 2026); Salarysport shows a much lower $29,700 a week and Capology's expiry date (2027) contradicts press reports of a deal to 2031, so treat as a rough estimate. |
| AVL | Bogarde | 16 | none | Capology pages conflict: the English profile and some 2026/27 tables show £30,000 a week, other language versions show £45,000; Salarysport shows £8,000, and a new contract was reported under discussion in May 2026 with no confirmation found. |
| AVL | Burrowes | 0 | none | Only Salarysport lists him (about $1,202 a week, in US dollars); he signed a new deal in March 2026 and no Capology, Spotrac or press figure was found. |
| AVL | Rowe | 0 | none | No current figure found; the only number seen was Salarysport's 2023/24 listing of £220 a week, which is stale. |
| AVL | Wright | 0 | none | Only Salarysport lists him (about $2,835 a week in 2026/27, in US dollars; £610 a week in 2024/25); no Capology, Spotrac or press figure was found. |
| AVL | Cissé | 0 | none | Only Salarysport lists him (about $1,315 a week, in US dollars); no Capology, Spotrac or press figure was found. |
| BHA | Yohanna | 12 | none | Signed from AIK in June 2026 on a five-year deal with terms undisclosed; no wage figure was found on Capology, Spotrac or in the press. |
| BHA | Azeez | 11 | none | Joined from Millwall in September 2026 on a four-year deal; Capology's profile is stale (Millwall, £7,000 a week) and a garbled snippet of its 2026/27 Brighton table suggested £45,000, which could not be confirmed. |
| BHA | O'Riley | 10 | £75,000 | Capology's 2026/27 Brighton table shows £75,000 a week, but its profile showed £65,000 for 2025/26 and £60,000 for 2024/25, Spotrac shows a flat £2.6m a year (£50,000 a week) through 2027 and Salarysport £49,000, so the figures conflict by more than 15%. |
| BHA | Coppola | 0 | none | He appears to have left the club: Brighton announced a permanent transfer to Paris FC in July 2026 (five-year deal, per AP), so no Brighton wage for 2026/27 applies. |
| BHA | Oriola | 0 | £570 | Only Salarysport lists him (£570 a week), and that appears to predate the new three-year contract he signed in June 2026; no other source found. |
| BHA | Tzimas | 0 | £20,000 | Capology's profile (£20,000 a week, contract to June 2030), bet365 News's Capology-based list of July 2026 and Spotrac (1.04m a year) all agree on £20,000, but the profile snapshot looks like 2025/26 and one snippet of Capology's 2026/27 table showed £30,000, so the current-season figure is unconfirmed; Salarysport shows £18,000. |
| BHA | Ibrahim | 0 | none | Only Salarysport figures (about £160 and £629 a week, inconsistent); no Capology, Spotrac or press figure found. |
| BOU | Di Gregorio | 0 | £90,000 | On season-long loan from Juventus (to 30 June 2027). Spotrac and Capology list £90,000 a week (£4.68m), but Calcio e Finanza (August 2026) reports his Juventus salary as about €3.7m gross a season (roughly £61,000 a week at about 0.86 £/€), a conflict of more than 15%; no report of what Bournemouth pay. |
| BRE | Furo | 0 | none | Capology 2026/27 table says £25,000 a week (£1.3m) but Spotrac 2026-27 payroll says £30,000 (£1.56m); the one source family disagrees with itself, so no figure given. |
| CHE | Penders | 285 | £40,000 | Spotrac 2026-27 table shows £2,080,000 / £40,000 a week, but the same site still describes the deal as 8 years averaging £520,000 (£10,000 a week, also TeamTalk's figure) and no new contract was reported; Salarysport says £27,000; Capology/FBref row blank. Conflicting, so not publishable. |
| CHE | Nicoll-Jazuli | 3 | none | Academy scholar (aged 16); first professional contract reported as due in January 2027; no wage figure anywhere. |
| CHE | Mheuka | 0 | none | Signed a new long-term Chelsea contract in summer 2026 (reported to 2031 or 2033) but no wage was reported and he is not in the Spotrac snippets; any older figure would predate the new deal. |
| CHE | Subuloye | 0 | none | Academy defender with a contract to at least 2030 (club announcement); no wage figure in any source. |
| COV | Rudoni | 972 | £20,000 | Spotrac 2026-27 lists £1,040,000 / £20,000 a week (to 2028), but Capology's estimate (2025-26, repeated in a bet365 News piece of July 2026) is £12,500 and Salarysport says £15,000; the gap may be a promotion uplift but that is unconfirmed, so treated as conflicting. |
| COV | Mfuni | 577 | none | On a season-long loan from Manchester City (to June 2027); not in Spotrac's Coventry table and no wage reported anywhere acceptable. |
| COV | Bidwell | 0 | £15,000 | Spotrac 2026-27 lists £780,000 / £15,000 a week (to 2027), but Capology via bet365 News (July 2026) and Salarysport both say £10,000; conflicting by 50%. |
| COV | Eccles | 0 | £10,000 | Spotrac 2026-27 lists £520,000 / £10,000 a week (to 2028), but Capology via bet365 News (July 2026) says £2,500 and Salarysport £7,100; badly conflicting. |
| COV | Shepherd | 0 | none | Teenage academy midfielder who signed his first professional contract in December 2025; terms undisclosed and no wage figure anywhere. |
| CRY | Ahanor | 160 | £20,000 | On loan from Atalanta for 2026/27 (he joins Chelsea in 2027); Spotrac's Palace table shows £20,000 a week but his own Spotrac page has blank salary cells, so it looks like a placeholder for a loanee; no other source. |
| CRY | Drakes-Thomas | 0 | none | No wage figure found; only a club announcement of his professional contract (no terms) and a Football Manager database value, which is not a real-world source. |
| EVE | Graham | 0 | £810 | Salarysport only (£810/week, contract to June 2027); not on Capology or Spotrac snippets; do not publish. |
| EVE | G. Pickford | 0 | £640 | Salarysport only (£640/week, and it lists his deal as ending June 2026, so possibly stale); do not publish. |
| FUL | Larsson | 174 | none | Joined Fulham from Eintracht Frankfurt on 1 Sept 2026 (loan with obligation, reported about €22m); Capology still shows his Frankfurt contract (€2.83m a year, about €54,400/week) and Salarysport shows €50,400/week; no figure for his Fulham terms found. |
| FUL | Ángel | 19 | none | Signed from Real Madrid on 1 Sept 2026, contract to June 2029; no wage report found and Capology/Spotrac snippets show nothing (TheSportsDB shows an unsourced £1.04m a year, not usable). |
| FUL | Kusi-Asare | 0 | £25,000 | Spotrac's £25,000/week is from his 2025/26 loan from Bayern; he signed a new five-year permanent contract on 27 June 2026 and no figure for that deal was found (Salarysport shows £17,000 and about €20,400). |
| FUL | Zepa | 0 | £280 | Salarysport only (£280-285/week, expiry listed as June 2026 so possibly stale); do not publish. |
| FUL | Kaiser | 0 | £770 | Salarysport only (£770/week); do not publish. |
| HUL | Belloumi | 933 | £14,000 | He signed a new contract to June 2029 on 3 Sept 2026; the only clean figure (Salarysport £14,000) predates it and the only post-extension figure seen comes from SalaryLeaks, which cannot be used. |
| HUL | Gourna-Douath | 369 | £30,000 | Joined from Salzburg on 15 Aug 2026 on a five-year deal; Salarysport only, and it conflicts with itself (£30,000 on the player page, £5,000 on the club page); Capology figure not visible. |
| HUL | Morita | 106 | none | Joined on a free from Sporting on 24 July 2026 (two years plus option); Capology profile is paywalled and Salarysport's £26,000 is listed with a June 2026 expiry, i.e. his old Sporting deal. |
| HUL | Drameh | 65 | £8,400 | LEFT Hull for Genoa permanently on 1 Sept 2026; Salarysport only (£8,400/week at Hull); no Capology figure seen. |
| HUL | Hughes | 0 | £10,000 | Capology and Spotrac both list £10,000 a week, but a new three-year deal to 2029 was reported in early September 2026 and Capology still shows the old June 2028 expiry, so the figure probably predates the new contract; Salarysport shows £14,000; the only post-renewal figure seen comes from SalaryLeaks and is not usable. |
| HUL | McCarthy | 0 | £1,500 | Capology 2026/27 Hull table shows £1,500 a week (£78,000 a year) but marks the row inactive (contract from Jan 2025); not found on Spotrac; snippet too unclear to publish. |
| HUL | Dowell | 0 | £20,000 | Conflict: Spotrac 2026-27 payroll £20,000 a week (expiry 2027) versus Capology player profile £15,000 a week; Capology club-table row was unreadable in snippets. |
| IPS | Walle Egeli | 19 | £20,000 | Conflict: Spotrac 2026-27 payroll £20,000 a week (expiry 2029) versus Capology about £15,000 a week (£975,000 total with bonus, expiry June 2028); a 33% gap. |
| LEE | Bard | 161 | none | On loan from Nice since 1 Sept 2026; only Capology figure seen is his Nice deal for 2025/26 (EUR 62,885/wk, EUR 3.27m/yr), no 2026/27 Leeds figure and no report of the wage split; Salarysport shows AU$32,130/wk at Leeds (not used). |
| LEE | Bahoya | 11 | none | On loan from Eintracht Frankfurt (obligation to buy) since Sept 2026; no Capology/Spotrac figure visible; only Salarysport (GBP 21,000/wk, Frankfurt deal) and Footmercato (EUR 58k/wk), which conflict. |
| LEE | Lienou | 0 | none | Youth player; did not appear in any Leeds salary result (club-level searches only, no individual search run). |
| LEE | Cresswell | 0 | none | Youth player; did not appear in any Leeds salary result (club-level searches only, no individual search run). |
| LEE | Cairns | 0 | £10,000 | Capology and Spotrac both give GBP 10,000/wk for 2025/26, but that deal expired June 2026 and he signed a new two-year contract (to 2028) in summer 2026; no 2026/27 figure seen; Salarysport says GBP 8,500. |
| LEE | Zetterer | 0 | none | Joined Leeds from Eintracht Frankfurt in late Aug 2026 (three-year deal); Capology profile still shows his Frankfurt contract (EUR 72,500/wk for 2026-27); the only Leeds-specific figure found was on SalaryLeaks, which cannot be used. |
| LIV | Koumas | 148 | £5,000 | Salarysport only (GBP 5,000/wk, and it lists him under Hull City, his 2025/26 loan club); no Capology or Spotrac row visible. |
| LIV | Jaros | 0 | £22,000 | Salarysport only (GBP 22,000/wk, contract to 2028); Spotrac page is stale (GBP 364,000/yr = GBP 7,000/wk, 2024 deal, also quoted by TEAMtalk); he signed a new deal in 2025, terms unreported. |
| LIV | Davies | 0 | none | Third-choice/youth goalkeeper; did not appear in any Liverpool salary result (no individual search run). |
| LIV | Lucky | 0 | none | Youth player; did not appear in any Liverpool salary result (no individual search run). |
| LIV | McConnell | 0 | none | New five-year deal signed Aug 2025 (to 2030), terms unreported; no Capology/Spotrac figure visible in search results; not in The National's 2026/27 Liverpool list. |
| LIV | Danns | 0 | none | Only figure found is Salarysport's GBP 220/wk from Feb 2024 (via SportBible), which predates his 2025 long-term contract; nothing for 2026/27. |
| MCI | Allan | 41 | £59,000 | Signed from Palmeiras 31 Aug 2026 on a five-year deal; Salarysport only (GBP 59,000/wk, to 2031); Capology profile still lists him at Palmeiras with no visible figure; no press wage report found. |
| MCI | McAidoo | 32 | none | Academy player; no figure in any source searched (not in The National's 2026/27 City list). |
| MCI | Braithwaite | 1 | none | Academy player; no figure in any source searched (not in The National's 2026/27 City list). |
| MCI | Rulli | 0 | none | Signed from Marseille 12 Aug 2026 on a two-year deal; Capology profile still shows his Marseille contract (EUR 52,500/wk for 2026-27), so stale pre-transfer; no City wage reported. |
| MCI | Samba | 0 | none | Academy player; no figure in any source searched. |
| MUN | Lacey | 66 | £20,000 | Yardbarker lists GBP 20,000/wk (contract to 2029), apparently citing Capology, but the same article cites SalaryLeaks for some figures so provenance is unclear; Salarysport says GBP 1,600/wk (to 2027); Capology's own row could not be seen. Conflicting, so low. |
| MUN | Darlow | 0 | none | Joined United on a free in July 2026 (to 2028); Capology shows N/A for 2026-27 and Spotrac still shows his Leeds deal; Yardbarker lists GBP 35,000/wk but with unclear provenance (article partly cites SalaryLeaks, whose own figure was ignored); Salarysport only in USD (about $39,900/wk). |
| MUN | Bendito Mantato | 0 | £2,500 | Only Salarysport lists him (£2,500; other currency pages vary); not in Capology or Spotrac snippets, so not publishable. |
| NEW | Miley | 0 | none | No figure found for Mason Miley; results only return his brother Lewis Miley (£45,000), which must not be used. |
| NEW | Pivas | 0 | none | Capology has a profile but no weekly figure for Newcastle in snippets; not seen in Spotrac payroll snippets. |
| NEW | Salia | 0 | none | No wage figure found in Capology, FBref or Spotrac snippets. |
| NEW | Mills | 0 | none | No wage figure found. |
| NEW | Thompson | 0 | none | No wage figure found. |
| NFO | O.Richards | 0 | £30,000 | Spotrac 2026-27 lists £30,000 (2025-26 page £25,000), but bet365 News, Wikipedia and Spotrac's own log say he joined Aris on 21 August 2026, so he appears to have left the club; do not publish. |
| NFO | Benda | 0 | none | Signed on a free in August 2026 (one year plus option); Spotrac 2026-27 row is blank and Capology shows no entry; only figure is his old Fulham deal (£10,000), which is stale. |
| SUN | Tutierov | 83 | none | Not found in Capology, FBref wages or Spotrac snippets; only old undated Salarysport figures (£310 and £1,600), not usable. |
| SUN | Jocelin.T | 25 | none | Only Salarysport lists him ($20,250/week in USD, contract to 2030); no Capology or Spotrac figure surfaced, so no publishable figure. |
| SUN | J.Angulo | 9 | none | No figure found; the Capology 'Juan Angulo' profile is a different, 36-year-old Colombian defender, and Nilson Angulo is another player. |
| SUN | Mundle | 1 | £21,000 | Salarysport gives 21,000/week but still shows the 2028 expiry; he signed a new deal to 2030 in late August 2026 (beIN, SI) with no wage reported, and no Capology/Spotrac figure surfaced. |
| SUN | Ellborg | 0 | none | No wage figure found in Capology, Spotrac or press snippets (joined from Malmo on 31 January 2026). |
| SUN | Browne | 0 | none | Conflicting and stale: Capology profile shows 572,000/year (11,000/week) for 2025/26 while on loan at Middlesbrough, Spotrac 780,000/year (15,000/week), Salarysport 41,000/week; no clear 2026/27 figure. |
| SUN | Proctor | 0 | £215 | Salarysport alone lists 215/week (contract to June 2027); academy player, no other source. |
| SUN | Jones | 0 | £410 | Salarysport alone lists 410/week with a contract shown as expiring June 2026, so it is probably stale; no other source. |
| TOT | Van Hecke | 1125 | £50,000 | Joined Spurs from Brighton for a reported 52m in June 2026; the only figure is Capology's 50,000/week for his old Brighton deal (2025/26), Salarysport says 55,000; no Tottenham wage reported anywhere found. |
| TOT | Williams-Barnett | 181 | none | No reliable figure: Salarysport shows a jumbled/unclear entry and an old 290/week scholar figure; nothing on Capology or Spotrac. |
| TOT | Moore | 89 | £5,000 | 5,000/week (Capology via bet365 and Spurs-Web) predates the new long-term contract of August 2025; no figure for the new deal; he is on loan at FC Koln for 2026/27. |
| TOT | Tosin | 75 | £120,000 | Capology shows 120,000/week for 2026/27 but the profile still describes his Chelsea contract to 2028; he joined Spurs on 1 September 2026 and no Spurs wage is reported; Salarysport says 72,000. |
| TOT | Dubravka | 0 | none | Joined Spurs as a free agent on 1 July 2026; Capology's 40,000/week is his old Burnley deal, and the only Spurs-specific figure comes from SalaryLeaks, which cannot be used. |
| TOT | Byfield | 0 | none | No wage figure found for this academy player. |
| TOT | Rowswell | 0 | none | No wage figure found for this academy player. |
| TOT | Olusesi | 0 | £1,400 | An article from 2024/25 put him on 72,800/year (1,400/week) at 17; no current or named-database figure, so not publishable. |
| TOT | Gunter | 0 | none | No wage figure found for this academy goalkeeper. |

## Capology club pages, 8 December 2026

Layton saved all 20 Capology club salary pages (2026-27, GBP, gross fixed weekly; 693 rows) from his own browser. They were matched to FPL by name within each club (581 matched; 3 spelling aliases: Yarmoliuk, Dasilva, Yeremy). Rows marked inactive (loaned out or unregistered) were ignored. Rule applied: Capology's current club page replaces figures from older Capology snippets, July/August snapshots (The National, bet365 News), Salarysport, minor outlets and 'wage not reported' notes; a newer named press report of a new deal is kept.

- **158 wages changed** to Capology's current figure (table below).
- **175 confirmed** (within 2%) and relabelled 'Capology estimate, 2026/27' with the club page as source.
- **47 players added.**
- **Kept, Capology differs:** Rice £300k (Guardian/TEAMtalk, new deal Nov 2026; Capology £260k), Tonali £275k (Sky Sports; Capology £200k), Grealish £300k (Capology splits it: Everton loan £225k + Man City £75k).
- **Removed (left the league):** CHE Sánchez, EVE Beto, HUL Millar, NEW Woltemade, CRY J.Rak-Sakyi, FUL De Fougerolles, HUL Akintola.
- **Still without a wage:** 43 FPL-listed players (not on Capology's pages, or no figure shown): TOT Williams-Barnett (269 min), LIV Koumas (174 min), SUN Tutierov (92 min), CHE Nicoll-Jazuli (3 min), LIV McConnell (1 min), MCI Braithwaite (1 min), ARS Nelson (0 min), AVL Burrowes (0 min), AVL Rowe (0 min), BHA Coppola (0 min), BHA Oriola (0 min), BHA Ibrahim (0 min), CHE Mheuka (0 min), CHE Subuloye (0 min), COV Dovin (0 min), COV Shepherd (0 min), CRY Drakes-Thomas (0 min), CRY Uche (0 min), EVE Graham (0 min), EVE G. Pickford (0 min), FUL Zepa (0 min), FUL Kaiser (0 min), HUL McCarthy (0 min), LEE Lienou (0 min), LEE Cresswell (0 min), LIV Lucky (0 min), LIV Danns (0 min), LIV Chambers (0 min), MCI Samba (0 min), MUN Bendito Mantato (0 min), NEW Miley (0 min), NEW Pivas (0 min), NEW Salia (0 min), NEW Mills (0 min), NEW Thompson (0 min), NFO O.Richards (0 min), NFO McDonnell (0 min), TOT Byfield (0 min), TOT Rowswell (0 min), TOT Olusesi (0 min), TOT Gunter (0 min), SUN Proctor (0 min), SUN Jones (0 min).

### Changed

| Club | Player | Old | New | Change | Old source |
|---|---|---|---|---|---|
| MCI | Doku | £120,000 | £280,000 | +133% | Reported estimate; new contract signed August 2026, new wage |
| TOT | Van de Ven | £240,000 | £130,000 | -46% | Salarysport estimate, 2026/27; new deal reported at about €7 |
| LIV | A.Becker | £150,000 | £250,000 | +67% | The National estimate, 2026/27 |
| AVL | Suzuki | £15,000 | £110,000 | +633% | Salarysport estimate, 2026 |
| LIV | Szoboszlai | £250,000 | £320,000 | +28% | TEAMtalk (citing Blikk) estimate, 2026/27 |
| TOT | Pedro Porro | £85,000 | £150,000 | +76% | Capology estimate, 2026/27 |
| FUL | Berge | £55,000 | £120,000 | +118% | Capology estimate, 2026/27 |
| AVL | Gomes | £105,000 | £170,000 | +62% | Capology estimate, 2026/27 |
| LIV | Gakpo | £250,000 | £310,000 | +24% | Capology estimate, 2026/27 |
| MUN | Baleba | £90,000 | £150,000 | +67% | UnitedInFocus (citing UK media reports) |
| LIV | Wirtz | £200,000 | £250,000 | +25% | The National estimate, 2026/27 |
| NEW | Elanga | £100,000 | £150,000 | +50% | Capology estimate |
| NEW | Barnes | £80,000 | £125,000 | +56% | Capology estimate, 2026/27 |
| AVL | Mings | £70,000 | £110,000 | +57% | Reported estimate (unconfirmed; Salarysport lists £105,000) |
| MUN | Cunha | £180,000 | £220,000 | +22% | Capology estimate, 2026/27 |
| NEW | Joelinton | £150,000 | £190,000 | +27% | Capology estimate, 2026/27 |
| BOU | Evanilson | £85,000 | £125,000 | +47% | Capology estimate, 2026/27 |
| SUN | Brobbey | £60,000 | £100,000 | +67% | Capology estimate, 2026/27 |
| EVE | Maitland-Niles | £53,000 | £90,000 | +70% | Salarysport, 2026/27 |
| BRE | Jensen | £45,000 | £80,000 | +78% | Salarysport |
| EVE | Hackney | £56,000 | £90,000 | +61% | Salarysport, 2026/27 |
| LEE | Aaronson | £48,000 | £80,000 | +67% | Salarysport |
| TOT | Richarlison | £90,000 | £120,000 | +33% | Capology estimate, 2026/27 |
| BOU | Kluivert | £80,000 | £110,000 | +38% | Capology estimate, 2026/27 |
| FUL | Iwobi | £80,000 | £110,000 | +38% | Capology estimate, 2026/27 |
| AVL | Maatsen | £100,000 | £130,000 | +30% | Capology estimate, 2026/27 |
| MCI | Matheus N. | £130,000 | £160,000 | +23% | The National, Man City salaries 2026/27 |
| MCI | Semenyo | £150,000 | £180,000 | +20% | The National, Man City salaries 2026/27 |
| MUN | Maguire | £150,000 | £180,000 | +20% | The National, Man Utd salaries 2026/27 |
| NEW | Wissa | £140,000 | £170,000 | +21% | Capology estimate |
| NEW | J.Ramsey | £120,000 | £150,000 | +25% | Capology estimate, 2026/27 |
| LIV | Barcola | £250,000 | £280,000 | +12% | Sportune via AnfieldWatch/LiveScore |
| MCI | Donnarumma | £250,000 | £275,000 | +10% | FourFourTwo estimate, 2026/27 |
| BOU | Tavernier | £65,000 | £90,000 | +38% | Capology estimate, 2026/27 |
| BRE | Kelleher | £55,000 | £80,000 | +45% | Capology estimate, 2026/27 |
| FUL | Robinson | £60,000 | £85,000 | +42% | Capology estimate, 2026/27 |
| NFO | Kalimuendo | £60,000 | £35,000 | -42% | Spotrac Forest estimate (low confidence) |
| BOU | Rayan | £45,000 | £70,000 | +56% | Capology estimate, 2026/27 |
| FUL | King | £20,000 | £45,000 | +125% | Salarysport, 2026/27 |
| FUL | Sessegnon | £50,000 | £75,000 | +50% | Capology estimate, 2026/27 |
| CRY | Timber | £58,000 | £80,000 | +38% | Salarysport, 2026/27 |
| EVE | Röhl | £49,000 | £70,000 | +43% | Salarysport, 2026/27 |
| ARS | Gyökeres | £200,000 | £220,000 | +10% | Capology estimate, 2026/27 |
| ARS | Eze | £180,000 | £200,000 | +11% | Capology estimate, 2026/27 |
| AVL | Onana | £140,000 | £160,000 | +14% | Capology estimate, 2026/27 |
| AVL | Kamara | £150,000 | £170,000 | +13% | Capology estimate, 2026/27 |
| LIV | Isak | £280,000 | £300,000 | +7% | The National estimate, 2026/27 |
| LIV | Gravenberch | £280,000 | £300,000 | +7% | Sports Mole estimate, 2026/27 |
| MCI | Foden | £280,000 | £300,000 | +7% | The National, Man City salaries 2026/27 |
| MCI | Cherki | £180,000 | £200,000 | +11% | Capology / TeamTalk estimate, 2026/27 |
| MUN | B.Fernandes | £300,000 | £320,000 | +7% | Capology / TeamTalk estimate, 2026/27 |
| MUN | Mbeumo | £150,000 | £170,000 | +13% | Capology estimate, 2026/27 |
| NEW | Botman | £140,000 | £160,000 | +14% | Capology estimate, 2026/27 |
| FUL | Andersen | £90,000 | £110,000 | +22% | Capology estimate, 2026/27 |
| FUL | Smith Rowe | £70,000 | £90,000 | +29% | Capology estimate, 2026/27 |
| LEE | Calvert-Lewin | £100,000 | £120,000 | +20% | Capology estimate, 2026/27 |
| CRY | Mingueza | £60,000 | £80,000 | +33% | Salarysport, 2026/27 |
| MCI | Guéhi | £250,000 | £270,000 | +8% | The National, Man City salaries 2026/27 |
| MUN | Lammens | £60,000 | £80,000 | +33% | The National, Man Utd salaries 2026/27 |
| NFO | I.Sangaré | £75,000 | £95,000 | +27% | Capology estimate, 2026/27 |
| LIV | Kerkez | £75,000 | £90,000 | +20% | Capology estimate, 2026/27 |
| BRE | Damsgaard | £75,000 | £90,000 | +20% | Capology estimate, 2026/27 |
| FUL | Bassey | £45,000 | £60,000 | +33% | Capology estimate, 2026/27 |
| LEE | Tanaka | £30,000 | £45,000 | +50% | Spotrac estimate, 2026/27 |
| NEW | Thiaw | £75,000 | £90,000 | +20% | Capology estimate, 2026/27 |
| BRE | O.Dango | £65,000 | £80,000 | +23% | Capology estimate, 2026/27 |
| ARS | Mosquera | £55,000 | £70,000 | +27% | Capology estimate, 2026/27 |
| ARS | Zubimendi | £75,000 | £90,000 | +20% | The National, Arsenal salaries 2026/27 |
| ARS | Meslier | £30,000 | £45,000 | +50% | The National salary guide, 2026/27 (August 2026) |
| CHE | Anselmino | £35,000 | £50,000 | +43% | The National salary guide, 2026/27 (August 2026) |
| MCI | Lewis | £25,000 | £40,000 | +60% | The National salary guide, 2026/27 (August 2026) |
| LIV | Mamardashvili | £85,000 | £100,000 | +18% | The National salary guide, 2026/27 (August 2026) |
| NEW | Burn | £77,000 | £90,000 | +17% | Salarysport estimate, 2026/27 |
| TOT | Mudryk | £97,000 | £110,000 | +13% | Reported estimate; Chelsea wage; on loan at Spurs for 2026/2 |
| EVE | Dibling | £37,000 | £50,000 | +35% | Salarysport, 2026/27 |
| CRY | Khalaili | £48,000 | £60,000 | +25% | Salarysport, 2026/27 |
| CHE | Gittens | £108,000 | £120,000 | +11% | The National salary guide, 2026/27 (August 2026) |
| ARS | Raya | £150,000 | £140,000 | -7% | The Hard Tackle (citing TEAMtalk) estimate, 2026/27 |
| AVL | Buendía | £75,000 | £85,000 | +13% | Aston Villa News estimate, 2026/27 |
| MCI | Rúben | £250,000 | £260,000 | +4% | Capology / The National estimate, 2026/27 |
| MCI | Aït-Nouri | £120,000 | £130,000 | +8% | Capology / The National estimate, 2026/27 |
| MUN | Šeško | £200,000 | £210,000 | +5% | Capology / bet365 estimate, 2026/27 |
| MUN | De Ligt | £195,000 | £205,000 | +5% | Capology estimate, 2026/27 |
| MUN | Ugarte | £120,000 | £130,000 | +8% | Capology estimate, 2026/27 |
| MUN | Martinez | £120,000 | £130,000 | +8% | Capology / Goal estimate, 2026/27 |
| MUN | Amad | £120,000 | £130,000 | +8% | Capology estimate, 2026/27 |
| MUN | Dalot | £85,000 | £95,000 | +12% | Capology estimate, 2026/27 |
| NEW | Hall | £75,000 | £65,000 | -13% | Reported estimate; new contract signed September 2026, new w |
| NFO | Wood | £90,000 | £100,000 | +11% | Capology estimate, 2026/27 |
| TOT | Kulusevski | £110,000 | £120,000 | +9% | Capology estimate, 2026/27 |
| TOT | Bentancur | £75,000 | £85,000 | +13% | Capology estimate, 2026/27 |
| BOU | Christie | £75,000 | £85,000 | +13% | Capology estimate, 2026/27 |
| ARS | Lewis-Skelly | £45,000 | £55,000 | +22% | Capology estimate, 2026/27 |
| AVL | Cash | £100,000 | £110,000 | +10% | Capology estimate, 2026/27 |
| AVL | Pau | £100,000 | £110,000 | +10% | Capology estimate, 2025/26 |
| BOU | Scott | £40,000 | £50,000 | +25% | Spotrac payroll, 2026/27 |
| CRY | Wharton | £35,000 | £45,000 | +29% | Capology estimate, 2025/26 |
| FUL | Tete | £75,000 | £65,000 | -13% | Salarysport, 2026/27 |
| LIV | Ngumoha | £25,000 | £35,000 | +40% | The National, Liverpool salaries 2026/27 |
| MCI | Khusanov | £100,000 | £110,000 | +10% | The National, Man City salaries 2026/27 |
| MUN | Mainoo | £150,000 | £160,000 | +7% | The National, Man Utd salaries 2026/27 |
| MUN | Dorgu | £40,000 | £50,000 | +25% | The National, Man Utd salaries 2026/27 |
| MUN | Heaven | £25,000 | £35,000 | +40% | The National, Man Utd salaries 2026/27 |
| TOT | Tel | £55,000 | £65,000 | +18% | bet365 News club wage list, July 2026 (Capology agrees) |
| LEE | Longstaff | £80,000 | £90,000 | +12% | Spotrac |
| BRE | Collins | £30,000 | £40,000 | +33% | Capology estimate, 2026/27 |
| CHE | Martinez | £190,000 | £180,000 | -5% | Salarysport estimate, 2026/27 |
| CHE | Lacroix | £180,000 | £190,000 | +6% | Salarysport estimate, 2026/27 |
| NEW | Osula | £25,000 | £35,000 | +40% | Capology estimate, 2026/27 |
| AVL | Garnacho | £110,000 | £120,000 | +9% | Capology estimate, 2026/27 (Chelsea wage; on loan at Villa) |
| BOU | Gannon-Doak | £30,000 | £40,000 | +33% | Spotrac payroll, 2026/27 |
| LEE | James | £75,000 | £85,000 | +13% | Capology estimate (current contract) |
| LIV | Tsimikas | £75,000 | £85,000 | +13% | The National, Liverpool salaries 2026/27 |
| MCI | Vitor Reis | £40,000 | £50,000 | +25% | The National, Man City salaries 2026/27 |
| TOT | Bergvall | £60,000 | £70,000 | +17% | Capology estimate, 2026/27 |
| LIV | Leoni | £55,000 | £65,000 | +18% | The National salary guide, 2026/27 (August 2026) |
| BHA | Osman | £20,000 | £30,000 | +50% | Capology estimate, 2026/27 |
| LIV | Bradley | £75,000 | £85,000 | +13% | Capology estimate, 2026/27 |
| FUL | Muniz | £73,000 | £65,000 | -11% | Salarysport, 2026/27 |
| COV | Mason-Clark | £12,000 | £20,000 | +67% | Capology |
| AVL | George Hemmings | £2,200 | £10,000 | +355% | Salarysport estimate, 2026 |
| COV | van Ewijk | £12,500 | £20,000 | +60% | Capology estimate, 2026/27 |
| COV | Sakamoto | £7,500 | £15,000 | +100% | bet365 News Coventry wages, July 2026 |
| HUL | Ajayi | £17,500 | £25,000 | +43% | Capology estimate, 2026/27 |
| IPS | Furlong | £27,500 | £35,000 | +27% | bet365 News Ipswich wages, July 2026 |
| BRE | Hickey | £63,000 | £70,000 | +11% | Salarysport Brentford wages, 2026 |
| CRY | Mitchell | £57,000 | £50,000 | -12% | Salarysport, 2026/27 |
| COV | Thomas | £9,000 | £15,000 | +67% | bet365 News Coventry wages, July 2026 |
| MUN | Zirkzee | £105,000 | £110,000 | +5% | Capology estimate, 2026/27 |
| MUN | Yoro | £115,000 | £120,000 | +4% | Capology estimate, 2026/27 |
| FUL | Castagne | £65,000 | £70,000 | +8% | Capology estimate, 2026/27 |
| HUL | Giles | £35,000 | £40,000 | +14% | Capology estimate, 2026/27 |
| NFO | Milenković | £105,000 | £110,000 | +5% | Spotrac estimate, 2026/27 |
| COV | Dasilva | £15,000 | £20,000 | +33% | bet365 News Coventry wages, July 2026 |
| EVE | O'Brien | £50,000 | £45,000 | -10% | Salarysport, 2026/27 |
| LIV | Nyoni | £25,000 | £30,000 | +20% | The National, Liverpool salaries 2026/27 |
| NEW | J.Murphy | £35,000 | £40,000 | +14% | Capology estimate, 2026/27 |
| TOT | Fernandes | £175,000 | £180,000 | +3% | Planet Football (via LiveScore) Spurs wage ranking |
| AVL | Abraham | £140,000 | £145,000 | +4% | Capology estimate, 2026/27 |
| BRE | Carvalho | £40,000 | £45,000 | +12% | Capology estimate, 2026/27 |
| IPS | McAteer | £20,000 | £25,000 | +25% | Capology estimate, 2026/27 |
| LEE | Gruev | £15,000 | £20,000 | +33% | Capology estimate, 2026/27 |
| NFO | Dominguez | £35,000 | £40,000 | +14% | Capology estimate, 2026/27 |
| EVE | Alcaraz | £20,000 | £25,000 | +25% | Capology estimate, 2026/27 |
| EVE | Travers | £25,000 | £30,000 | +20% | Capology estimate, 2026/27 |
| FUL | J.Cuenca | £25,000 | £30,000 | +20% | Capology estimate, 2026/27 |
| FUL | Lecomte | £30,000 | £35,000 | +17% | Capology estimate, 2026/27 |
| LEE | Mateo Joseph | £15,000 | £20,000 | +33% | Capology estimate, 2026/27 |
| TOT | Austin | £15,000 | £20,000 | +33% | Capology estimate, 2026/27 |
| TOT | Xavi | £195,000 | £200,000 | +3% | Capology estimate, 2026/27 (via bet365 News, July 2026) |
| AVL | Alysson | £33,000 | £30,000 | -9% | Salarysport estimate, 2026 |
| FUL | Affengruber | £62,000 | £65,000 | +5% | Salarysport, 2026/27 |
| FUL | Palacios | £27,000 | £30,000 | +11% | Salarysport, 2026/27 |
| COV | Cherif | £33,000 | £30,000 | -9% | Salarysport estimate, 2026/27 |
| HUL | McNair | £12,500 | £15,000 | +20% | bet365 News Hull wages, July 2026 |
| CRY | Matthews | £12,500 | £15,000 | +20% | Capology estimate, 2026/27 |
| CRY | Disasi | £78,000 | £80,000 | +3% | Salarysport, 2026/27 |
| FUL | Charles | £58,000 | £60,000 | +3% | Salarysport, 2026/27 |

### Added

TOT Van Hecke £170,000, AVL Harwood-Bellis £120,000, AVL Ruggeri £120,000, TOT Tosin £120,000, BOU Di Gregorio £90,000, BHA O'Riley £75,000, FUL Larsson £70,000, MCI Rulli £65,000, LEE Bard £60,000, MCI Allan £50,000, ARS Dowman £45,000, AVL Bogarde £45,000, BHA Azeez £45,000, HUL Morita £45,000, BHA Yohanna £40,000, CHE Penders £40,000, TOT Dubravka £40,000, LEE Zetterer £35,000, MUN Darlow £35,000, BHA Tzimas £30,000, MCI McAidoo £30,000, BRE Furo £25,000, LEE Bahoya £25,000, AVL Cissé £20,000, COV Rudoni £20,000, CRY Ahanor £20,000, FUL Kusi-Asare £20,000, FUL Ángel £20,000, HUL Dowell £20,000, HUL Gourna-Douath £20,000, IPS Walle Egeli £20,000, MUN Lacey £20,000, COV Bidwell £15,000, HUL Belloumi £15,000, LEE Cairns £15,000, LIV Jaros £15,000, NFO Benda £15,000, SUN Mundle £15,000, SUN Browne £15,000, COV Mfuni £10,000, COV Eccles £10,000, HUL Hughes £10,000, SUN Ellborg £10,000, SUN Jocelin.T £10,000, AVL Wright £8,000, LIV Davies £8,000, SUN J.Angulo £8,000

## Contract write-ups for the 50 most-searched players, 21 December 2026

After Google's December 2026 updates demoted the whole site (positions about 9 → 30-90 from 14 Dec; no manual action; 531 pages still indexed), 49 sourced write-ups were added to `player_notes.json` for the most-searched player pages (53 in total with Haaland, Saka, Rice and Palmer). Max Dowman was held back: his only wage detail had no citable source.

Wages were **not** changed. Research agents reported lower "Capology" figures for several players (Alisson, Kerkez, Caicedo, Gibbs-White and others), but those came from older articles quoting Capology. Capology's own club pages, read on 8 December, match our figures. Write-ups now state "Capology's current estimate, used on this page, is £X" next to other outlets' figures, so the page never contradicts itself.

To re-check at the next wage review (other outlets differ from Capology by more than 15%):
- Alisson: Capology £250k; The National (Aug 2026) and TEAMtalk £150k.
- Bruno Fernandes: Capology £320k; the Guardian about £250k after the Champions League rise.
- Wirtz: Capology £250k; TEAMtalk £195k basic (up to about £245k with bonuses).
- Kerkez: Capology £90k; The National and TEAMtalk £75k.
- Caicedo: Capology £250k; no press figure for the April 2026 deal.
- Maguire: Capology £180k, but the Times and Fabrizio Romano report a pay cut to £100k-£120k on the April 2026 deal. Likely out of date.
- Rico Lewis: Capology £40k; TEAMtalk £25k (low confidence).
- No press support at all for our figures: Bouaddi (£150k), Jordan Henderson, McNeil, Darlow, Heaton, Emegha, Lewis-Potter, Chilwell, Rudoni, Lacey.

Data fixes: Konsa's and Awoniyi's contract dates cleared (both were from their previous clubs). Grealish's source link (404) replaced with TEAMtalk, and the unverified "Everton pay about 90%" claim removed.

## Contract write-ups, second 50, 23 December 2026

Another 49 sourced write-ups added (102 in total). Tyler Fletcher held back: his background facts rest only on Wikipedia. Contract dates that research agents worked out from a deal's length (Mbaye, Meslier, Kepa, Dedic) are left blank in the write-ups; the pages fall back to Capology's dates, except Mbaye, whose Capology date (2027) was his PSG contract and has been cleared in `wages.csv`.

No wages changed. Write-ups state "Capology's current estimate, used on this page" next to other outlets' figures.

For the next wage review:
- James Trafford: Capology £100k; talkSPORT (via Planet Football) £170k. Low confidence, one report.
- Micky van de Ven: Capology £130k; De Telegraaf reports about €15m a year on his August 2026 deal, which would make him Spurs' best paid. Big gap; worth a proper check.
- Amad Diallo: Capology £130k; the Sun (via Goal) £90k, reported before his January 2025 deal was signed.
- Youri Tielemans: Capology £250k; only a fan site gives £200k.
- Iliman Ndiaye: Capology £180k; Planet Football had £45k at Everton before his move to City. A rise is expected, but four times is large.

Contract dates in `wages.csv` that look out of date (each write-up already shows the sourced date, which overrides these on the page):
- Onana 2031 (new deal Nov 2026)
- Fernández-Pardo 2031
- Madjo 2031
- Ferguson 2029
- Timber 2031 (confirmed 16 Dec 2026; the source text's "November" is wrong)
- Neto 2032
- Danso, Araujo and Wan-Bissaka: our date is the loan's end; their parent-club contracts run longer
