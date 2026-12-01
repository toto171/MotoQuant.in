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

## Batch 2: Kawasaki and Yamaha (42 bikes)

50 figures researched and checked: 48 confirmed as cited, one mismatch and
one not found.

- **Kawasaki (21 applied):** 24 of 24 confirmed. Most figures come from
  Kawasaki's own US, Latin America, UK and Europe spec sheets, which give
  curb weight with all fluids and a full tank. The ZRX1200R keeps its 223 kg
  dry figure, now cited ("Dry weight: 492 lbs."), because that is what
  Kawasaki published for it. The Ninja ZX-25R and Ninja RR Mono 250
  (Indonesia) are held: their pages give a weight with no kerb or dry label.
- **Yamaha (21 applied):** 24 of 25 confirmed. Held for a better source:
  MT-125 (the checker found 138 kg only for MY2020, with 142 kg for every
  year after, so the band's figure is unclear); FZ-S FI V3 (its page gives
  134 kg in the table and 135 kg in its FAQ); Y15ZR and Exciter 150 (the
  same 115 kg is labelled dry by the Malaysian press and kerb by
  zigwheels.vn); Y15ZR V2 (not found).
- Where a band spans a model update the figure is for the start of the band
  and the inline note gives the later figure (Tracer 7: 196 kg, 203 kg from
  2025; YZF-R125: 142 kg, 144 kg in 2024). Several Indian, Vietnamese and
  Australian pages print only the current model's figure; the note says so.

Two other sourced corrections ride along:

- **ZRX1200R gearing:** the placeholder category cassette is replaced with
  Kawasaki's published ratios (2.733 / 1.947 / 1.478 / 1.192 / 1.035,
  primary 1.637, 17/42 final drive) from the manufacturer specifications
  reprinted in Total Motorcycle's 2004 spec handbook. The entry had carried
  a six-ratio placeholder on a five-speed gearbox; the intake reviewer's
  gear-count flag on it clears.
- **Ninja H2R power:** 310 hp was the PS figure. Kawasaki UK quotes
  228.0 kW (310 PS), which is 305.8 hp.

| Bike | Stored dry (kg) | Sim kerb before (kg) | Published kerb (kg) | Sim mass change (kg) | Source |
|---|---|---|---|---|---|
| Kawasaki Ninja ZX-6R (2019-2024) | 193 | 206.7 | 193 | -13.7 | maker, kawasaki.com |
| Kawasaki Ninja ZX-10R (2021-2024) | 201 | 218.0 | 207 | -11.0 | maker, hawaii.kawasaki.com |
| Kawasaki Ninja H2 (2015-2023) | 215 | 232.0 | 238 | +6.0 | press, asset.moto.it |
| Kawasaki Ninja H2R (2015-2026) | 216 | 233.0 | 216 | -17.0 | maker, kawasaki.co.uk |
| Kawasaki Z1000 (2014-2021) | 207 | 224.4 | 221 | -3.4 | press, totalmotorcycle.com |
| Kawasaki Ninja ZX-4RR (2023-2026) | 189 | 200.6 | 188 | -12.6 | maker, kawasaki.com |
| Kawasaki Z H2 (2020-2025) | 240 | 257.0 | 239 | -18.0 | maker, kawasaki.com |
| Kawasaki Z800 (2013-2016) | 231 | 246.3 | 229 | -17.3 | press, totalmotorcycle.com |
| Kawasaki Versys 1000 (2019-2024) | 255 | 272.4 | 253 | -19.4 | press, bennetts.co.uk |
| Kawasaki W800 (2019-2026) | 221 | 236.0 | 225 | -11.0 | maker, hawaii.kawasaki.com |
| Kawasaki Z H2 SE (2024-2025) | 239 | 256.0 | 241 | -15.0 | maker, kawasaki.com |
| Kawasaki Ninja H2 SX SE+ (2024-2026) | 248 | 265.0 | 268 | +3.0 | maker, kawasaki.com |
| Kawasaki Eliminator 450 (2024-2026) | 167 | 179.1 | 176 | -3.1 | maker, kawasaki.com |
| Kawasaki Z900RS (2018-2026) | 203 | 219.5 | 215 | -4.5 | maker, kawasaki.com |
| Kawasaki Ninja 500 (2024-2026) | 160 | 172.1 | 170.1 | -2.0 | maker, kawasaki.com |
| Kawasaki KLX 230 (2020-2026) | 134 | 144.1 | 133 | -11.1 | press, totalmotorcycle.com |
| Kawasaki Ninja ZX-4R (2024-2026) | 191 | 202.6 | 188 | -14.6 | maker, hawaii.kawasaki-la.com |
| Kawasaki Ninja 1000SX (2020-2026) | 221 | 238.4 | 233.1 | -5.3 | maker, kawasaki.com |
| Kawasaki Versys 1000 SE (2022-2024) | 260 | 277.4 | 257 | -20.4 | press, 1000ps.com |
| Kawasaki KLX300 (2021-2026) | 131 | 141.6 | 137 | -4.6 | maker, hawaii.kawasaki.com |
| Kawasaki Ninja H2 SX (2018-2023) | 238 | 255.0 | 256 | +1.0 | press, motorcycle.com |
| Yamaha FZ-X (2021-2024) | 142 | 151.3 | 139 | -12.3 | press, autocarindia.com |
| Yamaha VMAX 1700 (2009-2020) | 310 | 332.0 | 309.8 | -22.2 | press, motorcycle.com |
| Yamaha YZF-R15 V2 (2011-2017) | 136 | 145.3 | 136 | -9.3 | press, bikewale.com |
| Yamaha YZF-R15 V3 (2018-2021) | 139 | 148.4 | 139 | -9.4 | maker, yamaha-motor-india.com |
| Yamaha Super Tenere XT1200Z (2014-2021) | 261 | 279.8 | 261 | -18.8 | press, 1000ps.com |
| Yamaha Exciter 155 VVA (Vietnam) (2021-2026) | 118 | 127.4 | 121 | -6.4 | press, zigwheels.vn |
| Yamaha Aerox 155 (SE Asia) (2020-2026) | 122 | 131.4 | 122 | -9.4 | press, gridoto.com |
| Yamaha YZF-R25 (Indonesia) (2014-2018) | 155.4 | 165.6 | 166 | +0.4 | press, oto.detik.com |
| Yamaha FZS 25 (2023-2024) | 155 | 165.2 | 154 | -11.2 | press, bikedekho.com |
| Yamaha SR400 (2014-2020) | 178 | 189.6 | 174 | -15.6 | press, bikesales.com.au |
| Yamaha YZF-R15M (2021-2024) | 134 | 143.4 | 141 | -2.4 | press, autocarindia.com |
| Yamaha Tracer 9 GT (2021-2026) | 206 | 222.0 | 220 | -2.0 | maker, yamahamotorsports.com |
| Yamaha YZF-R125 (2019-2024) | 133 | 142.1 | 142 | -0.1 | press, 1000ps.com |
| Yamaha MT-25 (2014-2026) | 155 | 165.2 | 165 | -0.2 | press, oto.detik.com |
| Yamaha XSR125 (2021-2026) | 131 | 140.1 | 140 | -0.1 | press, 1000ps.com |
| Yamaha XSR900 GP (2024-2026) | 200 | 216.0 | 200 | -16.0 | maker, yamaha-motor.com.au |
| Yamaha Tracer 7 (2020-2026) | 196 | 210.2 | 196 | -14.2 | press, 1000ps.com |
| Yamaha XSR155 (2019-2026) | 127 | 136.4 | 134 | -2.4 | press, oto.detik.com |
| Yamaha MT-15 V1 (2019-2020) | 134 | 143.4 | 138 | -5.4 | maker, yamaha-motor-india.com |
| Yamaha MT-09 Y-AMT (2024-2026) | 201 | 217.0 | 196 | -21.0 | maker, yamaha-motor.com.au |
| Yamaha Tenere 700 World Raid (2022-2026) | 220 | 234.2 | 220 | -14.2 | press, 1000ps.com |

Accuracy over the same 263 matched runs: weighted ET error 0.2411 → 0.2411 s,
bias −0.041 → −0.046 s. Classes that moved: 600–1000 sport 0.1435 → 0.1448,
sport twins 0.1903 → 0.1882, adventure 0.5079 → 0.5171, singles 300–500
0.5838 → 0.5820, entry 150–200 0.6646 → 0.6518, cruiser 1300+
0.1735 → 0.1902, touring 0.1169 → 0.1227, small-cc I4 0.2700 → 0.2563,
big-bore road 0.2537 → 0.2550. Most bikes get lighter in the sim (the old
"dry" figure plus the importer's fluids sat above the published kerb
weight), so the model runs slightly quicker on average. The cruiser 1300+
dip is the VMAX 1700, 22 kg lighter at Yamaha's 683 lb wet figure. Recorded
as accepted dips under the owner's retune-after-real-data decision.

## Batch 3: Suzuki, Triumph, BMW and others (33 bikes)

38 figures checked by the independent reader: 37 confirmed, one unreachable
(the BMW HP4 Race press release now redirects to the newsroom home page, so
it is held).

- **Suzuki (12), BMW (3), Moto Guzzi (1), Harley-Davidson (1):** published
  kerb or running-order weights. The R 1250 GS, R nineT and V85 TT carried the
  kerb figure in both fields, so the sim added fluids on top of it; the dry
  copy is removed. The K1600 GT keeps BMW's 343 kg kerb weight; the 290 kg
  dry figure beside it is not supported by any page read and is removed. The
  V-Rod Muscle takes Harley-Davidson's 305 kg running-order weight.
- **Triumph (9 kerb):** Triumph's own US, UK and India pages, or its spec
  tables reprinted by Total Motorcycle.
- **Triumph (7 dry):** the reviewer assumed Triumph publishes only kerb
  weights from 2016. It does not: the 2016 T120 and Thruxton 1200 R, 2017
  T100, 2019 Street Twin and Speed Twin, 2020 Tiger 900 Rally and the
  Rocket 3 R (still in 2024) are published with a dry weight. These keep a
  dry figure for the start of their band, now cited, with the source's own
  "Dry Weight" label in `raw_data`, which the reviewer accepts from a
  primary source. Three stored figures were wrong: Tiger 900 Rally 228 kg
  (the MY24 Rally Pro wet weight) is now 196 kg, Speed Twin 1200 216 kg (the
  2021 wet weight) is now 196 kg, and T100 203 kg (no published figure) is
  now 213 kg.
- Held: HP4 Race (unreachable), Intruder 250 (not found; see below).

| Bike | Stored (kg) | Sim kerb before (kg) | Published (kg) | Sim mass change (kg) | Source |
|---|---|---|---|---|---|
| Harley-Davidson V-Rod Muscle (2009-2017) | 292 dry | 311.2 | 305.3 kerb | -5.9 | press, totalmotorcycle.com |
| Suzuki GSX-8S (2023-2026) | 202 dry | 217.0 | 202 kerb | -15.0 | maker, suzukicycles.com |
| BMW R 1250 GS (2019-2025) | 249 dry / 249 wet | 268.3 | 249 kerb | -19.3 | press, 1000ps.com |
| Suzuki Gixxer SF 250 (2019-2025) | 161 dry | 171.2 | 161 kerb | -10.2 | press, s3.ap-south-1.amazonaws.com |
| Suzuki Gixxer 250 (2019-2025) | 156 dry | 166.2 | 156 kerb | -10.2 | press, s3.ap-south-1.amazonaws.com |
| BMW R nineT (2014-2023) | 222 dry / 222 wet | 240.5 | 222 kerb | -18.5 | press, 1000ps.com |
| Moto Guzzi V85 TT (2019-2026) | 229 dry / 229 wet | 244.7 | 229 kerb | -15.7 | press, 1000ps.com |
| Suzuki GSX-S1000GX (2024-2026) | 218 dry | 235.0 | 232 kerb | -3.0 | maker, globalsuzuki.com |
| Suzuki GSX-8R (2024-2026) | 190 dry | 205.0 | 205 kerb | +0.0 | maker, suzukicycles.com |
| Suzuki Gixxer 155 (2014-2024) | 130 dry | 139.4 | 135 kerb | -4.4 | press, bikedekho.com |
| Suzuki Gixxer SF 150 (2019-2026) | 139 dry | 148.4 | 146 kerb | -2.4 | press, autocarindia.com |
| Suzuki GSX-S750 (2015-2021) | 193 dry | 207.7 | 213.2 kerb | +5.5 | press, totalmotorcycle.com |
| Suzuki GSX-S125 (2017-2026) | 134 dry | 143.1 | 133 kerb | -10.1 | press, 1000ps.com |
| BMW K1600 GT (2022-2026) | 290 dry / 343 wet | 312.0 | 343 kerb | +31.0 | press, 1000ps.com |
| Suzuki GSX-R125 (2017-2026) | 134 dry | 143.1 | 134 kerb | -9.1 | press, 1000ps.com |
| Suzuki GSX-S1000GT (2022-2026) | 211 dry | 228.0 | 226 kerb | -2.0 | press, 1000ps.com |
| Suzuki V-Strom SX 250 (2022-2026) | 155 dry | 165.2 | 167 kerb | +1.8 | press, s3.ap-south-1.amazonaws.com |
| Triumph Speed 400 (2023-2024) | 188 dry | 199.6 | 170 kerb | -29.6 | maker, triumphmotorcycles.co.uk |
| Triumph Trident 660 (2021-2026) | 189 dry | 202.9 | 189 kerb | -13.9 | maker, triumphmotorcycles.com |
| Triumph Tiger 1200 GT Pro (2022-2026) | 245 dry | 263.4 | 245 kerb | -18.4 | press, totalmotorcycle.com |
| Triumph Daytona 660 (2024-2025) | 189 dry | 202.9 | 200.9 kerb | -2.0 | maker, triumphmotorcycles.com |
| Triumph Speed T4 (2024-2026) | 179 dry | 190.1 | 180 kerb | -10.1 | maker, triumphmotorcycles.in |
| Triumph Tiger Sport 660 (2022-2026) | 191 dry | 204.9 | 206.4 kerb | +1.5 | maker, triumphmotorcycles.com |
| Triumph Speed Triple 1200 RR (2022-2026) | 199 dry | 217.4 | 199 kerb | -18.4 | press, totalmotorcycle.com |
| Triumph Speed Twin 1200 RS (2024-2026) | 210 dry | 228.8 | 215.9 kerb | -12.9 | maker, triumphmotorcycles.com |
| Triumph Rocket 3 Storm R (2024-2026) | 291 dry | 313.0 | 317 kerb | +4.0 | maker, triumphmotorcycles.co.uk |
| Triumph Speed Twin 900 (2019-2024) | 198 dry | 214.1 | 198 dry | +0.0 | press, motorcycle.com |
| Triumph Rocket 3 R (2020-2026) | 291 dry | 313.0 | 291 dry | +0.0 | maker, triumphmotorcycles.com |
| Triumph Tiger 900 Rally (2020-2026) | 228 dry | 244.0 | 196 dry | -32.0 | press, totalmotorcycle.com |
| Triumph Bonneville T120 (2016-2026) | 224 dry | 242.8 | 224 dry | +0.0 | press, totalmotorcycle.com |
| Triumph Thruxton 1200 R (2016-2022) | 203 dry | 221.8 | 203 dry | +0.0 | press, totalmotorcycle.com |
| Triumph Speed Twin 1200 (2019-2026) | 216 dry | 234.8 | 196 dry | -20.0 | press, totalmotorcycle.com |
| Triumph Bonneville T100 (2017-2026) | 203 dry | 219.1 | 213 dry | +10.0 | press, totalmotorcycle.com |

Accuracy over the same 263 matched runs: weighted ET error 0.2424 → 0.2422 s,
bias −0.046 → −0.047 s. Classes that moved: 600–1000 sport 0.1490 → 0.1478,
sport twins 0.1869 → 0.1830, singles 300–500 0.5820 → 0.5868, adventure
0.4942 → 0.4936, entry 200–300 0.5138 → 0.5189, cruiser 700–1300
0.3009 → 0.3043, cruiser 1300+ 0.1902 → 0.2212. The cruiser 1300+ dip is the
K1600 GT, now 31 kg heavier at BMW's published kerb weight; it was already
simulated slow. Recorded as accepted dips under the owner's
retune-after-real-data decision.

The intake reviewer now also flags the 2021 and 25th Anniversary Hayabusa as
off-peers: Suzuki's 264 kg curb weight is genuine, and its sport peers got
lighter as their kerb figures were corrected. Both are baselined, like
VFR800F.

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
- **Suzuki Intruder 250 (2018–2022):** no evidence this model exists; Suzuki
  India sold the Intruder 150 in those years, and the one page found is an
  empty placeholder. It needs a decision on whether the entry should exist.
- **Triumph Speed T4:** the catalog has 28.6 hp; Triumph India quotes 31 PS.
- **Triumph Speed Twin 1200 RS:** the catalog band starts in 2024, but the
  RS arrived with the 2025 update.
- **BMW HP4 Race:** the stored 146 kg dry figure is unverified (the press
  release that gives 171 kg fully fuelled could not be re-read).
