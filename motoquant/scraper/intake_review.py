"""
MotoQuant — Automated intake review
===================================
An automatic reviewer that stands between mined spec data and the catalog,
so a bad entry is fixed by a rule, held back, or flagged without anyone
having to read a triage report.

Why it exists: the 2026-12 data audit found 25 bikes whose manufacturer
kerb (curb / wet, full-tank) weight had been entered as ``dry_mass_kg``.
Sources label the same number dry, wet, kerb, curb or "ready to ride", so a
figure copied without its label is wrong by the whole fluid payload (the
importer adds fuel, oil and coolant on top of a dry mass). The validator's
physical bounds cannot see that: a kerb weight is a perfectly plausible
number. This module adds the checks that can.

Three stages, all pure functions over :class:`BikeSpec`:

1. **Label normalisation** (:func:`normalize_mass_label`). A source's own
   mass label ("Curb weight", "Wet weight (90% fuel)", "Weight without
   fuel", "Dry weight") maps to one of ``dry`` / ``no_fuel`` / ``wet``. A
   parser records the label it read in ``spec.raw_data`` under
   ``dry_mass_label`` / ``wet_mass_label`` (the field the number went
   into); the reviewer moves a mislabelled figure to the right field.

2. **Cross-source agreement** (:func:`reconcile_sources`). Readings of the
   same bike from several sources are compared field by field, masses on a
   common kerb basis. Agreement within tolerance is accepted (the bike is
   marked ``scraped_confirmed``). A disagreement is resolved by rule: a kW
   or lb-ft figure is converted, the cluster with the most source trust
   wins when it is backed by a primary source or by more than one source,
   and otherwise a critical field (displacement, power, torque, mass)
   holds the bike back while a non-critical one is dropped so the
   importer's own lookup applies.

3. **Plausibility review** (:func:`review_spec`). Per-bike checks a single
   number can fail: kerb-only manufacturers whose bike carries an
   unattested dry mass, dry/kerb pairs that are the same figure or too far
   apart, power-to-weight, mass against same-class peers, and gearing
   sanity (gear count, ratio ranges, first- and top-gear road speed).
   Figures copied from another engine are caught the same way: an
   undocumented gear set or primary that a bike of a different bore and
   stroke carries, and rated power and torque (with their rpm) identical to
   a different engine's. Four catalog bikes carried another model's engine
   or gearbox in December 2026 (reports/platform_errors_2026_12.md).

Each finding has a severity:

``reject``
    The spec is not imported (``import_spec`` returns ``None``).
``flag``
    The spec is imported with a lower confidence and the finding is written
    to the provenance table; the curated catalog's flags are pinned by
    ``scripts/check_intake_review.py`` so a new one fails CI.

and may carry a ``fix`` (field -> value). :func:`apply_review_fixes` applies
them; the automated intake paths (``import --spec-json`` and
``scripts/scrape_bike_specs.py``) do so before importing. The import path
itself never mutates a spec, so the curated catalog builds the same way
through ``import --known-bikes`` and the reseed chain.
"""

from __future__ import annotations

import copy
import math
import re
import statistics
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field
from typing import Any

from .spec import BikeSpec
from .validator import _source_confidence, validate_spec

REJECT = "reject"
FLAG = "flag"

# ────────────────────────────────────────────────────────
# 1. Mass label normalisation
# ────────────────────────────────────────────────────────

DRY = "dry"
NO_FUEL = "no_fuel"  # oil and coolant in, tank empty (KTM, some EU OEMs)
WET = "wet"  # kerb / curb / wet / ready to ride, full or 90 % tank

# Checked in this order: "without fuel" must win over "weight", and a
# "dry" in "dry weight ... ready to ride" is rarer than the reverse.
_NO_FUEL_PATTERNS = (
    r"un-?fuell?ed",
    r"tank\s+empty",
    r"without\s+fuel",
    r"w/?o\s+fuel",
    r"no\s+fuel",
    r"excl(?:uding|\.)?\s+fuel",
    r"empty\s+(?:fuel\s+)?tank",
    r"fuel\s+tank\s+empty",
)
_WET_PATTERNS = (
    r"\bkerb",
    r"\bcurb",
    r"\bwet\b",
    r"ready[\s-]+to[\s-]+ride",
    r"road[\s-]+ready",
    r"running\s+order",
    r"full(?:y)?\s+(?:fuel|tank)",
    r"tank\s+full",
    r"(?:all|with)\s+(?:the\s+)?fluids",
    r"with\s+(?:full\s+)?fuel",
    r"\d+\s*%\s*fuel",
    r"fuel(?:led|ed)",
    r"in\s+running",
)
_DRY_PATTERNS = (r"\bdry\b", r"without\s+(?:fluids|liquids|oil)")


def normalize_mass_label(label: str | None) -> str | None:
    """Map a source's mass label to ``dry`` / ``no_fuel`` / ``wet``.

    Returns ``None`` for a label that says nothing about fluids ("Weight",
    "Unladen weight", "Mass"), which the reviewer treats as ambiguous.
    """
    if not label:
        return None
    text = label.lower()
    for pat in _NO_FUEL_PATTERNS:
        if re.search(pat, text):
            return NO_FUEL
    for pat in _WET_PATTERNS:
        if re.search(pat, text):
            return WET
    for pat in _DRY_PATTERNS:
        if re.search(pat, text):
            return DRY
    return None


LABEL_KEYS = {"dry_mass_kg": "dry_mass_label", "wet_mass_kg": "wet_mass_label"}
# Source-table row names a parser stores verbatim in raw_data (bikez keeps
# every row it mapped under the site's own label).
ROW_LABELS = {"dry_mass_kg": ("Dry weight",), "wet_mass_kg": ("Wet weight",)}
_FIELD_KIND = {"dry_mass_kg": DRY, "wet_mass_kg": WET}


def _raw_label(spec: BikeSpec, field_name: str) -> str | None:
    """The source's own label for the figure stored in ``field_name``."""
    raw = spec.raw_data or {}
    key = LABEL_KEYS[field_name]
    if key in raw:  # an explicit None means "label cleared by a fix"
        return str(raw[key]) if raw[key] else None
    for row in ROW_LABELS[field_name]:
        if row in raw:
            return row
    return None


# ────────────────────────────────────────────────────────
# Mass bases
# ────────────────────────────────────────────────────────


def fluid_mass_kg(spec: BikeSpec) -> float:
    """Fuel + oil + coolant payload, the importer's own model.

    Kept identical to ``importer._fluid_mass_from_spec`` so that a kerb
    figure converted here and a dry figure built there meet exactly.
    """
    from .importer import _fluid_mass_from_spec

    return _fluid_mass_from_spec(spec)


def fuel_mass_kg(spec: BikeSpec) -> float:
    """Mass of a full tank: published capacity, else the importer's estimate."""
    if spec.fuel_capacity_l:
        return float(spec.fuel_capacity_l) * 0.74
    disp = float(spec.displacement_cc) if spec.displacement_cc else 1000.0
    return max(7.0, min(22.0, 7.0 + 0.011 * disp)) * 0.74


def kerb_basis_kg(value: float, kind: str, spec: BikeSpec) -> float:
    """Express a mass of the given kind as a kerb (wet) mass."""
    if kind == WET:
        return float(value)
    if kind == NO_FUEL:
        return float(value) + fuel_mass_kg(spec)
    return float(value) + fluid_mass_kg(spec)


def kerb_mass_kg(spec: BikeSpec) -> float | None:
    """The kerb mass the simulator will carry for this spec (no rider)."""
    if spec.wet_mass_kg:
        return float(spec.wet_mass_kg)
    if spec.dry_mass_kg:
        return kerb_basis_kg(spec.dry_mass_kg, DRY, spec)
    return None


# ────────────────────────────────────────────────────────
# Findings
# ────────────────────────────────────────────────────────


@dataclass
class Finding:
    code: str
    severity: str  # REJECT or FLAG
    field: str | None
    message: str
    fix: dict[str, Any] | None = None

    def as_dict(self) -> dict[str, Any]:
        out = {
            "code": self.code,
            "severity": self.severity,
            "field": self.field,
            "message": self.message,
        }
        if self.fix:
            out["fix"] = self.fix
        return out


@dataclass
class IntakeReview:
    """Everything the reviewer found about one bike."""

    bike: str
    findings: list[Finding] = field(default_factory=list)
    sources: list[str] = field(default_factory=list)

    @property
    def verdict(self) -> str:
        if any(f.severity == REJECT for f in self.findings):
            return REJECT
        if self.findings:
            return FLAG
        return "accept"

    @property
    def rejected(self) -> bool:
        return self.verdict == REJECT

    @property
    def flags(self) -> list[Finding]:
        return [f for f in self.findings if f.severity == FLAG]

    @property
    def codes(self) -> list[str]:
        return sorted({f.code for f in self.findings})

    def add(self, *args, **kwargs) -> None:
        self.findings.append(Finding(*args, **kwargs))

    def extend(self, other: IntakeReview) -> None:
        self.findings.extend(other.findings)
        for s in other.sources:
            if s not in self.sources:
                self.sources.append(s)

    def as_dict(self) -> dict[str, Any]:
        return {
            "bike": self.bike,
            "verdict": self.verdict,
            "sources": list(self.sources),
            "findings": [f.as_dict() for f in self.findings],
        }


def bike_label(spec: BikeSpec) -> str:
    years = f"{spec.year_from or '?'}"
    if spec.year_to and spec.year_to != spec.year_from:
        years += f"-{spec.year_to}"
    return f"{spec.manufacturer} {spec.model_name} ({years})"


def apply_review_fixes(spec: BikeSpec, review: IntakeReview) -> BikeSpec:
    """Return a copy of ``spec`` with every finding's fix applied."""
    fixed = copy.deepcopy(spec)
    for finding in review.findings:
        for name, value in (finding.fix or {}).items():
            if name == "raw_data":
                fixed.raw_data = {**(fixed.raw_data or {}), **value}
            else:
                setattr(fixed, name, value)
    return fixed


# ────────────────────────────────────────────────────────
# 2. Plausibility review (single spec)
# ────────────────────────────────────────────────────────

# Manufacturers that publish only a kerb / curb / wet mass, from the year
# their spec sheets stopped giving a dry figure. A dry_mass_kg for one of
# these, without a primary-source "dry" label, is most likely the kerb
# figure (every one of the 25 bikes fixed in the 2026-12 audit is in here).
KERB_ONLY_SINCE = {
    "honda": 2010,
    "yamaha": 2009,
    "kawasaki": 2008,
    "suzuki": 2009,
    "triumph": 2016,
    # Indian OEMs have only ever published a kerb weight.
    "bajaj": 1900,
    "tvs": 1900,
    "hero": 1900,
    "royal enfield": 1900,
    "mahindra": 1900,
    "jawa": 1900,
    "yezdi": 1900,
}

# Where between the two readings of a kerb-only maker's "dry" figure the
# line is drawn: it reads as dry only when it sits at least this share of the
# fluid payload below the peers' median kerb mass. The midpoint (0.5) treats
# both readings as equally likely, but these makers publish no dry figure, so
# the kerb reading is the likelier one and the line sits nearer the dry end.
# At 0.5 the audit's YZF-R7 (188 kg kerb) slipped through once the catalog's
# own mid-size kerb figures were corrected upwards (2026-12 kerb-weight fix).
KERB_PRIOR_SHARE = 0.75

# Sources whose label for a figure can be taken at its word. An aggregator
# (bikez and the like) relabels freely, so its "Dry weight" is no evidence.
PRIMARY_SOURCES = {"manufacturer", "service_manual", "spec_sheet", "dyno_validated"}

# Power-to-weight in hp per kg of kerb mass. The catalog's lightest-for-power
# street bikes sit at 1.1-1.2 (Panigale V4R, ZX-10RR); the supercharged H2R
# and the race-only HP4 Race reach 1.33. Above REJECT nothing on the road
# gets there: it is a units or label error.
PTW_FLAG = 1.20
PTW_REJECT = 1.60
PTW_LOW_FLAG = 0.04

# Kerb mass against same-class peers (same body family, 2/4-stroke,
# displacement within 15 %, model year within 12). The catalog's natural
# spread is about +-20 % (supermoto singles light, hyper-tourers heavy), so
# only a deviation beyond this is reported.
PEER_DEVIATION = 0.25
PEER_MIN = 4
_PEER_FAMILY = {
    "sport": "sport",
    "naked": "street",
    "muscle": "street",
    "standard": "street",
    "cruiser": "cruiser",
    "touring": "touring",
    "sport_touring": "touring",
    "touring_cruiser": "touring",
    "adventure": "adventure",
    "scooter": "scooter",
}

# Dry and kerb figures of one bike differ by the fluid payload. Below
# SAME_FIGURE_KG they are one number entered twice; above the fluid
# payload + WIDE_GAP_KG one of them belongs to another bike or variant.
SAME_FIGURE_KG = 2.0
WIDE_GAP_KG = 25.0

# Gearing sanity. Ranges cover every curated catalog bike with margin;
# outside them a ratio is mistyped or belongs to another bike.
FIRST_GEAR_RANGE = (1.30, 4.60)
TOP_GEAR_RANGE = (0.55, 1.60)
PRIMARY_RANGE = (1.00, 3.80)
CHAIN_REDUCTION_RANGE = (1.60, 4.60)
FIRST_GEAR_MAX_KMH = 200.0  # first-gear road speed at peak-power rpm
# Top-gear road speed at peak-power rpm over the power-limited top speed.
# Cruisers with an overdrive top sit near 0.57 and small commuters near 2.2;
# beyond these the overall ratio is off by a factor (a missing primary,
# swapped sprockets, a cassette from another bike).
TOP_SPEED_RATIO_RANGE = (0.50, 2.40)

# Copied figures (2026-12 engine-platform pass): four catalog bikes carried
# another model's engine or gearbox figures (Daytona 660, V-Strom 800DE,
# Tracer 9 GT, SV650 2016). Two bikes are on the same engine when their bore
# and stroke agree within ENGINE_MM_TOL (any maker: the BMW G 310 and TVS 310
# are one engine), or, without bore and stroke, when one maker's
# displacements agree within ENGINE_CC_TOL with the same cylinder count.
ENGINE_MM_TOL = 0.6
ENGINE_CC_TOL = 15
# A gear set is compared on at least this many ratios, rounded like the
# documents print them.
COPY_MIN_GEARS = 4
# A primary that is a multiple of this is a placeholder, not a copy.
ROUND_PRIMARY_STEP = 0.05


def _is_primary_source(spec: BikeSpec) -> bool:
    return (spec.source_name or "").lower() in PRIMARY_SOURCES


# The label a converted figure is filed under: a plain "kerb" that reads as
# WET on the next pass, with the source's own wording kept alongside.
KERB_LABEL = "kerb"


def _converted_labels(original: str | None) -> dict[str, Any]:
    out: dict[str, Any] = {"dry_mass_label": None, "wet_mass_label": KERB_LABEL}
    if original:
        out["mass_label_source"] = original
    return out


def _check_mass_labels(spec: BikeSpec, review: IntakeReview) -> None:
    for field_name in ("dry_mass_kg", "wet_mass_kg"):
        value = getattr(spec, field_name)
        label = _raw_label(spec, field_name)
        if value is None or label is None:
            continue
        kind = normalize_mass_label(label)
        if kind is None:
            review.add(
                "mass-label-ambiguous",
                FLAG,
                field_name,
                f"{field_name}={value:g} came from a field labelled {label!r}, "
                "which does not say whether fluids are included",
            )
            continue
        if kind == _FIELD_KIND[field_name]:
            continue
        if kind == DRY:  # a "dry" label on a figure stored as wet
            if spec.dry_mass_kg is not None and field_name == "wet_mass_kg":
                if abs(spec.dry_mass_kg - value) > SAME_FIGURE_KG:
                    review.add(
                        "mass-label-conflict",
                        REJECT,
                        field_name,
                        f"wet_mass_kg={value:g} is labelled {label!r} but "
                        f"dry_mass_kg={spec.dry_mass_kg:g}",
                    )
                    continue
            review.add(
                "mass-label-dry-in-wet",
                FLAG,
                field_name,
                f"wet_mass_kg={value:g} is labelled {label!r} by its source; "
                "moved to dry_mass_kg",
                fix={
                    "dry_mass_kg": float(value),
                    "wet_mass_kg": None,
                    "raw_data": {"dry_mass_label": label, "wet_mass_label": None},
                },
            )
            continue
        # WET or NO_FUEL: the figure belongs in wet_mass_kg on a kerb basis.
        target_kg = (
            float(value)
            if kind == WET
            else round(kerb_basis_kg(value, NO_FUEL, spec), 1)
        )
        other = spec.wet_mass_kg if field_name == "dry_mass_kg" else None
        if other and abs(other - target_kg) > SAME_FIGURE_KG:
            review.add(
                "mass-label-conflict",
                REJECT,
                field_name,
                f"{field_name}={value:g} is labelled {label!r} (kerb basis "
                f"{target_kg:g} kg) but wet_mass_kg={other:g}",
            )
            continue
        what = "includes fluids" if kind == WET else "has oil and coolant but no fuel"
        fix: dict[str, Any] = {
            "wet_mass_kg": target_kg,
            "raw_data": (
                {"dry_mass_label": None, "wet_mass_label": label}
                if kind == WET
                else _converted_labels(label)
            ),
        }
        if field_name == "dry_mass_kg":
            fix["dry_mass_kg"] = None
        review.add(
            "mass-label-kerb-in-dry"
            if field_name == "dry_mass_kg"
            else "mass-label-no-fuel",
            FLAG,
            field_name,
            f"{field_name}={value:g} is labelled {label!r} by its source, so it "
            f"{what}; filed as wet_mass_kg={target_kg:g}",
            fix=fix,
        )


def _kerb_only_oem_since(spec: BikeSpec) -> int | None:
    since = KERB_ONLY_SINCE.get((spec.manufacturer or "").strip().lower())
    if since is None or (spec.year_from or 0) < since:
        return None
    return since


def _peer_kerb_masses(
    spec: BikeSpec, peers: Sequence[BikeSpec], *, trusted_only: bool = False
) -> list[float]:
    """Kerb masses of same-class peers (same body family and cycle,
    displacement within 15 %, model year within 12).

    ``trusted_only`` leaves out peers whose own mass is an unattested dry
    figure from a kerb-only manufacturer, so a catalog that still holds
    kerb-as-dry entries does not drag the reference up.
    """
    if not spec.displacement_cc:
        return []
    fam = _peer_key(spec)
    two_stroke = spec.stroke_type == 2
    year = spec.year_from or 2000
    masses = []
    for p in peers:
        if p is spec or not p.displacement_cc or _peer_key(p) != fam:
            continue
        if (p.stroke_type == 2) != two_stroke:
            continue
        if abs(p.displacement_cc / spec.displacement_cc - 1.0) > 0.15:
            continue
        if abs((p.year_from or 2000) - year) > 12:
            continue
        if (
            trusted_only
            and p.wet_mass_kg is None
            and _kerb_only_oem_since(p) is not None
            and not _dry_label_attested(p)
        ):
            continue
        m = kerb_mass_kg(p)
        if m:
            masses.append(m)
    return masses


def _dry_label_attested(spec: BikeSpec) -> bool:
    """A primary source's own label says the dry_mass_kg figure is dry."""
    label = _raw_label(spec, "dry_mass_kg")
    return bool(
        label and normalize_mass_label(label) == DRY and _is_primary_source(spec)
    )


def _check_kerb_only_oem(
    spec: BikeSpec, review: IntakeReview, peers: Sequence[BikeSpec]
) -> None:
    """A dry mass from a manufacturer that publishes only kerb masses.

    The figure is tested both ways against same-class peers' kerb masses
    (trusted peers only): read as dry, the bike's kerb mass is figure +
    fluids; read as kerb, it is the figure itself. When reading it as dry
    fits the peers better, the figure is a genuine dry weight (a magazine
    or an older press kit) and nothing is reported. With too few peers to
    tell, it is reported.
    """
    if spec.dry_mass_kg is None or spec.wet_mass_kg is not None:
        return
    since = _kerb_only_oem_since(spec)
    if since is None or _dry_label_attested(spec):
        return
    if normalize_mass_label(_raw_label(spec, "dry_mass_kg")) in (WET, NO_FUEL):
        return  # the source says what it is; _check_mass_labels moves it
    value = float(spec.dry_mass_kg)
    fluids = fluid_mass_kg(spec)
    masses = _peer_kerb_masses(spec, peers, trusted_only=True)
    if len(masses) >= PEER_MIN:
        median = statistics.median(masses)
        if value <= median - KERB_PRIOR_SHARE * fluids:
            return  # reads as a dry weight
        verdict = (
            f"reads as the kerb figure: read as dry it would make a "
            f"{value + fluids:.0f} kg kerb bike, read as kerb {value:.0f} kg, and "
            f"{len(masses)} same-class peers have a median kerb mass of "
            f"{median:.0f} kg"
        )
    else:
        verdict = (
            "has no source label saying it is dry, and there are too few "
            "same-class peers to test it"
        )
    label = _raw_label(spec, "dry_mass_kg")
    fix = None
    if not _is_primary_source(spec):
        # Mined data: the figure is far more likely the kerb weight the
        # manufacturer publishes than a dry weight it does not.
        fix = {
            "dry_mass_kg": None,
            "wet_mass_kg": value,
            "raw_data": {
                "dry_mass_label": None,
                "wet_mass_label": "kerb (manufacturer convention"
                + (f"; source label {label!r})" if label else ")"),
            },
        }
    review.add(
        "dry-mass-from-kerb-only-oem",
        FLAG,
        "dry_mass_kg",
        f"{spec.manufacturer} publishes only a kerb mass"
        + (f" from {since}" if since > 1950 else "")
        + f"; dry_mass_kg={value:g} {verdict}",
        fix=fix,
    )


def _check_dry_wet_pair(spec: BikeSpec, review: IntakeReview) -> None:
    dry, wet = spec.dry_mass_kg, spec.wet_mass_kg
    if not (dry and wet) or wet < dry:  # wet < dry is a validator error
        return
    gap = wet - dry
    fluids = fluid_mass_kg(spec)
    if gap < SAME_FIGURE_KG:
        review.add(
            "dry-equals-kerb",
            FLAG,
            "dry_mass_kg",
            f"dry_mass_kg={dry:g} and wet_mass_kg={wet:g} are the same figure; "
            "kept as the kerb mass",
            fix={"dry_mass_kg": None},
        )
    elif gap > fluids + WIDE_GAP_KG:
        review.add(
            "dry-kerb-gap-wide",
            FLAG,
            "wet_mass_kg",
            f"kerb - dry = {gap:.0f} kg, but fuel, oil and coolant come to about "
            f"{fluids:.0f} kg: one figure is probably another variant's",
        )


def _check_power_to_weight(spec: BikeSpec, review: IntakeReview) -> None:
    kerb = kerb_mass_kg(spec)
    if not (kerb and spec.peak_power_hp):
        return
    ptw = spec.peak_power_hp / kerb
    detail = f"{spec.peak_power_hp:g} hp / {kerb:.0f} kg kerb = {ptw:.2f} hp/kg"
    if ptw > PTW_REJECT:
        review.add(
            "power-to-weight-impossible",
            REJECT,
            "peak_power_hp",
            f"{detail}: no road motorcycle gets there (units or label error)",
        )
    elif ptw > PTW_FLAG:
        review.add(
            "power-to-weight-high",
            FLAG,
            "peak_power_hp",
            f"{detail}: above every naturally aspirated road bike",
        )
    elif ptw < PTW_LOW_FLAG:
        review.add(
            "power-to-weight-low",
            FLAG,
            "peak_power_hp",
            f"{detail}: below any running motorcycle",
        )


def _peer_key(spec: BikeSpec) -> str:
    return _PEER_FAMILY.get((spec.category or "").lower(), "street")


def _check_peer_mass(
    spec: BikeSpec, review: IntakeReview, peers: Sequence[BikeSpec]
) -> None:
    kerb = kerb_mass_kg(spec)
    if not kerb:
        return
    masses = _peer_kerb_masses(spec, peers)
    if len(masses) < PEER_MIN:
        return
    median = statistics.median(masses)
    dev = kerb / median - 1.0
    if abs(dev) > PEER_DEVIATION:
        review.add(
            "mass-off-peers",
            FLAG,
            "dry_mass_kg" if spec.wet_mass_kg is None else "wet_mass_kg",
            f"kerb mass {kerb:.0f} kg is {dev:+.0%} from the median "
            f"{median:.0f} kg of {len(masses)} same-class peers",
        )


def _power_limited_top_speed_kmh(power_hp: float, mass_kg: float, cda: float) -> float:
    """Speed where 88 % of peak power meets drag + rolling resistance."""
    p = power_hp * 745.7 * 0.88
    lo, hi = 1.0, 200.0
    for _ in range(60):
        v = 0.5 * (lo + hi)
        if 0.5 * 1.2 * cda * v**3 + 0.015 * mass_kg * 9.81 * v < p:
            lo = v
        else:
            hi = v
    return lo * 3.6


def _check_gearing(spec: BikeSpec, review: IntakeReview) -> None:
    ratios = spec.gear_ratios
    if ratios:
        if spec.gears and len(ratios) != spec.gears:
            review.add(
                "gear-count-mismatch",
                FLAG,
                "gear_ratios",
                f"gears={spec.gears} but {len(ratios)} ratios are listed",
            )
        lo, hi = FIRST_GEAR_RANGE
        if not lo <= ratios[0] <= hi:
            review.add(
                "first-gear-out-of-range",
                FLAG,
                "gear_ratios",
                f"first gear {ratios[0]:g} is outside {lo}-{hi}",
            )
        lo, hi = TOP_GEAR_RANGE
        if not lo <= ratios[-1] <= hi:
            review.add(
                "top-gear-out-of-range",
                FLAG,
                "gear_ratios",
                f"top gear {ratios[-1]:g} is outside {lo}-{hi}",
            )
    if spec.primary_ratio is not None:
        lo, hi = PRIMARY_RANGE
        if not lo <= spec.primary_ratio <= hi:
            review.add(
                "primary-out-of-range",
                FLAG,
                "primary_ratio",
                f"primary ratio {spec.primary_ratio:g} is outside {lo}-{hi}",
            )
    if spec.front_sprocket and spec.rear_sprocket:
        red = spec.rear_sprocket / spec.front_sprocket
        lo, hi = CHAIN_REDUCTION_RANGE
        if not lo <= red <= hi:
            review.add(
                "final-drive-out-of-range",
                FLAG,
                "rear_sprocket",
                f"{spec.front_sprocket}/{spec.rear_sprocket} sprockets give "
                f"{red:.2f}:1, outside {lo}-{hi}",
            )
    _check_road_speeds(spec, review)


def _same_engine(a: BikeSpec, b: BikeSpec) -> bool:
    """Same engine platform, by bore and stroke (see ENGINE_MM_TOL)."""
    if (a.cylinders or 0) != (b.cylinders or 0):
        return False
    if (a.stroke_type or 4) != (b.stroke_type or 4):
        return False
    if a.bore_mm and a.stroke_mm and b.bore_mm and b.stroke_mm:
        return (
            abs(a.bore_mm - b.bore_mm) <= ENGINE_MM_TOL
            and abs(a.stroke_mm - b.stroke_mm) <= ENGINE_MM_TOL
        )
    same_maker = (a.manufacturer or "").strip().lower() == (
        b.manufacturer or ""
    ).strip().lower()
    return (
        same_maker
        and abs((a.displacement_cc or 0) - (b.displacement_cc or 0)) <= ENGINE_CC_TOL
    )


def _gear_key(ratios) -> tuple[float, ...] | None:
    key = tuple(round(float(r), 3) for r in (ratios or ()))
    return key if len(key) >= COPY_MIN_GEARS else None


def _documented_gearing(spec: BikeSpec) -> dict | None:
    from .sourced_gearing import sourced_gearing_for

    return sourced_gearing_for(spec.manufacturer, spec.model_name, spec.year_from)


def _names(specs: Sequence[BikeSpec], limit: int = 4) -> str:
    out = ", ".join(bike_label(s) for s in specs[:limit])
    return out + (f" and {len(specs) - limit} more" if len(specs) > limit else "")


def _is_other(spec: BikeSpec, peer: BikeSpec) -> bool:
    return peer is not spec and identity_key(peer) != identity_key(spec)


def _check_copied_gearing(
    spec: BikeSpec, review: IntakeReview, peers: Sequence[BikeSpec]
) -> None:
    """An undocumented gear set or primary that another engine owns.

    Only a bike without sourced gearing is checked: the simulation runs a
    sourced bike on its documents, whatever its catalog row says. A set is
    left alone when a documented bike of the same engine has it too (one
    gearbox in several models); makers also share gearboxes between engines,
    so a finding is a question for the documents, not a verdict."""
    if _documented_gearing(spec) is not None:
        return
    key = _gear_key(spec.gear_ratios)
    primary = spec.primary_ratio
    if primary is not None and (
        abs(primary / ROUND_PRIMARY_STEP - round(primary / ROUND_PRIMARY_STEP)) < 1e-6
    ):
        primary = None  # a round placeholder is no evidence of a copy
    if key is None and primary is None:
        return
    set_same, set_doc, set_undoc = False, [], []
    prim_same, prim_other = False, []
    for peer in peers:
        if not _is_other(spec, peer):
            continue
        doc = _documented_gearing(peer)
        same = _same_engine(spec, peer)
        peer_key = _gear_key(doc["ratios"]) if doc else _gear_key(peer.gear_ratios)
        if key is not None and peer_key == key:
            if same:
                set_same = set_same or doc is not None
            else:
                (set_doc if doc else set_undoc).append(peer)
        peer_primary = doc.get("primary") if doc else peer.primary_ratio
        if primary is not None and peer_primary is not None:
            if abs(peer_primary - primary) < 5e-4:
                if same:
                    prim_same = prim_same or doc is not None
                else:
                    prim_other.append(peer)
    if not set_same and set_doc:
        review.add(
            "gear-set-of-another-engine",
            FLAG,
            "gear_ratios",
            f"undocumented gear set {list(key)} is the documented set of "
            f"{_names(set_doc)}, a different engine",
        )
    elif not set_same and set_undoc:
        review.add(
            "gear-set-shared-across-engines",
            FLAG,
            "gear_ratios",
            f"undocumented gear set {list(key)} is also given to "
            f"{_names(set_undoc)}, a different engine",
        )
    if not prim_same and prim_other:
        review.add(
            "primary-of-another-engine",
            FLAG,
            "primary_ratio",
            f"undocumented primary {primary:g} is also the primary of "
            f"{_names(prim_other)}, a different engine",
        )


def _check_copied_power(
    spec: BikeSpec, review: IntakeReview, peers: Sequence[BikeSpec]
) -> None:
    """Rated power and torque, both with their rpm, identical to another
    engine's: a copied figure, or a bore and stroke that do not belong to
    one of the bikes (the platform grouping then splits one engine)."""
    figures = (
        spec.peak_power_hp,
        spec.peak_power_rpm,
        spec.peak_torque_nm,
        spec.peak_torque_rpm,
    )
    if None in figures:
        return
    others = [
        peer
        for peer in peers
        if _is_other(spec, peer)
        and (
            peer.peak_power_hp,
            peer.peak_power_rpm,
            peer.peak_torque_nm,
            peer.peak_torque_rpm,
        )
        == figures
        and not _same_engine(spec, peer)
    ]
    if others:
        review.add(
            "power-figures-of-another-engine",
            FLAG,
            "peak_power_hp",
            f"{figures[0]:g} hp at {figures[1]} rpm and {figures[2]:g} Nm at "
            f"{figures[3]} rpm are also the figures of {_names(others)}, whose "
            "bore and stroke differ: a copied figure or a wrong bore and stroke",
        )


def _check_road_speeds(spec: BikeSpec, review: IntakeReview) -> None:
    """Road speed at peak-power rpm in first and top, on the built config.

    Uses ``spec_to_bike_config`` so the gearing checked is the gearing the
    simulator will run, Tier-1/Tier-2 lookups included.
    """
    if not (spec.peak_power_rpm and spec.peak_power_hp):
        return
    kerb = kerb_mass_kg(spec)
    if not kerb:
        return
    try:
        from .importer import spec_to_bike_config

        cfg = spec_to_bike_config(spec)
    except Exception:  # noqa: BLE001 - the validator reports unbuildable specs
        return
    d = cfg.drivetrain
    radius = cfg.tires.rear_rolling_radius_m
    if not (d.gear_ratios and radius and d.primary_ratio and d.final_drive_ratio):
        return

    def road_kmh(gear: float) -> float:
        wheel_rpm = spec.peak_power_rpm / (d.primary_ratio * gear * d.final_drive_ratio)
        return wheel_rpm * 2 * math.pi * radius / 60 * 3.6

    v1 = road_kmh(d.gear_ratios[0])
    if v1 > FIRST_GEAR_MAX_KMH:
        review.add(
            "first-gear-too-tall",
            FLAG,
            "gear_ratios",
            f"first gear reaches {v1:.0f} km/h at the power peak",
        )
    cda = (cfg.aero.cd or 0.6) * (cfg.aero.frontal_area_m2 or 0.5)
    v_power = _power_limited_top_speed_kmh(spec.peak_power_hp, kerb + 75.0, cda)
    ratio = road_kmh(d.gear_ratios[-1]) / v_power
    lo, hi = TOP_SPEED_RATIO_RANGE
    if not lo <= ratio <= hi:
        review.add(
            "top-gear-mismatch",
            FLAG,
            "gear_ratios",
            f"top gear reaches {road_kmh(d.gear_ratios[-1]):.0f} km/h at the power "
            f"peak against a power-limited top speed of {v_power:.0f} km/h "
            f"({ratio:.2f}x, plausible {lo}-{hi}x)",
        )


_PEER_CACHE: list[BikeSpec] | None = None


def default_peers() -> list[BikeSpec]:
    """The curated catalog, the reference class for peer comparisons."""
    global _PEER_CACHE
    if _PEER_CACHE is None:
        from .known_bikes import ALL_KNOWN_BIKES

        _PEER_CACHE = list(ALL_KNOWN_BIKES)
    return _PEER_CACHE


def review_spec(
    spec: BikeSpec, peers: Sequence[BikeSpec] | None = None
) -> IntakeReview:
    """Run every single-spec check. Never mutates ``spec``."""
    review = IntakeReview(bike=bike_label(spec), sources=[spec.source_name])
    probe = copy.deepcopy(spec)  # validate_spec rewrites unit mistakes in place
    validation = validate_spec(probe)
    for err in validation.errors:
        review.add("validator", REJECT, None, err)
    if validation.errors:
        return review
    _check_mass_labels(spec, review)
    pool = default_peers() if peers is None else peers
    _check_kerb_only_oem(spec, review, pool)
    _check_dry_wet_pair(spec, review)
    _check_power_to_weight(spec, review)
    _check_peer_mass(spec, review, pool)
    _check_gearing(spec, review)
    _check_copied_gearing(spec, review, pool)
    _check_copied_power(spec, review, pool)
    return review


# ────────────────────────────────────────────────────────
# 3. Cross-source agreement
# ────────────────────────────────────────────────────────

# Relative tolerance under which two sources agree on a field. Power gets
# room for DIN / SAE / EC rating and market variants; masses are compared
# on a kerb basis after label normalisation.
TOLERANCES = {
    "displacement_cc": 0.02,
    "bore_mm": 0.01,
    "stroke_mm": 0.01,
    "compression_ratio": 0.03,
    "peak_power_hp": 0.04,
    "peak_power_rpm": 0.05,
    "peak_torque_nm": 0.05,
    "peak_torque_rpm": 0.10,
    "wheelbase_mm": 0.015,
    "seat_height_mm": 0.03,
    "fuel_capacity_l": 0.06,
    "primary_ratio": 0.01,
    "kerb_mass_kg": 0.03,
}
EXACT_FIELDS = ("gears", "cylinders", "front_sprocket", "rear_sprocket", "stroke_type")
TEXT_FIELDS = ("front_tire_size", "rear_tire_size", "final_drive")
# A disagreement on one of these cannot be dropped: the bike is held back.
CRITICAL_FIELDS = {
    "displacement_cc",
    "peak_power_hp",
    "peak_power_rpm",
    "peak_torque_nm",
    "kerb_mass_kg",
}
# Wrong-unit factors between sources: (field, factor, small unit).
UNIT_FACTORS = {
    "peak_power_hp": ((1.341, "kW"),),
    "peak_torque_nm": ((1.3558, "lb-ft"), (9.80665, "kgf-m")),
}
# One primary source outweighs any number of aggregators; otherwise a
# winning cluster needs two sources behind it.
PRIMARY_TRUST = 0.85


@dataclass
class _Reading:
    value: Any
    spec: BikeSpec
    trust: float
    label: str | None = None  # for masses: the kind the figure was given as
    converted: bool = False  # value rewritten from another unit by _unit_fix


def identity_key(spec: BikeSpec) -> tuple[str, str, int | None]:
    """Same bike, whatever the source's spelling of the model name."""
    model = re.sub(r"[^a-z0-9]", "", (spec.model_name or "").lower())
    return ((spec.manufacturer or "").strip().lower(), model, spec.year_from)


def _trust(spec: BikeSpec) -> float:
    return _source_confidence(spec.source_name)


def _agree(a: float, b: float, tol: float) -> bool:
    if a == b:
        return True
    return abs(a - b) <= tol * max(abs(a), abs(b))


def _clusters(readings: list[_Reading], tol: float) -> list[list[_Reading]]:
    groups: list[list[_Reading]] = []
    for r in sorted(readings, key=lambda r: r.value):
        if groups and _agree(groups[-1][0].value, r.value, tol):
            groups[-1].append(r)
        else:
            groups.append([r])
    return sorted(groups, key=lambda g: -sum(r.trust for r in g))


def _unit_fix(name: str, readings: list[_Reading], tol: float) -> list[str]:
    """Convert a reading that is another reading in a smaller unit."""
    notes = []
    for factor, unit in UNIT_FACTORS.get(name, ()):
        for r in readings:
            for other in readings:
                if other is r or other.value <= r.value:
                    continue
                if _agree(r.value * factor, other.value, tol):
                    notes.append(
                        f"{r.spec.source_name} gave {r.value:g} ({unit}); "
                        f"converted to {r.value * factor:.1f}"
                    )
                    r.value = r.value * factor
                    r.converted = True
                    break
    return notes


def _mass_readings(specs: list[BikeSpec]) -> list[_Reading]:
    readings = []
    for s in specs:
        for field_name in ("wet_mass_kg", "dry_mass_kg"):
            v = getattr(s, field_name)
            if v is None:
                continue
            label = _raw_label(s, field_name)
            kind = normalize_mass_label(label) or _FIELD_KIND[field_name]
            readings.append(
                _Reading(
                    value=kerb_basis_kg(v, kind, s),
                    spec=s,
                    trust=_trust(s),
                    label=kind,
                )
            )
            break  # one mass per source: the kerb figure when both are given
    return readings


def _sources(group: list[_Reading], *, unconverted: bool = False) -> set[str]:
    return {r.spec.source_name for r in group if not (unconverted and r.converted)}


def _group_trust(group: list[_Reading]) -> float:
    """Summed trust, each source counted once (a duplicate row is no vote)."""
    best: dict[str, float] = {}
    for r in group:
        best[r.spec.source_name] = max(best.get(r.spec.source_name, 0.0), r.trust)
    return sum(best.values())


def _resolve(
    name: str,
    readings: list[_Reading],
    tol: float,
    review: IntakeReview,
) -> tuple[_Reading | None, bool]:
    """Pick the agreed value, or the rule-backed winner, or None.

    Returns ``(reading, confirmed)``; ``confirmed`` is True only when two
    distinct sources, neither converted from another unit, back the value.

    Rules, in order: one cluster -> it. A primary source (trust >=
    PRIMARY_TRUST) outweighs any number of aggregators, so when every
    primary reading sits in one cluster, that cluster wins. Without a
    primary, the winner needs two distinct sources and more summed trust
    than the runner-up. Otherwise the field is unresolved.
    """
    if len(readings) == 1:
        return readings[0], False
    for note in _unit_fix(name, readings, tol):
        review.add("source-unit-converted", FLAG, name, note)
    groups = sorted(_clusters(readings, tol), key=lambda g: -_group_trust(g))
    if len(groups) == 1:
        best = max(groups[0], key=lambda r: r.trust)
        return best, len(_sources(groups[0], unconverted=True)) >= 2
    summary = "; ".join(f"{r.spec.source_name}={r.value:g}" for g in groups for r in g)
    primary_groups = [g for g in groups if any(r.trust >= PRIMARY_TRUST for r in g)]
    winner = None
    if len(primary_groups) == 1:
        winner = primary_groups[0]
    elif not primary_groups:
        top, runner = groups[0], groups[1]
        if len(_sources(top)) >= 2 and _group_trust(top) > _group_trust(runner):
            winner = top
    if winner is not None:
        best = max(winner, key=lambda r: r.trust)
        review.add(
            "sources-disagree",
            FLAG,
            name,
            f"sources disagree on {name} ({summary}); took {best.value:g} "
            f"from {best.spec.source_name}",
        )
        return best, len(_sources(winner, unconverted=True)) >= 2
    reason = (
        "primary sources disagree with each other"
        if len(primary_groups) > 1
        else "none is a primary source or backed by a second source"
    )
    if name in CRITICAL_FIELDS:
        review.add(
            "sources-disagree-unresolved",
            REJECT,
            name,
            f"sources disagree on {name} ({summary}) and {reason}",
        )
    else:
        review.add(
            "sources-disagree-dropped",
            FLAG,
            name,
            f"sources disagree on {name} ({summary}) and {reason}; left unset "
            "so the importer's own lookup applies",
        )
    return None, False


def _exact_key(value: Any) -> Any:
    if isinstance(value, (int, float)):
        return float(value)
    return str(value).replace(" ", "").upper()


def _resolve_exact(
    name: str, ordered: list[BikeSpec], review: IntakeReview
) -> tuple[bool, Any, bool]:
    """(present, value, confirmed) for a field compared exactly."""
    values = [(getattr(s, name), s) for s in ordered if getattr(s, name) is not None]
    if not values:
        return False, None, False
    readings = [
        _Reading(value=i, spec=s, trust=_trust(s)) for i, (_, s) in enumerate(values)
    ]
    groups: dict[Any, list[_Reading]] = {}
    for (v, _), r in zip(values, readings, strict=True):
        groups.setdefault(_exact_key(v), []).append(r)
    clusters = sorted(groups.values(), key=lambda g: -_group_trust(g))
    if len(clusters) == 1:
        return True, values[0][0], len(_sources(clusters[0])) >= 2
    detail = "; ".join(f"{s.source_name}={v}" for v, s in values)
    primary = [g for g in clusters if any(r.trust >= PRIMARY_TRUST for r in g)]
    winner = None
    if len(primary) == 1:
        winner = primary[0]
    elif not primary and len(_sources(clusters[0])) >= 2:
        if _group_trust(clusters[0]) > _group_trust(clusters[1]):
            winner = clusters[0]
    if winner is not None:
        best = max(winner, key=lambda r: r.trust)
        value = values[best.value][0]
        review.add(
            "sources-disagree",
            FLAG,
            name,
            f"sources disagree on {name} ({detail}); took {value} from "
            f"{best.spec.source_name}",
        )
        return True, value, len(_sources(winner)) >= 2
    review.add(
        "sources-disagree-dropped",
        FLAG,
        name,
        f"sources disagree on {name} ({detail}); left unset so the importer's "
        "own lookup applies",
    )
    return True, None, False


def reconcile_sources(specs: Sequence[BikeSpec]) -> tuple[BikeSpec, IntakeReview]:
    """Merge readings of ONE bike from several sources into one spec.

    The most trusted source is the base; each field takes the agreed (or
    rule-resolved) value, and a field only one source gives is taken from
    it. The merged spec is then reviewed with :func:`review_spec` by the
    caller.
    """
    if not specs:
        raise ValueError("reconcile_sources needs at least one spec")
    ordered = sorted(specs, key=_trust, reverse=True)
    merged = copy.deepcopy(ordered[0])
    review = IntakeReview(
        bike=bike_label(merged), sources=[s.source_name for s in ordered]
    )
    if len(ordered) == 1:
        return merged, review

    confirmed: list[str] = []
    for name, tol in TOLERANCES.items():
        if name == "kerb_mass_kg":
            continue
        readings = [
            _Reading(getattr(s, name), s, _trust(s))
            for s in ordered
            if getattr(s, name) is not None
        ]
        if not readings:
            continue
        chosen, ok = _resolve(name, readings, tol, review)
        setattr(merged, name, None if chosen is None else chosen.value)
        if ok:
            confirmed.append(name)

    for name in EXACT_FIELDS + TEXT_FIELDS:
        present, value, ok = _resolve_exact(name, ordered, review)
        if present:
            setattr(merged, name, value)
        if ok:
            confirmed.append(name)

    _merge_gear_ratios(ordered, merged, review, confirmed)
    _merge_mass(ordered, merged, review, confirmed)

    if confirmed and not _is_primary_source(merged):
        merged.source_name = "scraped_confirmed"
    for name in confirmed:
        key = "dry_mass_kg" if name == "kerb_mass_kg" else name
        merged.field_confidence[key] = min(
            0.97, max(merged.field_confidence.get(key, 0.0), _trust(merged)) + 0.05
        )
    return merged, review


def _merge_gear_ratios(
    ordered: list[BikeSpec],
    merged: BikeSpec,
    review: IntakeReview,
    confirmed: list[str],
) -> None:
    sets = [(s.gear_ratios, s) for s in ordered if s.gear_ratios]
    if len(sets) < 2:
        return
    first, top_spec = sets[0]
    agree = all(
        len(r) == len(first)
        and all(_agree(a, b, TOLERANCES["primary_ratio"]) for a, b in zip(r, first))
        for r, _ in sets[1:]
    )
    if agree:
        merged.gear_ratios = list(first)
        if len({s.source_name for _, s in sets}) >= 2:
            confirmed.append("gear_ratios")
    elif _trust(top_spec) >= PRIMARY_TRUST:
        merged.gear_ratios = list(first)
        review.add(
            "sources-disagree",
            FLAG,
            "gear_ratios",
            f"sources disagree on gear_ratios; took {top_spec.source_name}'s",
        )
    else:
        merged.gear_ratios = None
        review.add(
            "sources-disagree-dropped",
            FLAG,
            "gear_ratios",
            "sources disagree on gear_ratios; left unset so the Tier-1/Tier-2 "
            "lookup applies",
        )


def _merge_mass(
    ordered: list[BikeSpec],
    merged: BikeSpec,
    review: IntakeReview,
    confirmed: list[str],
) -> None:
    readings = _mass_readings(ordered)
    if not readings:
        return
    if len(readings) > 1:
        _flag_same_number_different_label(ordered, review)
    tol = TOLERANCES["kerb_mass_kg"]
    chosen, ok = _resolve("kerb_mass_kg", readings, tol, review)
    if chosen is None:
        merged.dry_mass_kg = merged.wet_mass_kg = None
        return
    if ok:
        confirmed.append("kerb_mass_kg")
    # A kerb figure in the agreeing set wins over a dry one: it is what the
    # simulator carries, and the kerb-only check cannot second-guess it.
    agreeing = [r for r in readings if _agree(r.value, chosen.value, tol)]
    kerb_kind = [r for r in agreeing if r.label in (WET, NO_FUEL)]
    raw = {**(merged.raw_data or {})}
    if kerb_kind:
        pick = max(kerb_kind, key=lambda r: r.trust)
        merged.wet_mass_kg = round(pick.value, 1)
        merged.dry_mass_kg = None
        src_label = _raw_label(pick.spec, "wet_mass_kg") or _raw_label(
            pick.spec, "dry_mass_kg"
        )
        if pick.label == WET:
            raw.update(
                {"dry_mass_label": None, "wet_mass_label": src_label or KERB_LABEL}
            )
        else:
            raw.update(_converted_labels(src_label))
    else:
        src = chosen.spec
        merged.dry_mass_kg = src.dry_mass_kg or src.wet_mass_kg
        merged.wet_mass_kg = None
        raw["dry_mass_label"] = _raw_label(src, "dry_mass_kg") or _raw_label(
            src, "wet_mass_kg"
        )
        raw["wet_mass_label"] = None
    merged.raw_data = raw


def _flag_same_number_different_label(
    ordered: list[BikeSpec], review: IntakeReview
) -> None:
    """The VMAX case: one site calls 310 kg wet, another calls it dry."""
    seen: dict[float, tuple[str, str]] = {}
    for s in ordered:
        for field_name in ("dry_mass_kg", "wet_mass_kg"):
            v = getattr(s, field_name)
            if v is None:
                continue
            kind = (
                normalize_mass_label(_raw_label(s, field_name))
                or _FIELD_KIND[field_name]
            )
            key = round(float(v))
            if key in seen and seen[key][0] != kind:
                review.add(
                    "mass-label-disagree",
                    FLAG,
                    field_name,
                    f"{v:g} kg is {seen[key][0]} on {seen[key][1]} but {kind} on "
                    f"{s.source_name}; the more trusted source's label is used",
                )
            seen.setdefault(key, (kind, s.source_name))


# ────────────────────────────────────────────────────────
# Batch intake
# ────────────────────────────────────────────────────────


@dataclass
class IntakeResult:
    accepted: list[BikeSpec]
    reviews: list[IntakeReview]
    accepted_reviews: list[IntakeReview] = field(default_factory=list)

    @property
    def rejected(self) -> list[IntakeReview]:
        return [r for r in self.reviews if r.rejected]

    @property
    def flagged(self) -> list[IntakeReview]:
        return [r for r in self.reviews if r.verdict == FLAG]

    def summary(self) -> dict[str, int]:
        return {
            "bikes": len(self.reviews),
            "accepted": len(self.accepted),
            "flagged": len(self.flagged),
            "rejected": len(self.rejected),
        }

    def to_markdown(self) -> str:
        s = self.summary()
        lines = [
            "# Intake review",
            "",
            f"{s['bikes']} bikes: {s['accepted']} accepted "
            f"({s['flagged']} with flags), {s['rejected']} held back.",
            "",
            "Fixes listed with a finding were applied before import.",
            "",
        ]
        for verdict, title in ((REJECT, "Held back"), (FLAG, "Accepted with flags")):
            rows = [r for r in self.reviews if r.verdict == verdict]
            lines += [f"## {title}", ""]
            if not rows:
                lines += ["(none)", ""]
                continue
            for r in rows:
                lines.append(f"- **{r.bike}** ({', '.join(r.sources)})")
                for f in r.findings:
                    lines.append(f"  - [{f.severity}] `{f.code}`: {f.message}")
            lines.append("")
        return "\n".join(lines)


MAX_FIX_PASSES = 4


def review_and_fix(
    spec: BikeSpec, peers: Sequence[BikeSpec] | None = None
) -> tuple[BikeSpec, IntakeReview]:
    """Apply review fixes until a pass proposes none (at most MAX_FIX_PASSES).

    One fix can expose another (a "dry" label moved onto a kerb-only
    manufacturer's figure, say), so a single pass is not enough. The
    returned review lists every fix applied on the way, then whatever the
    final pass still finds.
    """
    current = spec
    applied: list[Finding] = []
    seen = []
    for _ in range(MAX_FIX_PASSES):
        review = review_spec(current, peers)
        fixes = [f for f in review.findings if f.fix]
        if not fixes or review.rejected:
            break
        state = (current.dry_mass_kg, current.wet_mass_kg, dict(current.raw_data or {}))
        if state in seen:  # a fix undoing another: stop where we are
            break
        seen.append(state)
        applied += fixes
        current = apply_review_fixes(current, review)
    else:
        review = review_spec(current, peers)
    out = IntakeReview(bike=review.bike, sources=list(review.sources))
    out.findings = applied + [f for f in review.findings if not f.fix]
    # A fix the last pass still proposes was not applied: keep it, minus fix.
    for f in review.findings:
        if f.fix:
            out.add(f.code, f.severity, f.field, f.message + " (not applied)")
    return current, out


def review_intake(
    specs: Iterable[BikeSpec], peers: Sequence[BikeSpec] | None = None
) -> IntakeResult:
    """The automated intake: group, reconcile, fix, review, gate.

    Readings of the same bike (same manufacturer, model and first year)
    from different sources are reconciled into one spec; each spec then has
    its review fixes applied (:func:`review_and_fix`), and only specs with
    no ``reject`` finding are returned for import, each with its review in
    ``accepted_reviews`` so the importer records what reconciliation found.
    """
    groups: dict[tuple, list[BikeSpec]] = {}
    for spec in specs:
        groups.setdefault(identity_key(spec), []).append(spec)
    accepted: list[BikeSpec] = []
    accepted_reviews: list[IntakeReview] = []
    reviews: list[IntakeReview] = []
    for group in groups.values():
        merged, review = reconcile_sources(group)
        fixed, final = review_and_fix(merged, peers)
        review.findings += final.findings
        reviews.append(review)
        if not review.rejected:
            accepted.append(fixed)
            accepted_reviews.append(review)
    return IntakeResult(
        accepted=accepted, reviews=reviews, accepted_reviews=accepted_reviews
    )


# ────────────────────────────────────────────────────────
# Curated-catalog gate
# ────────────────────────────────────────────────────────


def catalog_keys(specs: Sequence[BikeSpec]) -> list[str]:
    """Stable per-spec keys 'mfr|model|from-to' ('#n' for repeats).

    The same keys as scripts/check_gearing_plausibility.py, so the two
    gates' baselines line up bike for bike.
    """
    seen: dict[str, int] = {}
    keys = []
    for s in specs:
        base = f"{s.manufacturer}|{s.model_name}|{s.year_from}-{s.year_to}"
        n = seen.get(base, 0)
        seen[base] = n + 1
        keys.append(base if n == 0 else f"{base}#{n + 1}")
    return keys


def review_catalog(specs: Sequence[BikeSpec]) -> dict[str, IntakeReview]:
    """Review every curated spec against the rest of the catalog."""
    peers = list(specs)
    return {
        key: review_spec(spec, peers)
        for key, spec in zip(catalog_keys(specs), specs, strict=True)
    }
