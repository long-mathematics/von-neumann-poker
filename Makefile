.DEFAULT_GOAL := check
PYTHON ?= python3
CXX ?= g++
CXXFLAGS ?= -O3 -std=c++17
PAPER_DIR = papers/diophantine-distributions
PAPER = poker_diophantine_distribution
KUHN_DIR = papers/rational-bet-kuhn
KUHN_PAPER = rational-bet-kuhn
IRRATIONAL_KUHN = papers/irrational-bet-kuhn/irrational-bet-kuhn

KUHN_DRAFTS = papers/kuhn-all-bets
KUHN_SOLVERS = research/kuhn

.PHONY: check check-kuhn check-kuhn-lp check-theory check-numerics paper kuhn-drafts figures

check-kuhn:
	$(PYTHON) $(KUHN_SOLVERS)/kuhn.py --test
	$(PYTHON) $(KUHN_SOLVERS)/kuhn_structure.py --test
	$(PYTHON) $(KUHN_SOLVERS)/kuhn_menu.py --test
	$(PYTHON) $(KUHN_SOLVERS)/check_any_menus.py

check-kuhn-lp:
	$(PYTHON) $(KUHN_SOLVERS)/kuhn_menu.py --test-lp
	$(PYTHON) $(KUHN_SOLVERS)/check_any_menus.py --lp

check: check-kuhn
	$(PYTHON) scripts/verify_exact.py
	$(PYTHON) scripts/check_algebraic_bounds.py
	$(PYTHON) research/attrition/check_concessions.py
	$(PYTHON) research/kuhn/check_loss.py
	$(PYTHON) papers/irrational-bet-kuhn/audits/check_eight_cards.py
	$(PYTHON) research/kuhn/check_rational_periods.py
	$(PYTHON) research/kuhn/check_sharp_onsets.py
	$(PYTHON) research/newman/newman_pure_player1.py
	$(PYTHON) research/finite-cutoffs/von_neumann_cutoff.py
	$(PYTHON) research/quadratic-bets/sqrt2_moment.py
	$(PYTHON) research/raises/check_mixed_value.py
	$(PYTHON) research/raises/check_bet2_raise6.py
	$(PYTHON) research/finite-extensions/check_extensions.py
	$(PYTHON) research/three-player/check_exceptional_density.py
	$(PYTHON) research/dependent-hands/verify_polynomial_value.py
	$(PYTHON) research/dependent-hands/verify_polynomial_equilibrium.py

check-theory:
	$(PYTHON) scripts/check_theory_extensions.py
	$(PYTHON) research/kuhn/check_value_interval.py
	$(PYTHON) research/dependent-hands/verify_fgm_all_bets.py

build/quadratic_loss_probe: research/quadratic-bets/quadratic_loss_probe.cpp
	mkdir -p build
	$(CXX) $(CXXFLAGS) $< -o $@

check-numerics: build/quadratic_loss_probe
	./build/quadratic_loss_probe 1000 > build/quadratic_smoke.json
	$(PYTHON) scripts/check_numerical_smoke.py build/quadratic_smoke.json

kuhn-drafts:
	mkdir -p build/paper
	@set -e; for name in kuhn-cutoff kuhn-extensions kuhn-independent-menus; do \
		for pass in 1 2; do \
			pdflatex -halt-on-error -interaction=nonstopmode -output-directory=build/paper $(KUHN_DRAFTS)/$$name.tex; \
		done; \
		cp build/paper/$$name.pdf $(KUHN_DRAFTS)/; \
	done

paper: kuhn-drafts
	mkdir -p build/paper
	tectonic --keep-logs --outdir build/paper $(PAPER_DIR)/$(PAPER).tex
	cp build/paper/$(PAPER).pdf $(PAPER_DIR)/$(PAPER).pdf
	tectonic --keep-logs --outdir build/paper $(KUHN_DIR)/$(KUHN_PAPER).tex
	cp build/paper/$(KUHN_PAPER).pdf $(KUHN_DIR)/$(KUHN_PAPER).pdf
	tectonic --keep-logs --outdir build/paper $(IRRATIONAL_KUHN).tex
	cp build/paper/irrational-bet-kuhn.pdf $(IRRATIONAL_KUHN).pdf

figures:
	$(PYTHON) research/quadratic-bets/plot_oscillation.py --output-dir build/figures
