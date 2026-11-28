# The World Today — Friday, 27 November 2026

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/Wahyupurnomoaji21/news-image-20261127-v1/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/Wahyupurnomoaji21/news-image-20261127-v1/reward.svg)](https://make.fun/bounty/news-image-20261127)

Entry for the [make.fun](https://make.fun/bounty/news-image-20261127) competition
**news-image-20261127** — *Sum up 27 November's world news in one image* ($100, top 50).

## About

A photorealistic front page of the broadsheet **"The World Today"**, dated
**Friday, 27 November 2026**, summing up the day's world news in
**30 stories across 7 regions**. Four photo scenes carry the biggest stories
— the Strait of Hormuz tanker crisis, Russia's 155-drone night attack on
Ukraine, the Gaza strikes, and the Cairo fuel-tanker fire — and a
"The Day in Brief" column covers the rest, from the EU budget deadlock and
the Congo Ebola outbreak to New Zealand's tied parliament and the markets
(Brent $97.71, gold $3,565, Shanghai +3.74%).

Every label on the page is rendered programmatically in sharp type; no text
comes from an image generator. Every fact is from the day's verified
reporting — no hype, no speculation presented as fact.

## Stories covered (30)

- **Strait of Hormuz** — Iran keeps the strait shut; 17 tankers hit this
  month; the US disables a second ship trying to break the Iran port blockade.
- **Ukraine** — Russia fires 155 drones overnight; 110 shot down, 1 killed
  in Zaporizhzhia; Kyiv offers a Black Sea ceasefire; 9 children return
  from occupied areas.
- **Gaza** — Israeli strikes kill 10 on Thursday, 4 more on Friday.
- **Cairo** — Fuel tanker fire on the Giza Ring Road: 31 killed, 21 injured.
- **Europe** — EU budget talks fail after 12+ hours in Brussels; NATO —
  Trump softens the joint statement, shares it with Rutte.
- **Ebola** — Congo passes 12,000 cases, 5,904 dead, the second-largest
  outbreak ever.
- **Aramco** — Houthi strike on the Jazan refinery kills 1.
- **Karachi** — Building collapse kills 7; 14 missing.
- **New Zealand** — Parliament tied 65–65; the Opportunity Party holds
  the balance.
- **Mecca Pact** — Erdogan approves the Turkey–Pakistan–Saudi defence pact.
- **Kenya** — Cult leader Paul Mackenzie convicted over 123 deaths.
- **South Sudan** — Kiir lifts the emergency in 4 states before the
  February vote.
- **Taiwan** — Local elections test parties before the 2028 race.
- **Cyber** — US Air Force probes a breach of its Cloud One platform.
- **Hunger** — UN warns 16 hunger hotspots are worsening.
- **Spain** — Conservatives lead polls before Sunday's by-election.
- **USA** — Thanksgiving storm cuts power to hundreds of thousands.
- **India** — India nears a trade deal with the United States.
- **Venezuela** — The law banning the opposition is repealed.
- **Mexico** — Mexico protests the US hotline on cartels.
- **Estonia** — Air-threat warning; NATO jets scrambled.
- **Markets** — Brent $97.71, gold $3,565, Shanghai +3.74%, Wall Street's
  best week in over a year, Black Friday.

## How it works

`main.ts` copies the image in `assets/entry.png` byte-for-byte to
`$MAKEFUN_OUTPUT_DIR/entry.png`. The program draws nothing — the image is a
single composed front page (JPEG bytes, kept under the name `entry.png` as
the rules allow). The page was composed at build time by
`tools/compose.py` from four photorealistic scenes plus sharp
programmatically rendered text. The four raw scene files are build
intermediates and are not shipped in this repository; the finished
front page in `assets/entry.png` is the complete deliverable.

Run it with:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
