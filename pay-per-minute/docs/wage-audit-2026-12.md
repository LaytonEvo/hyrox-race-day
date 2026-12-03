# Wage audit, December 2026

Run on 3 December 2026 (turn 1 of the 'all players in, every wage checked' task). `wages.csv` now has 325 players.

## Method

- An audit script flagged 63 of the 311 existing rows: weak or 'new deal, wage not reported' sources, 2025-dated sources, loans, figures over £300k or under £10k, and wages far from the club's median.
- 48 flagged rows were re-researched by agents (2 searches each). A figure was changed only when a major outlet stated it, or two independent trackers agreed within about 15%. The other 15 flags were plausible (academy wages, genuine top earners) and left as they are.
- 44 fringe players (the most-played of the 94 never searched before) were researched; only medium or high confidence figures were added.

## Wages changed

| Club | Player | Old | New | Source | Why |
|---|---|---|---|---|---|
| MCI | Foden | £225,000 | £280,000 | The National, Man City salaries 2026/27 | The National and Salarysport both £280k after his July 2026 deal |
| MUN | Mount | £250,000 | £150,000 | The National, Man Utd salaries 2026/27 | The National and Capology both £150k |
| TOT | Van de Ven | £100,000 | £240,000 | Salarysport and Capology estimates, 2026/27 | New deal Aug 2026: Salarysport £240k, Capology £245k |
| COV | Simms | £35,000 | £25,000 | Capology estimate, 2026/27 | Capology and bet365 £25k, Salarysport £27k |

## Sources relabelled (figure confirmed, better source named)

| Club | Player | Was | Now |
|---|---|---|---|
| HUL | Butland | Reported estimate (unconfirmed; SalarySport lists £25,000) | Salarysport Hull wages, 2026/27 |
| IPS | Fatawu | Reported estimate (unconfirmed; SalarySport lists £43,000) | Salarysport estimate, 2026/27 |
| BHA | Ayari | Reported estimate (unconfirmed; SalarySport lists £8,300) | Salarysport estimate, 2026/27 |
| CRY | Richards | Reported estimate (unconfirmed; Spotrac lists £60,000) | Salarysport and Capology estimates, 2026/27 |
| HUL | Targett | Reported estimate (unconfirmed; SalarySport lists £79,000) | Salarysport estimate, 2026/27 |

Also confirmed without a change (source already named): Timber, Grealish (loan, Everton pay about 90%), Mudryk (Chelsea wage, loan split unknown), Pau, Wharton, Greaves, Clarke, Philogene, Bogle, Bijol, Enzo (£350k), McAtee, Jair Cunha, Yates, Hume, Danso.

## Still unsure (figure kept, source note unchanged)

Sources conflict or a new deal's wage hasn't been reported: Mings, Barkley, João Pedro, Doku, Pope, Livramento, Hall, Schär, Petrović, Thiago, Gomez, Wright, Henderson, Ömür, McBurnie, Slater, Palacios, Enciso, Núñez, Kalimuendo, E.Le Fée, Roefs, Scott. The two-monthly wage check re-tests these.

## Added (14)

| Club | Player | Weekly | Source |
|---|---|---|---|
| NFO | I.Sangaré | £75,000 | Capology estimate, 2026/27 |
| TOT | Bergvall | £60,000 | Capology estimate, 2026/27 |
| ARS | Mosquera | £55,000 | Capology estimate |
| LEE | James | £67,000 | Salarysport estimate, 2026 |
| LIV | Tsimikas | £75,000 | The National, Liverpool salaries 2026/27 |
| CHE | Quenda | £61,000 | Salarysport estimate, 2026/27 |
| HUL | Gelhardt | £20,000 | Salarysport estimate, 2026/27 |
| NEW | Touré | £28,000 | Salarysport estimate |
| IPS | Furlong | £27,500 | bet365 News Ipswich wages, July 2026 |
| ARS | Zubimendi | £75,000 | Capology estimate |
| BOU | Adli | £60,000 | Capology estimate |
| FUL | Kevin | £50,000 | Spotrac Fulham payroll |
| BOU | Rodríguez | £45,000 | Salarysport estimate, 2026 |
| AVL | Abraham | £140,000 | Capology estimate, 2026/27 |

Removed straight away after the rebuild: Chelsea's Sánchez (loaned to Como) and Hull's Drameh (joined Genoa), both flagged by `build.py` as having left the league.

## Still missing (148 players with league minutes)

Searched at least once with no reliable figure, or not yet searched (fringe players 45 onwards). Ordered by league minutes.

BOU Hill (1170), BOU Silva (1170), BRE Ajer (1170), NEW Horníček (1170), NFO Sels (1170), BOU Truffert (1163), LIV Jacquet (1132), TOT Van Hecke (1080), BRE Lewis-Potter (1014), BRE Kayode (1011), MCI Ndiaye (980), NFO Schlager (974), COV Rudoni (972), AVL N.Jackson (949), LEE Elvedi (938), HUL Belloumi (933), ARS Konsa (911), NFO Delap (910), NFO Muñoz (897), MUN Tielemans (873), LIV Araujo (847), NEW L.Miley (843), CRY Yeremy (830), IPS Emersonn (811), IPS Ouattara (810), FUL Bobb (805), CHE Martinez (794), BRE M.Sangaré (775), NEW Dedić (765), BHA Andrés (720), BRE Anthony (717), BRE O.Dango (681), CHE Henderson (659), COV Yirenkyi (647), CHE Lacroix (634), ARS Tzolis (601), BRE Van den Berg (588), NEW N.Gonzalez (582), COV Mfuni (577), NEW Osula (572), LIV Munoz (566), BHA Costinha (532), CRY McNeil (515), CRY Benitez (450), MCI Bouaddi (440), EVE Johnson (436), NFO Diomande (433), LEE Wilson (391), NEW Steur (372), HUL Gourna-Douath (369), AVL Wan-Bissaka (363), COV Cherif (361), MUN Andrey Santos (345), NEW Fernandez-Pardo (318), COV Gboho (315), FUL Sessegnon (306), BRE Schuster (298), AVL Harwood-Bellis (292), BHA Struijk (290), CHE Penders (285), AVL Goretzka (268), BRE Collins (241), LEE Rodon (218), AVL Mbaye (201), CHE Emegha (201), BRE Wilson (199), CRY Tomiyasu (189), BOU Kroupi.Jr (188), LEE Bard (161), CRY Ahanor (160), AVL Ruggeri (158), FUL Larsson (155), COV Hamer (152), LIV Koumas (148), CRY Guessand (146), SUN Fofana (145), BOU Brooks (125), CHE Barco (124), IPS Akpom (124), SUN Methalie (108), HUL Morita (106), MCI Lewis (101), BOU Gannon-Doak (97), BHA Svoboda (95), TOT Williams-Barnett (91), AVL M.Bizot (90), CHE Sánchez (90), CRY Osorio (90), FUL J.Cuenca (90), TOT Moore (89), SUN Tutierov (83), NFO Netz (76), TOT Tosin (75), NFO Dominguez (74), CRY Chadi Riad (72), CRY Chilwell (69), MUN Lacey (66), HUL Drameh (65), BHA Hadjam (57), BHA Minteh (54), FUL Cairney (54), BHA Osman (53), AVL Madjo (52), HUL Millar (50), HUL Vaz (50), IPS Matusiwa (48), CRY Hughes (44), IPS McAteer (42), MCI Allan (41), CRY Gozo (36), AVL Garnacho (34), NEW Bamba (34), BOU Diakité (33), MCI McAidoo (32), BOU Jebbison (31), EVE Beto (31), HUL Hjertø-Dahl (30), ARS Dowman (29), HUL McNair (26), SUN Jocelin.T (25), BHA David (23), EVE Alcaraz (23), TOT Davies (22), ARS Arrizabalaga (20), FUL Ángel (19), IPS Walle Egeli (19), NEW Woltemade (19), BOU Sanchez (18), HUL Mouzakitis (18), BOU Tóth.A (17), BRE Carvalho (17), AVL Bogarde (16), BHA Yohanna (12), BHA Azeez (11), LEE Bahoya (11), BHA O'Riley (10), EVE Nørgaard (10), SUN J.Angulo (9), BOU Soler (6), HUL Ansah (6), CHE Nicoll-Jazuli (3), COV Kesler-Hayden (3), BRE Henry (2), COV Latibeaudiere (1), LEE Gruev (1), MCI Vitor Reis (1), MCI Braithwaite (1), SUN Mundle (1)
