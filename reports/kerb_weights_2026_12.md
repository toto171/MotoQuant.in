# Published kerb weights for flagged bikes (December 2026)

The automated intake reviewer (PR #175) flagged 196 catalog bikes, 187 of
them for a "dry" mass from a manufacturer that publishes only kerb weights
(Honda, Yamaha, Kawasaki and Suzuki since about 2009, Triumph since 2016,
and every Indian maker). This write-up records how each figure is replaced
with the manufacturer's published kerb weight, batch by batch.

## Method

- **What is stored.** The published kerb weight (kerb, curb, wet, ready to
  ride, Japanese "vehicle weight", Indonesian "berat kosong") goes in
  `wet_mass_kg`; `dry_mass_kg` is removed. The importer then derives dry =
  kerb − its own fluid payload, so the sim carries exactly the published
  kerb mass plus the rider. Each entry quotes the figure and its source
  inline.
- **Which figure.** The catalog's variant and market (Indian market for
  Indian models, the market named in the model name for Asian models), and
  the model year at the start of the catalog's year band. Where only a later
  model year's figure is published, the comment says so.
- **Source order.** Manufacturer pages, press kits, brochures and spec
  sheets first; then press that reprints the maker's spec table; aggregators
  only when nothing else exists.
- **Two reads.** One agent finds and quotes the figure from a page it
  fetched; an independent agent re-reads the cited page and confirms or
  rejects it. Only confirmed figures land. A figure the page does not label
  (kerb or dry) is held back.
- **Worklist.** The 196 bikes flagged when the work started, plus 10 bikes
  the tightened reviewer flags (below). Fixing one bike moves its peers'
  median, so a bike can drop off the reviewer's list without its own figure
  changing; every bike on the original list is researched regardless.

## Reviewer change (batch 1)

`_check_kerb_only_oem` decides whether a kerb-only maker's "dry" figure
reads as dry or as kerb against same-class peers. The line sat at the
midpoint (half the fluid payload below the peers' median kerb mass). These
makers publish no dry figure, so the kerb reading is the likelier one; the
line now sits at three quarters of the fluid payload (`KERB_PRIOR_SHARE`).
At the midpoint the audit's YZF-R7 (188 kg kerb) slipped through once its
mid-size peers' kerb figures were corrected upwards. A figure whose source
label already says wet or without fuel is now left to the label check.
Ten more bikes are flagged: CB1000R, CB1000 Hornet, CB750 Hornet, ZX-10R
(2011), GSX-S1000, GSX-S950, V-Strom 800DE, YZF-R1M, Street Triple 765 R and
Scrambler 400X.

## Batch 1: Honda and Bajaj (54 bikes)

56 figures researched and checked: 55 confirmed as cited, one mismatch
(Pulsar N125: the page gives 125 kg for the base LED Disc BT, not 127.5 kg),
which uses the checker's reading. Held back: RS150R and Winner X (figures
not labelled kerb or dry on the page), and six Bajaj bikes not yet found
(Pulsar 200, 150, 125 Neon, P125, Avenger Street 220, NS250).

The Blackbird (1997) keeps Honda's published 223 kg dry figure; the 246 kg
wet figure beside it was an estimate and is removed. VFR800F's genuine
242 kg kerb weight is baselined as off-peers: it is a sport-tourer compared
with sport bikes.

"Sim kerb before" is what the sim carried: stored dry + the importer's fluid
payload.

| Bike | Stored dry (kg) | Sim kerb before (kg) | Published kerb (kg) | Sim mass change (kg) | Source |
|---|---|---|---|---|---|
| Honda CBR 1000RR Fireblade SP (2017-2019) | 195 | 212.0 | 195 | -17.0 | maker, honda.hu |
| Honda CBR650R (2019-2024) | 191 | 204.8 | 207 | +2.2 | maker, hondanews.eu |
| Honda CB 300R (2019-2024) | 168 | 178.6 | 143.8 | -34.8 | maker, hondanews.com |
| Honda CB650R (2021-2025) | 202 | 215.8 | 202.5 | -13.3 | press, padgettsmotorcycles.com |
| Honda CBR500R (2022-2026) | 192 | 204.2 | 192 | -12.2 | press, padgettsmotorcycles.com |
| Honda VFR800F Interceptor (2014-2021) | 219 | 234.0 | 242 | +8.0 | maker, hondanews.eu |
| Honda CB500F (2019-2026) | 176.3 | 188.5 | 189 | +0.5 | maker, hondanews.eu |
| Honda CRF1100L Africa Twin (2020-2026) | 226 | 226.0 | 226 | +0.0 | maker, hondanews.ca |
| Honda CB125R (2018-2026) | 122 | 131.1 | 126 | -5.1 | maker, hondanews.eu |
| Honda CRF300L Rally (2021-2026) | 140 | 150.6 | 153 | +2.4 | maker, hondanews.eu |
| Honda CB500X (2019-2024) | 197 | 209.2 | 197 | -12.2 | maker, hondanews.eu |
| Honda CMX500 Rebel (2017-2026) | 175 | 187.2 | 190 | +2.8 | press, mcnews.com.au |
| Honda Grom MSX125 (2022-2026) | 104 | 113.1 | 103 | -10.1 | press, padgettsmotorcycles.com |
| Honda CB650F (2014-2018) | 187 | 200.8 | 208 | +7.2 | maker, hondanews.eu |
| Honda Monkey 125 (2022-2026) | 104 | 113.1 | 104.8 | -8.3 | maker, hondanews.com |
| Honda NT1100 (2022-2026) | 218 | 235.8 | 238 | +2.2 | maker, hondanews.eu |
| Honda CL500 (2023-2026) | 177 | 189.2 | 192 | +2.8 | maker, hondanews.eu |
| Honda X-ADV 750 (2021-2026) | 220 | 234.7 | 236 | +1.3 | maker, hondanews.eu |
| Honda CBR650R E-Clutch (2024-2026) | 191 | 204.8 | 211 | +6.2 | maker, hondanews.eu |
| Honda CL250 (2023-2026) | 158 | 168.2 | 172 | +3.8 | maker, global.honda |
| Honda CRF250L (2021-2024) (2021-2024) | 132 | 142.2 | 140 | -2.2 | maker, global.honda |
| Honda H'ness CB350 (2020-2025) | 181 | 192.1 | 181 | -11.1 | maker, edge.sitecorecloud.io |
| Honda CB350RS (2021-2025) | 179 | 190.1 | 179 | -11.1 | maker, cdn.bikedekho.com |
| Honda Supra GTR 150 (Indonesia) (2018-2024) | 122 | 131.3 | 119 | -12.3 | press, wahanahonda.com |
| Honda Sonic 150R (Indonesia) (2015-2022) | 114 | 123.3 | 114 | -9.3 | press, wahanahonda.com |
| Honda CB150R StreetFire (Indonesia) (2017-2024) | 133 | 142.3 | 136 | -6.3 | press, oto.com |
| Honda CBR150R (Indonesia) (2021-2026) | 136 | 145.3 | 137 | -8.3 | press, wahanahonda.com |
| Honda CBR250RR (Indonesia) (2017-2026) | 154.3 | 164.5 | 165 | +0.5 | press, oto.detik.com |
| Honda SP 160 (2024-2025) | 130 | 139.4 | 138 | -1.4 | press, bikewale.com |
| Honda CB Hornet 160R (2016-2022) | 127 | 136.5 | 138 | +1.5 | press, indianautosblog.com |
| Honda CB200X (2022-2026) | 138 | 147.7 | 147 | -0.7 | maker, honda2wheelersindia.com |
| Honda Shine 125 (2019-2024) | 104 | 113.1 | 113 | -0.1 | maker, edge.sitecorecloud.io |
| Honda SP 125 (2019-2026) | 108 | 117.1 | 116 | -1.1 | maker, honda2wheelersindia.com |
| Honda Unicorn (2020-2026) | 130 | 139.5 | 140 | +0.5 | press, zigwheels.com |
| Honda X-Blade 160 (2018-2024) | 133 | 142.5 | 140 | -2.5 | press, indianautosblog.com |
| Honda SP160 (2023-2026) | 137 | 146.5 | 138 | -8.5 | press, bikewale.com |
| Bajaj Pulsar NS 200 (2017-2024) | 160 | 169.8 | 158 | -11.8 | maker, bajajauto.com |
| Bajaj Pulsar RS 200 (2015-2024) | 165 | 174.8 | 165 | -9.8 | press, bikedekho.com |
| Bajaj Pulsar 220F (2007-2024) | 155 | 165.0 | 160 | -5.0 | maker, bajajauto.com |
| Bajaj Pulsar NS200 (2012-2016) | 145 | 154.8 | 145 | -9.8 | press, motorcycle.com |
| Bajaj Avenger Cruise 220 (2015-2024) | 160 | 170.0 | 163 | -7.0 | maker, bajajauto.com |
| Bajaj Pulsar N250 (2021-2024) | 162 | 172.2 | 162 | -10.2 | maker, bajajauto.com |
| Bajaj Pulsar F250 (2021-2024) | 164 | 174.2 | 164 | -10.2 | maker, bajajauto.com |
| Bajaj Pulsar NS400Z (2024-2026) | 172 | 183.4 | 174 | -9.4 | maker, bajajauto.com |
| Bajaj Pulsar N160 (2023-2024) | 145 | 154.5 | 151 | -3.5 | press, bikedekho.com |
| Bajaj Pulsar P150 (2023-2024) | 139 | 148.3 | 140 | -8.3 | maker, bajajauto.com |
| Bajaj Pulsar NS160 (2017-2024) | 138 | 147.4 | 152 | +4.6 | maker, bajajauto.com |
| Bajaj Pulsar NS125 (2021-2026) | 134 | 143.1 | 144 | +0.9 | press, bikedekho.com |
| Bajaj Pulsar N150 (2022-2026) | 144 | 153.3 | 145 | -8.3 | maker, bajajauto.com |
| Bajaj Avenger Street 160 (2016-2020) | 139 | 148.4 | 156 | +7.6 | maker, bajajauto.com |
| Bajaj Pulsar N125 (2024-2026) | 118 | 127.1 | 125 | -2.1 | press, zigwheels.com |
| Bajaj Freedom 125 (2024-2026) | 138 | 147.1 | 147.8 | +0.7 | press, bikedekho.com |
| Bajaj Pulsar NS200 BS6 (2020-2026) | 148 | 157.8 | 158 | +0.2 | maker, bajajauto.com |
Accuracy over the same 263 matched runs: weighted ET error 0.2409 → 0.2411 s,
bias −0.038 → −0.041 s. Classes that moved: 600–1000 sport 0.1428 → 0.1435,
singles 300–500 0.5896 → 0.5838, adventure 0.5036 → 0.5079, entry 200–300
0.5227 → 0.5141, entry 150–200 0.6704 → 0.6646, mid twins 300–500
0.2037 → 0.2085, commuter (one run, the Grom) 0.8811 → 1.1789 s. The Grom
was already simulated 0.88 s quick; Honda's 103 kg kerb is about 10 kg
lighter than the old dry + fluids, which widens that physics gap. Recorded
as an accepted dip under the owner's retune-after-real-data decision.

## Other catalog issues found along the way (not changed here)

- **Bajaj Pulsar NS250 (2024–2026):** no such production model was found;
  the entry's cited sources (a "service manual excerpt", a parts catalog
  number) could not be traced. It needs a decision on whether the entry
  should exist.
- **Power figures that belong to another year or market:** CB125R (14.7 hp
  is the 2021+ 11 kW engine; 126 kg is the 2018 model), CL250 (26.5 hp vs
  Honda Japan's 24 PS), CBR250RR Indonesia (42 hp is the later SP), Unicorn
  (13.27 hp is the later engine).
- **Likely duplicate entries:** Honda "SP 160" (2024–2025) and "SP160"
  (2023–2026); Bajaj "Pulsar NS 200" (2017–2024) and "Pulsar NS200 BS6"
  (2020–2026) overlap.
