# One Seat Short in Wellington, a Record Day in Shanghai, and a Ship Stopped in the Gulf — Forty-Two Stories from Friday 27 November 2026

[![Competition](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/c/news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/sandytaztaz-hue/news-image-20261127-r4/rank.svg)](https://make.fun/c/news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/sandytaztaz-hue/news-image-20261127-r4/reward.svg)](https://make.fun/c/news-image-20261127)

An entry for the [make.fun competition "Sum up 27 November's world news in one image"](https://make.fun/c/news-image-20261127): a single-page newspaper broadsheet that sums up the whole world's news from one day — Friday 27 November 2026 — in 42 stories across 7 regions.

## The page

- **Three hero stories:** the New Zealand coalition falls one seat short in the final count (65 of 130, 66 needed); Asian stocks surge as Beijing pledges support (CSI 300 +4%, chip index a record +17.6%, Kospi 4,915.68); the US disables the Pacific Archer in the Gulf of Oman.
- **Ten medium stories:** the DWP cyber incident, the €556bn German budget, the Mombasa cult verdict (123 deaths), Quebec's Bill 21, the Gaza strike, the Zircon-armed submarine Perm, Kyiv's Black Sea ceasefire offer, Mexico's DEA protest, Uganda's mRNA Ebola trial, and Marc Márquez's retirement.
- **Also on Friday 27 November:** 29 one-line stories, from the US Air Force Cloud One breach to the Qatar Grand Prix practice.
- **The Day in Numbers, Where It Happened** (a world map with numbered pins for all 13 drawn stories), a timeline of the day, and a **Date Check** strip naming the stories left out because they broke on an earlier day.

Every story on the page happened or was first reported on Friday 27 November 2026 (UTC). Stories that broke on Thursday 26 November or earlier are named in the Date Check strip instead: the Kuwait drone strike that killed two Italians, the US Thanksgiving storm blackouts, the EU budget summit ending with no deal, the diesel tanker capsizing off Ibiza, Guinea-Bissau delaying its vote to 2028, the Cairo tanker fire (31 dead, Wednesday 25 November), Depardieu sent to trial, and Estonia shutting its Russia crossings (15 November). The one exception is a story whose event was Thursday but whose first public announcement was Friday — the Pacific Archer disabling, announced by CENTCOM on Friday.

Each drawn story carries a status pill — OFFICIAL, REPORTED, ON RECORD, CLAIM, or ONGOING — defined in the footer. All scenes are drawn illustrations, not photographs.

## Stories by region

42 stories in 7 regions: Europe 15, Americas 11, Africa 5, Asia 4, Middle East 3, Oceania 3, World 1.

## How it is built

`main.py` is a single Python program using only the Python standard library — no third-party libraries at all. It draws the whole broadsheet (text, charts, scenes, map) with a hand-rolled rasteriser and embedded vector font outlines, and writes a PNG.

```sh
python3 main.py
```

The image is written to the directory named by `MAKEFUN_OUTPUT_DIR` when that variable is set, and to a folder named `output` otherwise. The program works when its own folder is read-only and never deletes the output directory itself — it only clears the files inside it. It needs no network access and no fonts installed: the letterforms it draws are embedded in the program itself.

## Licence

MIT — see [LICENSE](LICENSE).
