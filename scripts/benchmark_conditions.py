"""benchmark_conditions.py — run a benchmark's sim the way the test was run.

A published quarter-mile figure is the product of a place, a day, a rider and
(sometimes) a correction the magazine applied afterwards. Until 2026-12 every
benchmark comparison simulated one generic day instead: sea level, 25 °C,
50 % humidity, no wind, a 75 kg rider and a full tank, and compared the
result with whatever the source printed. Where a source says how its tests
were run, that is a mismatch the sim can remove.

``scripts/benchmark_conditions.json`` records what each source states:

* ``profiles`` — conditions a publication states for its tests of a period
  (Sport Rider: a 2,000 ft track and NHRA altitude factors until the track
  closed in 2010, then Fontana or Buttonwillow uncorrected; Cycle World in
  2008-2011: a 2,600 ft site, corrected to sea level);
* ``rows`` — the benchmark rows (manufacturer, model, year, as in
  ``scripts/validation_sweep.BENCHMARKS``) each profile applies to, plus
  anything the individual test states (a tester's weight, the venue) and
  anything the tester measured on the bike it ran: its weight on a scale
  and its power on a dyno (``measured_bike`` names the row of
  ``scripts/sport_rider_tables.json`` the two figures come from).

Every entry carries the passage it rests on (``evidence``: URL and short
quotes) and was read twice, independently, before it landed.

Two things happen to a row with conditions:

1. the bike is simulated under them (``apply_to_config``): altitude,
   weather, wind, rider mass and fuel load replace the generic values, and
   a test bike that was weighed and run on a dyno is simulated at that
   weight and that power instead of the catalog's;
2. the result gets the correction the publisher applied to its own run
   (``publish``): Sport Rider multiplied a 2,000 ft pass by 0.9770 (time)
   and 1.0241 (speed) and printed that, so the sim's 2,000 ft pass is
   multiplied by the same factors before it is compared.

Nothing here is fitted. A value is recorded because a source states it, and a
row with no stated conditions keeps the generic day.
"""

from __future__ import annotations

import dataclasses
import json
from pathlib import Path

__all__ = [
    "CONDITIONS_PATH",
    "ENVIRONMENT_FIELDS",
    "BIKE_FIELDS",
    "RIDING_GEAR_KG",
    "Conditions",
    "row_key",
    "load_conditions",
    "conditions_for",
    "apply_to_config",
    "publish",
    "nhra_altitude_factors",
    "sim_wheel_power_hp",
    "scale_to_wheel_power",
]

CONDITIONS_PATH = Path(__file__).resolve().parent / "benchmark_conditions.json"

#: ``set`` keys that map straight onto ``motoquant.models.EnvironmentParams``.
ENVIRONMENT_FIELDS = (
    "altitude_m",
    "ambient_temp_c",
    "relative_humidity_pct",
    "barometric_pressure_hpa",
    "track_temp_c",
    "track_surface",
    "wind_speed_ms",
    "wind_direction_deg",
)

#: ``set`` keys that describe the rider and the load.
#:
#: * ``rider_mass_kg`` — the rider as weighed in riding gear;
#: * ``rider_body_mass_kg`` — a stated body weight; the gear is added;
#: * ``fuel_fraction`` — share of a full tank on board (1.0 = full).
LOAD_FIELDS = ("rider_mass_kg", "rider_body_mass_kg", "fuel_fraction")

#: ``set`` keys that describe the bike that was tested, as the tester measured
#: it (both replace catalog figures for that one row):
#:
#: * ``bike_wet_mass_kg`` — on a scale with every fluid and a full tank;
#: * ``wheel_power_hp`` — peak power at the rear wheel on the tester's dyno.
BIKE_FIELDS = ("bike_wet_mass_kg", "wheel_power_hp")

#: Helmet, jacket or suit, gloves and boots, added to a stated body weight.
#: Same figure as ``motoquant.models.RiderParams.gear_mass_kg`` (pinned by
#: tests/test_benchmark_conditions.py). An assumption, not a sourced value:
#: no outlet in the corpus states what its tester's gear weighs.
RIDING_GEAR_KG = 5.0

_FT_TO_M = 0.3048


def nhra_altitude_factors(altitude_ft: float) -> tuple[float, float]:
    """``(et_factor, speed_factor)`` of the NHRA altitude table the magazines
    used: multiply a pass run at ``altitude_ft`` by them to get the
    "sea-level" figure.

    The table starts at 1,200 ft (0.9874 / 1.0129) and moves by -0.0013
    (time) and +0.0014 (speed) per 100 ft. Two magazines print points of it:
    Sport Rider gives 0.9770 and 1.0241 for its 2,000 ft track, and Cycle
    World's 9.40 s / 154.22 mph pass at 1,300 ft "equates to 9.269 sec. at
    156.42 mph" (0.9861 / 1.0143). Both lie on this line. Below 1,200 ft
    there is no correction.
    """
    if altitude_ft < 1200.0:
        return (1.0, 1.0)
    steps = (altitude_ft - 1200.0) / 100.0
    return (round(0.9874 - 0.0013 * steps, 4), round(1.0129 + 0.0014 * steps, 4))


@dataclasses.dataclass(frozen=True)
class Conditions:
    """What one benchmark row's source states about its test."""

    key: str
    profile: str | None
    settings: dict
    et_factor: float = 1.0
    speed_factor: float = 1.0

    @property
    def tag(self) -> str:
        """Short name for reports: the profile, or ``row`` for a row that
        only carries its own statements."""
        return self.profile or "row"


def row_key(manufacturer, model, year, test_id=None) -> str:
    """Identity of a benchmark row: ``manufacturer|model|year``, lower-case,
    as the row is written in ``BENCHMARKS``. A second, separately timed test
    of the same bike (``scripts/validation_sweep.SECOND_TESTS``) carries its
    ``test_id`` as a fourth part, so two tests of one model year stay apart."""
    key = f"{(manufacturer or '').lower()}|{(model or '').lower()}|{int(year or 0)}"
    return f"{key}|{test_id}" if test_id else key


_CACHE: dict | None = None


def _validate_settings(settings: dict, where: str) -> None:
    unknown = (
        set(settings) - set(ENVIRONMENT_FIELDS) - set(LOAD_FIELDS) - set(BIKE_FIELDS)
    )
    if unknown:
        raise ValueError(f"{where}: unknown condition(s) {sorted(unknown)}")
    if "rider_mass_kg" in settings and "rider_body_mass_kg" in settings:
        raise ValueError(f"{where}: give the rider's mass with or without gear")


def load_conditions(path: Path | None = None) -> dict[str, Conditions]:
    """``{row_key: Conditions}`` from ``benchmark_conditions.json`` (read
    once; pass ``path`` to read another file without caching)."""
    global _CACHE
    if path is None and _CACHE is not None:
        return _CACHE
    data = json.loads((path or CONDITIONS_PATH).read_text(encoding="utf-8"))
    profiles = data.get("profiles", {})
    out: dict[str, Conditions] = {}
    for row in data.get("rows", []):
        key = row_key(
            row["manufacturer"], row["model"], row["year"], row.get("test_id")
        )
        if key in out:
            raise ValueError(f"{key}: listed twice in the conditions file")
        name = row.get("profile")
        settings: dict = {}
        et_factor = speed_factor = 1.0
        if name is not None:
            if name not in profiles:
                raise ValueError(f"{key}: unknown profile {name!r}")
            prof = profiles[name]
            settings.update(prof.get("set", {}))
            corr = prof.get("published_correction") or {}
            et_factor = float(corr.get("et_factor", 1.0))
            speed_factor = float(corr.get("speed_factor", 1.0))
        settings.update(row.get("set", {}))
        corr = row.get("published_correction")
        if corr is not None:
            et_factor = float(corr.get("et_factor", 1.0))
            speed_factor = float(corr.get("speed_factor", 1.0))
        _validate_settings(settings, key)
        out[key] = Conditions(key, name, settings, et_factor, speed_factor)
    if path is None:
        _CACHE = out
    return out


def conditions_for(manufacturer, model, year) -> Conditions | None:
    """The stated conditions of the benchmark row ``(manufacturer, model,
    year)``, or ``None`` when its source states none."""
    return load_conditions().get(row_key(manufacturer, model, year))


def apply_to_config(cfg, cond: Conditions):
    """Put ``cond`` into a ``BikeConfig`` (in place; returns it).

    The environment is replaced, never mutated: catalog configs share one
    ``EnvironmentParams`` object (the importer hands every bike the
    reference bike's)."""
    s = cond.settings
    # Power first: a dyno figure is matched on the sim's reference day, so
    # the curve is scaled before the test day replaces the environment.
    if "wheel_power_hp" in s:
        scale_to_wheel_power(cfg, float(s["wheel_power_hp"]))
    env = {k: s[k] for k in ENVIRONMENT_FIELDS if k in s}
    if env:
        cfg.environment = dataclasses.replace(cfg.environment, **env)
    chassis = None
    if "bike_wet_mass_kg" in s:
        # The sim carries dry mass + fluids + rider; the scale read the first
        # two together.
        chassis = dataclasses.replace(
            cfg.chassis,
            dry_mass_kg=float(s["bike_wet_mass_kg"]) - cfg.chassis.fluid_mass_kg,
        )
    if "rider_mass_kg" in s:
        chassis = dataclasses.replace(
            chassis or cfg.chassis, rider_mass_kg=float(s["rider_mass_kg"])
        )
    elif "rider_body_mass_kg" in s:
        chassis = dataclasses.replace(
            chassis or cfg.chassis,
            rider_mass_kg=float(s["rider_body_mass_kg"]) + RIDING_GEAR_KG,
        )
    if "fuel_fraction" in s:
        base = chassis or cfg.chassis
        # fluid_mass_kg is everything the bike carries (fuel, oil, coolant);
        # fuel_mass_kg is the full tank. Take out the fuel that is not there,
        # but never more than the fluids hold.
        missing = (1.0 - float(s["fuel_fraction"])) * base.fuel_mass_kg
        chassis = dataclasses.replace(
            base, fluid_mass_kg=max(0.0, base.fluid_mass_kg - missing)
        )
    if chassis is not None:
        cfg.chassis = chassis
    return cfg


def sim_wheel_power_hp(cfg) -> float:
    """Peak power the simulated bike puts through its rear wheel, in hp
    (745.7 W), under ``cfg``'s environment: engine torque less the modelled
    parasitic losses (a wheel-dyno curve already excludes them), times the
    driveline efficiency. This is the quantity a test bike's dyno figure is
    matched to."""
    import numpy as np

    from motoquant.physics import MotoQuantEngine

    eng = MotoQuantEngine(cfg)
    curve = cfg.engine.dyno_curve
    at_wheel = curve is not None and curve.is_at_wheel
    best = 0.0
    for rpm in np.arange(
        cfg.engine.idle_rpm + 500.0, cfg.engine.redline_rpm + 1.0, 100.0
    ):
        omega = rpm * 2.0 * np.pi / 60.0
        torque = eng.engine_torque(float(rpm), 5.0)
        if not at_wheel:
            torque -= eng.parasitic_power_loss(float(rpm)) / omega
        best = max(best, torque * omega * eng.eta_dt / 745.7)
    return float(best)


def scale_to_wheel_power(cfg, wheel_power_hp: float):
    """Scale ``cfg``'s torque curve (in place; returns ``cfg``) until the
    simulated peak wheel power equals ``wheel_power_hp``. The shape of the
    curve, the rev range and the gearing stay the catalog's. Three passes:
    the parasitic losses do not scale with the curve, so one is not exact."""
    import numpy as np

    curve = cfg.engine.dyno_curve
    if curve is None:
        raise ValueError("a measured wheel power needs a torque curve to scale")
    for _ in range(3):
        factor = wheel_power_hp / sim_wheel_power_hp(cfg)
        curve = cfg.engine.dyno_curve
        cfg.engine = dataclasses.replace(
            cfg.engine,
            dyno_curve=dataclasses.replace(
                curve, torque_nm=np.asarray(curve.torque_nm) * factor
            ),
        )
    return cfg


def publish(et_s: float, trap_kmh: float | None, cond: Conditions):
    """``(et, trap)`` as the source would have printed the simulated pass:
    with the correction factors it applied to its own runs."""
    trap = None if trap_kmh is None else trap_kmh * cond.speed_factor
    return et_s * cond.et_factor, trap


def altitude_m(feet: float) -> float:
    """Feet to metres, for the altitudes the sources give in feet."""
    return feet * _FT_TO_M
