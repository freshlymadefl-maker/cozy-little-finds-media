"""Dec 9 2026 daily pin: ShopMy Cozy Night In (tease 4). Reuses make() from make_pins_dec6.py. Run from repo root."""
import pathlib, sys
sys.path.insert(0, "specs")
from make_pins_dec6 import make, CRAN

pathlib.Path("posts/pins-dec9").mkdir(parents=True, exist_ok=True)
make("posts/pins-dec9/smy-nightin.jpg",
     imgs=["src/smy/nit2.jpg", "src/smy/nit3.jpg", "src/smy/nit4.jpg", "src/smy/nit6.jpg"],
     hook=["gifts for the girl", "whose favorite plans", "are cancelled ones"], box=CRAN,
     foot=["the rest of her night in is linked"])
