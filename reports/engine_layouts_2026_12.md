# Engine layouts: catalog `cylinder_config` against maker documents (Dec 2026)

Lane "Fix top-end error on big bikes", 16 Dec 2026. A coordinator lead from the
mod-audit lane: the Norton V4SV and the Yamaha VMAX 1200 are V4s stored as
inline fours. This note corrects them and the other rows that carry a wrong
layout, records what moves, and adds a gate so that the next wrong layout
surfaces in CI.

## 1. What reads the layout

The importer infers `cylinder_config` from the cylinder count and tokens in the
model name (`importer._infer_cylinder_config`). A four is `V4` only if its name
holds a known token (Panigale V4, RSV4, VFR800 ...), a twin is `V2` only for a
V-twin maker (Ducati, Harley-Davidson ...) or a known token (SV650, 1290 ...),
and everything else is inline.

| Reader | Uses the layout for | Moves the sim? |
|---|---|---|
| `parts/compatibility.py` (`engine_configs` in a part's fit rule) | which parts fit a bike | no |
| `seed_catalogs/full_systems.py` (`is_litre_superbike`) | the litre-superbike full-system class (sport, 990-1,110 cc) | no; neither bike is in the window |
| `seed_catalogs/drag_tires_cruiser.py` | big sport I4s of 1,280 cc and up | no; both bikes are under 1,280 cc |
| API, MCP server, chat agent | display | no |

The physics, the torque-curve shape (`defaults.py`) and the class
(`category_profiles.derive_category_tag`, which reads the cylinder count) do not
read the layout. The pinned reference times are bit-identical after the change
and `make accuracy` matches the committed baseline.

One gap: the reseed rewrote the layout in each bike's config blob but never in
`bike_models.cylinder_config`, which is the column fitment reads. A layout
corrected in the importer would have reached the sim's config and not the
parts. `reseed_configs_from_specs.py` now syncs it with the other headline
columns.

## 2. Survey

Every twin, triple and four in the catalog was checked against its inferred
layout. Thirty rows carry the wrong one. Each layout below was read in two
documents (`scripts/engine_layouts.json`: source, URL and quote for each read).

## 3. Corrected (14 rows)

| Row | Was | Now | Reads |
|---|---|---|---|
| Norton V4SV 2022 | I4 | V4 (72°) | Bennetts review; moto-data |
| Yamaha VMAX 1200 1985-2007 | I4 | V4 (70°) | Rider retrospective; Motorrad & Reisen |
| Yamaha VMAX 1700 2009 | I4 | V4 (65°) | Yamaha release 5 Jun 2008; Bennetts |
| Suzuki TL1000R 1998 | I2 | V2 (90°) | Suzuki archive; Wikipedia |
| Suzuki V-Strom 650 2012 | I2 | V2 (90°) | Suzuki leaflet; Wikipedia |
| Suzuki V-Strom 1050 2020 and 2023 | I2 | V2 (90°) | Suzuki global, Bennetts; MCNews, Suzuki 2025 brochure |
| Aprilia RSV Mille 2001 | I2 | V2 (60°) | moto-data; Wikipedia |
| Aprilia Tuono 1000 R 2006 | I2 | V2 (60°) | moto-data; Motorcycle.com |
| Yamaha MT-01 2005 | I2 | V2 (48°) | Yamaha release 15 Sep 2004; Wikipedia |
| Bimota Tesi 1D 1991 | I2 | V2 (Ducati 851, 90°) | Wikipedia; Total Motorcycle |
| CFMoto 1250TR-G 2021 | I2 | V2 (75°) | moto-data; CFMoto Australia |
| Benda Chinchilla 500 2024 | I2 | V2 | Benda; 1000PS |
| Honda NS400R 1985 | I3 | V3 (90°, new value) | Honda release 1985; Wikipedia |

The importer gets the tokens `V4SV`, `VMAX`, `TL1000`, `V-Strom 650`,
`V-Strom 1050`, `RSV Mille`, `Tuono 1000`, `MT-01`, `Tesi 1D`, `1250TR-G`,
`Chinchilla` and a V3 token `NS400R`. No other row's layout changes.

## 4. Held (16 findings), then applied after mod audit section 47

A correction is applied here only when every part that stops fitting is an
engine part whose rule names the old layout (an "I4 litre" quickshifter, a
parallel-twin Power Commander). Some parts rules use the layout as a stand-in
for a kind of bike instead, and correcting these rows would drop chassis parts
whose fit has nothing to do with the engine. These are held in
`tests/data/engine_layouts_baseline.json`, each with its reason:

- **Honda RC30 (VFR750R) 1988**, a 90° V4: 14 parts would drop, eight of them
  suspension, brake and battery rows (K-Tech, Bitubo, Andreani, YSS, HyperPro,
  Vesrah, Antigravity) whose rules say I4.
- **Suzuki RGV250, Honda NSR250R SP, Aprilia RS250**, 90° V-twin two-strokes:
  the small-bike brake-line, cartridge-kit and battery rows (HEL, Race Tech,
  Shorai, Antigravity) say I1/I2. The RS250 would also gain Zeeltronic's RS 125
  ignition controller, whose rule names V2.
- **Suzuki RG500 Gamma 1985**, a square four: no `square_4` value yet, and its
  own Jollymoto chambers, a ZEX nitrous kit and 10 chassis rows match it
  through I4.
- **Eight BMW boxers** (R1200GS 2013, R nineT, R 1250 GS, R 1250 RT, R 1300 GS,
  R 1300 R, R 18, R 12 nineT): no `flat_2` value yet. The GS and RT rows would
  lose their own Akrapovic and Remus slip-ons (rules say I2) and the
  Moto-Master rotor and Wilbers shock (twin layouts as a stand-in for
  adventure bikes). The others move nothing but change with the rest so one
  engine never carries two layouts.

**Applied (second PR, 16 Dec 2026).** Mod audit section 47 (PR 317,
`seed_catalogs/layout_proxies.py`) read every fit the correction would drop
against the maker's or a dealer's listing, twice. Where the maker lists the
part for the bike, the rule now names the bike (`also_models`), so the fit no
longer depends on the layout. The bike-named rows (BMW's Akrapovic and Remus
slip-ons, the RG500's Jollymoto chambers) no longer name a layout. Zeeltronic's
RS 125 controller is narrowed to the RS125. With that in, the importer stores
the 13 rows as documented: `VFR750`/`RC30` join the V4 tokens, `RGV250`,
`NSR250` and `RS250` the V-twin tokens, a new `square_4` token set holds
`RG500`, and a BMW twin whose name starts with R (BMW's boxer designation; its
F twins are parallel) is `flat_2`. The 13 baseline entries are gone; the gate
now holds 3 findings.

The 24 fits that go are the ones section 47 found no listing for: on the RC30
the five I4 engine parts (STM slipper, DNA intake, Healtech and Dynojet
quickshifters, RapidBike QS4) and Andreani, YSS, HyperPro and Antigravity
ATX-12; on the RG500 Vesrah, K-Tech's shock and fork springs, HyperPro, Rizoma,
Shorai LFX14A5, ATX-12 and ZEX; on the 250s HEL (NSR), Shorai (NSR, RGV),
Antigravity's small-case battery (all three) and NOS (NSR). Nothing is gained,
and the boxers move no fit. Fits 37,783 to 37,759 (on main after PR 317).
Parts per bike: RC30 117 to 108, RG500 59 to 51, NSR250R 55 to 51, RGV250 51
to 49, RS250 51 to 50, all above the 18 floor. `bike_models` and the current
config blobs change on the 13 rows and nothing else; reference times are
bit-identical and accuracy is unchanged. `tests/test_maker_lines.py` adds the
RC30 to `RELABELLED` (it sat in the old 600 and litre I4 sport windows only as
an inline four).

Still baselined: the CBR1000RR-R (2020, 2024) and RC213V-S share an 81 x 48.5 mm
bore and stroke but are different engines (inline four and V4), so the
same-engine rule's match is a coincidence there.

## 5. What moves

- `bike_models`: `cylinder_config` on the 14 rows above, nothing else.
- `bike_configs`: the layout in the same 14 config blobs. The V-Strom 1050
  2023-2026 row is imported by `patch_2026_12_15_market_splits`, which runs
  before the reseed and versions a config whose import differs, so it gets a
  new current `stock` config (and its curve and provenance rows); the old one
  stays as a non-current version.
- Parts rules: Arrow's V-Strom 650 slip-on and Akrapovic's V-Strom 1050
  slip-on named I2 and now name V2
  (`patch_2026_12_16_engine_layouts.py`, last in `RESEED_CHAIN`, and the seed
  catalog), so both keep fitting the bikes they are sold for.
- Fits: 37,796 to 37,783 bike-part pairs (on main after PR 313). The 13 that drop are all engine parts
  written for another layout: Hinson's I4 1000 cc+ clutch cover (V4SV, VMAX
  1200, VMAX 1700); NOS's litre-I4 60-shot kit, Suter's litre-I4 slipper, the
  ID725 x4 injector set (the VMAX 1200 is carburetted), DNA's I4 intake and the
  Healtech and Dynojet I4 quickshifters (VMAX 1200); NOS's I2/I3 40-shot kit
  (V-Strom 650); Dynojet's 200-500 cc single/twin and parallel-twin Power
  Commanders and the entry-twin QEM (Chinchilla 500). None is a bike-named row.
- Mod lane: `tests/test_maker_lines.py` checked that section 45's old
  Yoshimura window (I4, 1,150-1,350 cc) held exactly the bikes the module
  settles. The V4SV and VMAX 1200 sat in it only as inline fours, so the test
  now leaves them out (`RELABELLED`); the module still records their removal.
- Sim: nothing. Reference times bit-identical; accuracy unchanged.

## 6. The gate

`scripts/check_engine_layouts.py` (`make engine-layouts`, a CI step, about 2 s;
tests in `tests/test_engine_layouts.py`) fails on a finding not in its
baseline and on a baseline entry that no longer fires:

- `differs-from-maker-document`: a registry row whose inferred layout is
  another.
- `name-says-layout`: `V4` in a four's name, `V2` or `V-twin` in a twin's name,
  or `Boxer`, and the row lacks that layout. The cylinder count keeps version
  marks out (the YZF-R15 V4 is a single).
- `same-engine-layout-conflict`: two rows of one maker's engine (same
  cylinders and stroke type, bore and stroke within 0.6 mm) with different
  layouts.

Under the old inference the name rule catches the V4SV and the same-engine
rule catches the V-Strom 650 against the SV650 (a test checks both). The
VMAX 1200 shows that neither rule replaces a document: its name says nothing
and no other row shares its engine. The tests also hold the tracked database
to the inference: `bike_models` agrees with each current config blob, and each
corrected row reaches the database.

## 7. Leads

- Tuono 1000 R 2006: both layout reads print 97 x 67.5 mm (997.6 cc); the row
  carries 100 x 63.5.
- Benda LFC 700: stored I4, and one read (Ultimate Motorcycling) says inline
  four; a second read was not found.
- Benda Chinchilla 500: the row has no bore or stroke; 1000PS prints
  69 x 63.6 mm.
- The importer's V-twin tokens include bare numbers (`1190`, `1290`, `1390`);
  the same-engine rule would flag a twin they mislabel only if a sibling
  shares its engine.
