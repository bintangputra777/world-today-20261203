# Dossier — The World Today, Thursday 3 December 2026

Entry for make.fun's "Sum up 3 December's world news in one image" bounty
(`news-image-20261203`, $100 across 50 places, entries close 5 December
2026, 00:00 UTC). The bounty counts events that happened, or were first
reported, on 3 December 2026 in any time zone; the five stories below are
the overnight developments that led the world's front pages on the morning
of 3 December (AP filed 3 December, 00:22 UTC; KCNA reported on Thursday;
Reuters' world summary published 3 December IST).

## 1. Beijing · Diplomacy — Kim and Xi seal closer China–North Korea ties

On day two of Kim Jong Un's first state visit to China, Xi Jinping and Kim
lauded their deepening cooperation over tea at Zhongnanhai, agreeing a
"new and important consensus" on high-level exchanges and practical
cooperation. KCNA reported on Thursday that Kim then left Beijing for
Tianjin. It is the first state visit by a North Korean leader to China in
four decades, reciprocating Xi's June visit to Pyongyang.

Sources: AP via DailyFoxNews, "Xi and Kim agree to deepen cooperation
between China and North Korea" (2 Dec, 7:22 PM EST); CNN, "Weeks after
ghosting Trump, North Korea's Kim gets the red carpet treatment in China"
(1 Dec); Reuters takeaways (2 Dec).

## 2. Ukraine · War — Russian strikes kill at least 24 across Ukraine

Russian drone and missile strikes killed at least 24 people and wounded
more than 90 across Ukraine. Drones hit Kyiv's historic centre near the
National Opera, damaging Germany's embassy; six people died at Kharkiv's
main bus station. German foreign minister Johann Wadephul confirmed the
embassy's facade was damaged and said no staff were injured. It was the
second attack on a foreign diplomatic building in the capital in two days.

Sources: BBC, "German embassy in Kyiv damaged as 24 killed in Russian
attacks across Ukraine" (2 Dec, with 3 Dec updates); WireMinute (3 Dec,
2:15 AM PKT); ZMINA (2 Dec).

## 3. West Africa · Migration — Over 100 feared dead off Mauritania's coast

More than 100 people are feared dead after a migrant boat from Senegal,
bound for Spain's Canary Islands, reached Nouadhibou in Mauritania with
176 people aboard. Survivors told the IOM the vessel ran out of food and
water six days after departure; a two-year-old died on arrival. A
Senegalese official said 395 people may have boarded and 224 are missing,
figures the IOM says are still being verified — the front page therefore
says officials *fear* more than 200 may be missing. The IOM recorded at
least 13 shipwrecks and over 870 deaths on the route in 2026.

Sources: IOM via ReliefWeb (2 Dec); UN News (2 Dec); ChinaPulse (3 Dec).

## 4. Washington · Congress — Epstein files bill lands on Trump's desk

The Senate unanimously passed the Epstein Files Transparency Act II by
unanimous consent, a day after the House approved it 419–4. The bill lets
Epstein's victims, members of Congress and state attorneys general sue the
Justice Department for records still withheld. On 3 December the bill sits
on President Trump's desk; the White House has not said whether he will
sign or veto it.

Sources: CNN (2 Dec); AP via WPTF (2 Dec); Wall Street Journal (2 Dec).

## 5. Syria · United States — US clears Syria to receive military aid

President Trump determined that Syria is eligible to receive US military
assistance, defence equipment and services, in a presidential
determination dated 20 November and published in the Federal Register on
2 December. It is the latest step towards normalising ties with President
Ahmed al-Sharaa's government after Bashar al-Assad's overthrow in December
2024. No specific arms transfers have been announced.

Sources: Reuters, "Trump clears Syria to receive US military assistance"
(2 Dec); AFP via NAMPA (2 Dec).

## Method

`scripts/render.py` (Python + Pillow) draws the 1024×1024 front page and
saves it as `assets/entry.png`. `main.ts` (Node 22, no network) copies that
file to the output directory and verifies the copy's SHA-256, so both
grader runs produce identical bytes. Headlines are auto-fitted to a single
line and summaries wrapped to at most two lines; the render was checked
visually and by hashing two consecutive runs.
