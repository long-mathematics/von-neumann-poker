# Finite deck extensions

| Game | Result and scope |
|---|---|
| Fixed bet with several suits | All-deck tests for separate pure optimality and losses. For any fixed rational bet, including $b<1$, joint pure existence is eventually periodic with the source's modulus. [Suited-deck proof](suited-decks.md) |
| Simultaneous bids on discrete independent hands | For every finite bid menu and hand count, all good strategies are reconstructed from a finite polyhedral set of aggregate bid totals. The three-bid implementation returns its polygons, segments and isolated points. [Proof](bid-menus.md#simultaneous-bids-all-good-strategies) · [Exact three-bid construction](bid_catalogue.py) |
| Arbitrary rational opening bets without raises | A Presburger formula gives an effective eventual period for pure-equilibrium existence. A positive-value nine-card equilibrium occurs outside the source's sufficient classes for the menu $\{1,16\}$. [Proof and witness](bid-menus.md#alternating-opening-bets-no-raises) |
| Several openings with optional raises | An explicit sharp criterion gives zero value and an all-check equilibrium at each deck size. The general positive-value problem remains open. [Zero-value region](bid-menus.md#opening-menus-with-optional-raises-the-zero-value-region) |
| One raise with pot-sized stakes | Rational certificates and integer dynamic programming determine both players' separate pure optimality on every deck of 2–140 cards. Exactly 62 admit both; the 77 unrestricted exclusions are certified. [Finite exclusions](../raises/finite-exclusions.md) |
| Three players | The equal-caller von Neumann density exists for every positive real bet. Its value is a phase-subgroup integral, with a determinant formula at every transcendental bet. An explicit algebraic bet has density $0.20449\ldots$ where the ambient formula gives $0.08651\ldots$. The separate three-player Kuhn game has a previously identified small-pot threshold. [Density proof and Kuhn branch](../three-player/all-bet-density.md) |

Run the [finite extension checks](check_extensions.py) with Python 3.10 or later. They use exact rational arithmetic to compare suited-deck pure values with exhaustive physical-card strategies, verify the nine-card extra deck, and test the simultaneous-bid catalogues against direct hand-by-hand payoffs.
