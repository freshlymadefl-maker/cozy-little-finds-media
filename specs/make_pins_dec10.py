"""Dec 10 2026 daily pins: ShopMy Little Luxuries, Target stocking stuffers, Walmart last-minute gifts.
Reuses make() from make_pins_dec6.py. Run from repo root."""
import pathlib, sys
sys.path.insert(0, "specs")
from make_pins_dec6 import make, CRAN, DARK

PINE = (38, 74, 56)
pathlib.Path("posts/pins-dec10").mkdir(parents=True, exist_ok=True)
make("posts/pins-dec10/smy-luxuries.jpg",
     imgs=["src/smy/lux6.jpg", "src/smy/lux4.jpg", "src/smy/lux3.jpg", "src/smy/lux8.jpg"],
     hook=["gifts she'd never", "buy herself.", "that's the point."], box=CRAN,
     foot=["the other little luxuries are linked"])
make("posts/pins-dec10/target-stocking.jpg",
     imgs=["src/target/dec1/burts.jpg", "src/target/dec1/treehut.jpg",
           "src/target/dec1/socks.jpg", "src/target/dec1/scrunch.jpg"],
     hook=["stocking stuffers", "she'll actually use", "(not another candle)"], box=CRAN,
     foot=["the rest are on my Target page"])
make("posts/pins-dec10/walmart-lastminute.jpg",
     imgs=["src/wmp/dec10/lego-flowers.jpg", "src/wmp/dec10/owala.png",
           "src/wmp/dec10/muk.jpg", "src/wmp/dec10/yankee.jpg"],
     hook=["15 days left.", "these still look", "very planned."], box=DARK,
     foot=["the rest of the list is linked"])
