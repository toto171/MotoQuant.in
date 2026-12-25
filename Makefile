# MotoQuant — developer entry point.
#
# The one interface every contributor (human or AI) should use. It encodes the
# same commands CI runs, so "green locally" ≈ "green in CI". Run `make` (or
# `make help`) to see everything.
#
# Design rule: every target here must also be what CI does, and vice-versa —
# they must not drift. If you add a CI step, add a make target and reference it.

PY ?= python3
PYTEST ?= $(PY) -m pytest
FAST_TESTS := tests/test_validation.py tests/test_scraper.py \
              tests/test_two_stroke.py tests/test_compatibility.py \
              tests/test_submodel_kaizen.py tests/test_category_dispatch.py \
              tests/test_docs_truth_2026_11.py tests/test_intake_review.py \
              tests/test_benchmark_review.py tests/test_benchmark_sources.py \
              tests/test_wheel_dyno_power.py tests/test_launch_clutch_heat.py \
              tests/test_benchmark_conditions.py tests/test_sport_rider_tables.py \
              tests/test_measured_kerb_weights.py tests/test_power_units.py tests/test_drag_order.py tests/test_engine_geometry.py \
              tests/test_physics_invariants.py tests/test_regression_snapshot.py tests/test_audit_gates_2026_12_22.py \
              tests/test_surrogate_numpy_artifact.py tests/test_fresh_build_reproduces_catalog.py

.DEFAULT_GOAL := help

.PHONY: help
help: ## Show this help
	@echo "MotoQuant — make targets:"
	@grep -hE '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-14s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "Before opening a PR:  make check"
	@echo "State of the world:   make health"

# ── Setup ──────────────────────────────────────────────────────────────────
.PHONY: install
install: ## Install the package (editable) with its runtime + dev dependencies
	$(PY) -m pip install -e ".[dev]"

.PHONY: db
DEV_DB ?= /tmp/motoquant-dev.db

db: ## Fresh STARTER dev DB at $(DEV_DB): 3 reference bikes + tires/parts/venues (the tracked motoquant.db is the full catalog)
	rm -f $(DEV_DB)
	$(PY) -m motoquant.run --db $(DEV_DB) db init
	$(PY) -m motoquant.run --db $(DEV_DB) db seed
	@echo "Dev DB at $(DEV_DB) -- use it with MOTOQUANT_DB=$(DEV_DB)"
	@echo "It holds the three reference bikes only; add the curated catalog with:"
	@echo "  $(PY) -m motoquant.run --db $(DEV_DB) import --known-bikes"

.PHONY: lock
lock: ## Regenerate requirements-api.lock (clean-venv resolve of requirements-api.txt)
	rm -rf /tmp/mq-lockenv
	$(PY) -m venv /tmp/mq-lockenv
	/tmp/mq-lockenv/bin/pip install -q --upgrade pip
	/tmp/mq-lockenv/bin/pip install -q -r requirements-api.txt
	@{ echo "# requirements-api.lock -- fully-pinned transitive closure of requirements-api.txt"; \
	   echo "# Regenerate with: make lock   (clean venv resolve + pip freeze; python 3.11 / linux)"; \
	   echo "# The Docker image installs THIS file so two builds of the same commit are identical."; \
	   echo "# Generated: $$(date +%Y-%m-%d) against requirements-api.txt"; \
	   /tmp/mq-lockenv/bin/pip freeze --exclude-editable | grep -v '^pip=='; } > requirements-api.lock
	rm -rf /tmp/mq-lockenv
	@echo "requirements-api.lock regenerated ($$(grep -c '==' requirements-api.lock) pins)"

# ── Quality gates (mirror CI) ──────────────────────────────────────────────
.PHONY: lint
lint: ## Ruff lint
	ruff check motoquant/ tests/ scripts/

.PHONY: format
format: ## Ruff auto-format (writes changes)
	ruff format .

.PHONY: fmt-check
fmt-check: ## Ruff format check (no writes) — what CI enforces
	ruff format --check .

.PHONY: baselines
baselines: ## Assert the K5/R1/Hayabusa reference baselines are bit-identical
	$(PY) scripts/check_baselines.py

.PHONY: accuracy
accuracy: ## Re-measure sim-vs-published accuracy (overall + per class) and fail on a regression or an unrecorded change (~10 s with `make native`)
	$(PY) scripts/accuracy_tracker.py check

.PHONY: accuracy-update
accuracy-update: ## Record a deliberate accuracy change: make accuracy-update NOTE="what changed" [ALLOW_REGRESSION="why"]
	$(PY) scripts/accuracy_tracker.py update --note "$(NOTE)" $(if $(ALLOW_REGRESSION),--allow-regression "$(ALLOW_REGRESSION)",)

.PHONY: accuracy-history
accuracy-history: ## Print the recorded accuracy trend (CLASS=other for one class)
	$(PY) scripts/accuracy_tracker.py history $(if $(CLASS),--class "$(CLASS)",)

.PHONY: intake-review
intake-review: ## Automated intake review of the curated catalog vs its baseline (no sims, ~1 s)
	$(PY) scripts/check_intake_review.py

.PHONY: benchmark-review
benchmark-review: ## Automated review of the benchmark rows vs scripts/benchmark_holds.json (~1 s; the engine-family outliers add ~5 s and need `make native`)
	$(PY) scripts/check_benchmark_review.py

.PHONY: benchmark-market
benchmark-market: ## Market / model-year gate: each measured test against the catalog row it is scored on, vs its baseline (~1 s)
	$(PY) scripts/check_benchmark_market.py

.PHONY: engine-ratings
engine-ratings: ## Catalog rating gate: power/torque/rpm consistency, maker-document band, same-engine rpm, overlapping rows, vs its baseline (~2 s)
	$(PY) scripts/check_engine_ratings.py

.PHONY: rated-power
rated-power: ## Rated-power gate: every catalog row's hp is its maker's sourced kW x 1.341 or listed unsourced; per-class residual (~2 s)
	$(PY) scripts/check_rated_power.py

.PHONY: engine-layouts
engine-layouts: ## Catalog layout gate: cylinder_config vs maker documents (scripts/engine_layouts.json), model name and same-engine rows, vs its baseline (~2 s)
	$(PY) scripts/check_engine_layouts.py

.PHONY: audit
audit: ## Check headline stats (bike/part/tire counts) are in sync sitewide
	$(PY) scripts/audit_headline_stats.py --fail-on-drift
	$(PY) web/scripts/gen_bike_ids.py --check

# ── Rebuilding the catalog and its caches ─────────────────────────────────
# The catalog's bike configs and part physics values are rebuilt from the
# curated specs and seeds by a fixed chain of idempotent scripts
# (tests/test_fresh_build_reproduces_catalog.py builds one from scratch and
# compares). Prices, the tyre catalogue and its fitments, archetypes and
# provenance history have no other source than the tracked file.
# RESEED_DB defaults to the tracked file; point it at a copy to try a change
# first (make reseed RESEED_DB=/tmp/mq.db).
RESEED_DB ?= motoquant.db
RESEED_CHAIN := patch_2026_12_15_market_splits patch_2026_12_16_duplicate_rows patch_2026_12_16_r15_v3_band \
  patch_2026_12_16_supra_gtr_split reseed_configs_from_specs \
  patch_2026_07_06_reference_configs patch_2026_07_06_catalog_integrity \
  patch_2026_07_06_tire_dedup patch_2026_07_13_scrape_data \
  patch_2026_08_08_fitment_integrity patch_2026_08_08_quickshifter_overrides \
  patch_2026_10_23_drop_monetization patch_2026_10_24_parts_data \
  patch_2026_10_24_config_sync patch_2026_11_05_reference_rows \
  patch_2026_11_10_catalog_fixes patch_2026_11_10_epoch \
  patch_2026_11_10_remove_accounts patch_2026_12_01_new_models \
  patch_2026_12_01_remove_phantoms patch_2026_12_15_mod_physics \
  patch_2026_12_15_maker_dyno \
  patch_2026_12_15_maker_fitment \
  patch_2026_12_15_map_devices \
  patch_2026_12_15_drop_in_filters \
  patch_2026_12_15_exhaust_class \
  patch_2026_12_15_stroke_fitment \
  patch_2026_12_15_full_systems \
  patch_2026_12_15_value_sources \
  patch_2026_12_15_chain_efficiency \
  patch_2026_12_15_batteries \
  patch_2026_12_15_nitrous_ramp \
  patch_2026_12_15_cbr250rr_split \
  patch_2026_12_15_named_fitment \
  patch_2026_12_15_engine_geometry \
  patch_2026_12_15_y15zr_rear_tyre \
  patch_2026_12_15_chamber_bound \
  patch_2026_12_15_supra_gtr_tyres \
  patch_2026_12_15_filter_types \
  patch_2026_12_15_remove_phantoms \
  patch_2026_12_15_remove_phantom_parts \
  patch_2026_12_15_exhaust_identity \
  patch_2026_12_15_printed_weights \
  patch_2026_12_15_chamber_makers \
  patch_2026_12_15_mt15_indonesia \
  patch_2026_12_15_two_stroke_renames \
  patch_2026_12_15_universal_exhausts \
  patch_2026_12_15_sc_project_fitment \
  patch_2026_12_15_small_twin_exhausts \
  patch_2026_12_16_maker_lines \
  patch_2026_12_16_engine_layouts \
  patch_2026_12_16_layout_proxies \
  patch_2026_12_16_small_single_exhausts \
  patch_2026_12_16_red_baron_phantom \
  patch_2026_12_16_indian_phantom_exhausts \
  patch_2026_12_16_unverified_parts \
  patch_2026_12_24_sourced_values \
  patch_2026_12_24_catalog_labels \
  patch_2026_12_25_product_names \
  patch_2026_12_26_gap_rows

.PHONY: reseed
reseed: ## Rebuild the catalog's bike configs from the specs, then run every data patch in order
	@for s in $(RESEED_CHAIN); do \
	  echo "== $$s"; MOTOQUANT_DB=$(abspath $(RESEED_DB)) $(PY) scripts/$$s.py || exit 1; \
	done

.PHONY: regen
regen: ## Regenerate everything that caches the physics: regression snapshot, stock leaderboard, browser surrogate export
	MOTOQUANT_DB=$(abspath motoquant.db) $(PY) scripts/generate_regression_snapshot.py
	MOTOQUANT_DB=$(abspath motoquant.db) $(PY) scripts/gen_stock_leaderboard.py
	$(PY) scripts/gen_surrogate_web.py

.PHONY: surrogate-web
surrogate-web: ## Regenerate the in-browser surrogate assets (run after ANY reseed/retune/surrogate regen)
	$(PY) scripts/gen_surrogate_web.py
	$(PYTEST) tests/test_surrogate_web_export.py -q

.PHONY: health
health: ## Fast state-of-the-world dashboard (baselines, lint, catalog, secrets)
	$(PY) scripts/health_check.py

# ── Tests ──────────────────────────────────────────────────────────────────
.PHONY: test
test: ## Full pytest suite (~25 min; what a PR must pass — serial, matches CI)
	$(PYTEST) tests/ -q

.PHONY: test-fast
test-fast: ## Focused fast subset (~3 min) — run this while iterating
	$(PYTEST) $(FAST_TESTS) -q

.PHONY: test-slow
test-slow: ## Slow integration tests (full physics on parts, recommendations)
	MOTOQUANT_SLOW_TESTS=1 $(PYTEST) tests/test_recommendations.py -q

# ── The pre-PR gate ────────────────────────────────────────────────────────
.PHONY: check
check: lint fmt-check baselines intake-review benchmark-review benchmark-market engine-ratings engine-layouts rated-power test-fast ## Fast pre-PR gate (lint+fmt+baselines+every catalog gate CI runs+fast tests; accuracy too when the Rust core is built)
	@if $(PY) -c "import sys; from motoquant import engine_select as e; sys.exit(0 if e.native_active() else 1)" 2>/dev/null; then \
	  $(MAKE) --no-print-directory accuracy; \
	else \
	  echo "accuracy gate skipped: the Rust core is not built (make native; CI runs it in accuracy.yml)"; \
	fi
	@echo ""
	@echo "✓ Fast gate passed. Run 'make test' for the full suite before opening a PR."

# ── Run the product ────────────────────────────────────────────────────────
.PHONY: api
api: ## Run the FastAPI backend locally on :8000
	uvicorn motoquant.api:app --reload --port 8000

.PHONY: web-install
web-install: ## Install the Next.js frontend deps
	cd web && npm install

.PHONY: web-dev
web-dev: ## Run the Next.js frontend against a local API on :8000
	cd web && NEXT_PUBLIC_API_URL=http://localhost:8000 npm run dev

.PHONY: web-build
web-build: ## Production build of the frontend (what Vercel runs)
	cd web && npm run build

# ── Housekeeping ───────────────────────────────────────────────────────────
.PHONY: clean
clean: ## Remove Python caches and build artefacts
	find . -type d -name __pycache__ -prune -exec rm -rf {} + 2>/dev/null || true
	rm -rf .pytest_cache .ruff_cache *.egg-info build dist coverage.xml

# ── Rust physics core (optional accelerator; Python stays the reference) ───
# docs/RUST_CORE.md. `native` builds the PyO3 extension (motoquant_core) and
# installs it into the current interpreter; `native-test` is the cargo +
# pytest gate and FAILS (never skips) when the extension is missing, built
# for another schema, or built from different Rust sources than this checkout
# (MOTOQUANT_REQUIRE_NATIVE=1); `native-parity` is the full Python-vs-Rust
# bit-parity sweep (every catalog bike fixed + adaptive + top speed, plus the
# stress variants — ~1,870 cases); `native-parity-quick` is the CI-sized
# slice; `wasm` rebuilds the committed browser engine + fixtures and proves
# parity under node.
RUST_DIR := rust
NODE ?= node

.PHONY: native
native: ## Build + install the Rust physics core (PyO3 abi3 wheel via maturin)
	@$(PY) -m maturin --version >/dev/null 2>&1 || $(PY) -m pip install "maturin>=1.5,<2"
	rm -rf $(RUST_DIR)/target/wheels
	cd $(RUST_DIR) && $(PY) -m maturin build --release --locked -m motoquant-core/Cargo.toml -o target/wheels
	$(PY) -m pip install --force-reinstall --no-deps $(RUST_DIR)/target/wheels/motoquant_core-*.whl
	$(PY) -c "from motoquant import native; print(native.native_info())"

.PHONY: native-test
native-test: ## Rust unit + fixture tests (cargo) and the pytest native gate (fails if the build is missing/stale)
	cd $(RUST_DIR) && cargo test -p motoquant-core --release --locked
	MOTOQUANT_REQUIRE_NATIVE=1 $(PYTEST) tests/test_native_engine.py tests/test_engine_select.py -q

.PHONY: native-parity
native-parity: ## FULL Python-vs-Rust parity sweep (every catalog bike × fixed/adaptive/top speed + stress) + bench
	$(PY) scripts/check_native_parity.py

.PHONY: native-parity-quick
native-parity-quick: ## CI-sized parity slice (refs + 40-bike sample + 1/6 of the stress set)
	$(PY) scripts/check_native_parity.py --quick --no-bench

.PHONY: wasm
wasm: ## Rebuild web/public/engine/*.wasm + fixtures, then prove parity under node
	$(PY) scripts/gen_engine_web.py --build
	$(NODE) web/scripts/engine-parity.mjs
