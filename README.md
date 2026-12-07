# Print Price Bench

A 3D print pricing calculator. It prices a product or a custom order from what it really costs: filament, electricity,
printer wear, failed prints, your time, CAD design and test prints, hardware, packaging, shipping, monthly shop overhead
and selling fees (Etsy, eBay, Shopify, Facebook Marketplace, TikTok Shop, Square, PayPal, cash). Drop in a sliced
`.gcode.3mf` or `.gcode` to fill in print time, grams per filament, parts per plate and the printer.

Everything runs on your own device. Jobs and shop settings are saved in that browser or program only, and sliced files
are read locally, never uploaded. To use the same printers, filament prices and saved jobs on another device, use
**Shop settings → Move to another device**: export to a file (or copy as text) and import it on the other one.

## Get it

- **Use it in a browser, or install it (phone, tablet, computer):** https://jarvisakf.github.io/print-price-bench/
  - Android, Chrome or Edge: press **Install app** at the top of the page, or Install from the browser menu.
  - iPhone or iPad: open it in Safari, tap **Share**, then **Add to Home Screen**.
  - Once installed it works offline and updates itself when a new version is published.
- **Windows program:** download from [Releases](https://github.com/JarvisAKF/print-price-bench/releases/latest).
  `Print-Price-Bench-Setup-x.y.z.exe` installs it with a Start menu and desktop shortcut; the `-portable.exe` runs
  without installing. The program isn't code-signed, so Windows SmartScreen may say the publisher is unknown: choose
  **More info**, then **Run anyway**.

## Slicer files it reads

- `.gcode.3mf` from OrcaSlicer, QIDI Studio, Flash Studio and Bambu Studio.
- `.gcode` from those, PrusaSlicer (text G-code, not `.bgcode`) and Cura.

A job on several plates is priced as one set: in the slicer press **Slice all**, then **Export all sliced file**, and
drop that one `.gcode.3mf`. Or drop several `.gcode` files at once. Print time, grams and parts are added up, and plate
setup time counts once per plate. A multi-plate import is priced **per set** and sold as **one order**, like a kit; switch
to "Price per part" or "Each set is its own sale" under The job if the pieces sell on their own. The plate picker can
still price a single plate on its own.

## Quick estimate from a model

Drop an `.stl` or an unsliced `.3mf` to price a job before slicing it. The model's volume and surface give the plastic
for your walls, infill and supports, and the time comes from each printer's average flow, which is learned from the
sliced files you import for that printer (5 mm³/s until then). Expect it to be off by 20–30%; slice for real numbers.

## Printer list

Shop settings has a list of 49 printers from Bambu Lab, QIDI, Elegoo, Creality, Prusa, Anycubic, Flashforge, Sovol and
Snapmaker to add from, and a sliced file for one of them offers to add it. Prices are typical US street prices in late
2026 without a multi-material unit; power is an average while printing, from maker figures and published measurements
where there are any and estimates otherwise. Put in what you paid and, ideally, what a plug-in meter reads.

## Export file

**Shop settings → Move to another device → Export to file** writes `print-price-bench-YYYY-MM-DD.json`:
`{ "app": "print-price-bench", "format": 1, "exportedAt", "settings", "jobs" }`. `jobs` is there when
**Include saved jobs** is ticked; each job is `{ "name", "savedAt", "summary", "job" }`, where `job` is every input
and `summary` is what the page showed when the job was saved. A job saved under a name that already exists replaces it.

| Summary field | What it is |
| --- | --- |
| `price`, `breakEven` | Per part or per set (`unit`), the price you used and the break-even |
| `qty`, `unit`, `sets` | Parts, `part` or `set`, and how many of that unit the price is for |
| `channel`, `channelId`, `mode` | Sales channel name and id, `product` or `custom` |
| `total` | What the customer pays: price × `sets` + `shipping`, the same total as the customer quote |
| `shipping` | Shipping charged to the customer |
| `cost`, `fees`, `profit`, `margin` | Full cost, selling fees, profit and margin (0–1) for the whole job |
| `costs` | The full cost split as on the cost sheet: `material`, `power`, `wear`, `failed`, `labor`, `design`, `parts`, `packaging`, `label`, `overhead` |
| `printer`, `plates`, `grams`, `printHours`, `handsOnMin` | Printer name, plates, filament grams, print hours and your hands-on minutes for the whole job |

Money is rounded to the cent and a value the page shows as "–" is `null`. Jobs saved before 1.6.0 have only `price`,
`qty`, `unit`, `sets`, `channel` and `mode`; open and save one again to add the rest. Older versions import a 1.6.0
export and keep the extra fields.

## Defaults

Fee rates, filament prices, printer power and wear figures are starting points from late-2026 sources and are all
editable under Shop settings. Printer power draw for the QIDI Plus 4 and Flashforge Creator 5 Pro is estimated; measure
your own with a plug-in power meter.

## Making a new version

1. Edit `src/page.html` (the page itself; also published as a claude.ai artifact).
2. Bump `version` in `package.json`.
3. Run `python3 tools/make_web.py` to rebuild `docs/` (the web app and its offline cache version).
   `python3 tools/make_icons.py` redraws the icons if they change.
4. Commit and push. GitHub Pages serves `docs/` from `main`.
5. For the Windows program, run **Windows program** from the Actions tab with **Make a release** ticked. It builds
   the installer and portable .exe and publishes them as release `vX.Y.Z` (`.github/workflows/windows.yml`).

`npm install` then `npm start` runs the desktop program locally.

## Third-party code

[JSZip](https://github.com/Stuk/jszip) 3.10.1 (MIT or GPLv3), bundled as `docs/jszip.min.js`; see
`docs/JSZIP-LICENSE.md`.
