# Hollowmere Curios

A cozy low-poly fantasy shopkeeping game for mobile browsers, built with three.js.

Aunt Wren left you her curio shop at the crossroads, and a standing debt to the Merchants' Guild. Adventurers come in, take things off your shelves and bring them to the counter.

## How to play

- **Price tags.** Each night, set a tag for every item type. A customer pays a tag that's within their budget, haggles over one a little above it, and puts the item back if it's far above. The Shelves tab keeps notes of recent reactions so you can learn the right price.
- **Haggling.** Your tag is your opening ask. Every counter-offer is below what the customer will really pay, but:
  - each customer has a hidden mood (eager, steady, tight-fisted, proud) that sets their budget, patience and how fast they give ground. You get a tell, which is honest most of the time;
  - a counter-offer only stands for a few seconds. Stall and it gets worse and you lose patience;
  - raising your price above your last ask or your own tag costs double patience.
- **Sellers.** Goblin peddlers and adventurers back from dungeons sell you goods cheaply.
- **Upkeep and tithe.** Rent and candles are due every night and rise slowly. Every seventh night the Guild collects a tithe that grows each week. Three nights in debt and the Guild takes the shop.
- **Events.** Festivals, storms, loot-laden parties and noble retinues change who comes in. Thieves sometimes strike at night; a shop cat helps.
- **Reputation.** Tap the stars to see what each level unlocks and what moves it.
- **Rumors.** Tavern gossip moves tomorrow's demand more than tonight's wholesale prices, and effects fade over several days.
- **Win** the Guild Charter at 2,000 gold.

Progress saves in the browser's local storage each night.

## Play

**https://gabrielrega.github.io/hollowmere-curios/** (GitHub Pages, served from `main`).

## Working on it

- `src/hollowmere-curios.html` is the game's source: one self-contained page, also published as a claude.ai artifact.
- `python3 tools/build.py` turns it into the hosted `index.html`, adding the page skeleton, icon and link-preview tags.
- Commit both files and push to `main`; Pages redeploys within a minute or two.

three.js r128 loads from cdnjs and the fonts from Google Fonts, and the shortcut icon comes from `icons/` through `manifest.webmanifest`. The PNGs there are rendered from `icons/icon.svg`.

## License

Source-available, not open source: see [LICENSE.md](LICENSE.md). You may read, play, change and share it for noncommercial purposes. Selling it or using it commercially needs a separate license, and using it to train or improve AI models, or in datasets for that, is not allowed. The terms are the PolyForm Noncommercial License 1.0.0 plus that AI condition. three.js and the fonts keep their own licenses.
