# NOTES — personal-finance-fundamentals

Decisions, rule sources and conflicts. Unattended run, 2026-12-23.

## Environment

- `dump.txt` (export 2026-12-23T15:39Z) read first, then the public repository was cloned (HEAD 90658fc).
  No earlier files for this book existed, so nothing was resumed.
- The real compiler was run. builds.dotnet.microsoft.com and api.nuget.org are blocked here, so the .NET SDK
  11.0.100 came from conda-forge (SHA-256 checked) and Markdig 1.8.0 and YamlDotNet 18.1.2, the versions pinned in
  `Directory.Packages.props`, were built from their tagged GitHub sources. The unmodified files of
  `tools/ObserverMagazine.ContentProcessor` were compiled against them in a scratch folder outside the repository.
- `dotnet test` was not run: xUnit and bUnit packages are not available without NuGet.
- The GitHub token in the user's preferences was not needed.

## Compiler rules (source wins)

- Book slug `^[a-z0-9]+(?:-[a-z0-9]+)*$`; chapter folders and section files are number, hyphen, slug. Names starting
  with `.` or `_` are hidden, so `_build/` is never compiled. Future-dated or draft books are skipped.
- `book.yml`: title required; author, summary, date, updated, tags, image, draft. `chapter.yml`: title required;
  summary, draft. Unknown keys are ignored silently, so `validate.py` rejects them.
- Front matter ends at the first `\n---`. Block scalars (`explanation: |-`) are accepted by YamlDotNet.
- Question: id is a slug and unique in the section; prompt required; type null, `single` or `multiple`; at least two
  options and one `correct` (YAML bool). `single` with two correct options is an error.
- SyntaxHighlighter: csharp, javascript, typescript, python, sql, bash, json, yaml, html, css. This book uses `python`,
  and `bash` for program output, as the earlier `_build` books do.
- Markdig's advanced extensions also turn on math: `$…$` becomes a math span if the closing `$` is followed by a space or
  punctuation. A `$` directly followed by a digit cannot close a span, so every `$` in this book precedes a digit.
  `validate.py` checks this, and `check_html.py` scans the compiled HTML for math, superscript, subscript and mark tags.

## Style

- Author `terlingua-team`, unquoted ISO date, double-quoted tags, `draft: false`, copied from the recent `_build` books.
- Headings: the prompt's seven, ending in `## Sources`. `The invariant` carries `**Layer: ...**` labels (universal math,
  universal economics, empirical evidence, behavioral trade-off, jurisdiction-specific rule), which `validate.py` checks.

## Pipeline

- `src/NN-chapter/NN-section.md`: compact sources with checks beside each question (format in `common.py`).
- `build.py` emits the section files; `run_all.sh` runs everything; `tick.py` rewrites `progress.md`.
- `check_math.py` evaluates every literal check and then looks for numbers that nothing accounts for. Each number with a
  $, %, decimal point, separator or × must be computed, be an input in the prompt, or be listed as `given`.

## Conflicts and resolutions

1. "Double-quote every string" vs dates and booleans: left unquoted, as the compiler and the prompt both need.
2. Position rule plus the 40% cap: a two-answer question breaks the cap in some slots, so each multiple-answer question
   sits where both hold (5th in s1–9 and s19–28, 6th in s10–18 and s29–32, with seven questions where noted).
   s10, s31 and s32 have seven questions, all others six.
3. "About 15%" for the current-facts block: enforced at 16.5% or less of the section's words.
4. The prompt asks for no concept twice outside chapter 7. Survivorship bias is tested in s18 only, and s27 leaves it out.
5. The prompt's example for `1.07^30` in plain text: formulas with `^` are in code spans, because pairs of `^` in one
   paragraph become superscript. The real compiler run caught three such cases in explanations.
6. Web research was limited to 20 calls. Facts not opened in this run are stated as mechanisms or marked in REPORT.md.
7. Only sources opened or returned by search this session have links. Others are cited by title.

## Dated facts and where they were checked (2026-12-23)

| Fact | Used in | Source |
|---|---|---|
| 2027: 401(k) $25,500, catch-up $8,500, ages 60–63 $11,750, IRA $7,500 + $1,100 | s21 | IRS IR-2026-136 |
| 2026: 401(k) $24,500, catch-up $8,000, IRA $7,500 + $1,100; Roth phase-outs $153,000–$168,000 and $242,000–$252,000 | s20, s21 | IRS IR-2026-136 and the 2026 release |
| 2026 ages 60–63 catch-up $11,250 | s21 | Ascensus and NAPA reports of the IRS notice; the repo's tax book notes |
| HSA 2027 $4,500/$9,000; out-of-pocket caps $8,700/$17,400 | s22, s24 | IRS Rev. Proc. 2026-24 |
| HSA 2026 $4,400/$8,750 | s22 | EY and KPMG tables citing the IRS |
| RMD age 73, or 75 if born 1960 or later; none for Roth IRA and Roth 401(k) owners | s20 | IRS RMD pages; age 75 from secondary summaries of SECURE 2.0 |
| 529-to-Roth: $35,000, 15 years, 5-year rule, yearly IRA limit | s22 | Vanguard, Fidelity, Schwab, Journal of Accountancy (no IRS page opened) |
| FDIC $250,000 per depositor, bank and category; exclusions | s4 | fdic.gov |
| NCUA same cap | s4 | Experian summary (ncua.gov not opened) |
| SIPC $500,000 / $250,000 cash; no cover for market loss | s4, s27 | sipc.org, investor.gov |
| Card rate 22.36%, accounts assessed interest, Q3 2026 | s12 | Federal Reserve G.19, December 7, 2026 |
| SPIVA Mid-Year 2026: 78.69% (1 y), 90.49% (15 y), 92.61% (20 y) | s18 | S&P DJI report, 1a |
| Persistence Year-End 2025: 4.5% vs 6.25% by chance | s18 | S&P DJI report |
| I bond 5.51% composite, 1.40% fixed, 2.04% semiannual inflation | s10 | Several news reports of the Treasury announcement; formula from TreasuryDirect, result recomputed |
| I bond $10,000 yearly limit | s10 | treasurydirect.gov |
| Direct Loans 6.52% for undergraduates, 2026–27 | s14 | Federal Student Aid GENERAL-26-33; rate from college aid pages |
| Social Security: 70% at 62, 124% at 70, FRA 67; 2027 COLA 3.6% | s32 | ssa.gov |
| ACA out-of-pocket maximum 2027: $12,000/$24,000 | s24 | healthcare.gov |
| 2025 fraud losses: $15.9 bn, $7.9 bn investment, $2.1 bn social media | s27 | FTC Data Spotlight; totals from reports of FTC testimony |
| Morningstar 4.1% for 2027; 3.3% in 2021 | s30 | morningstar.com |
| Trinity Study: 4%, half stocks, 30 years, 95% | s30 | Pfau (2015) summary; the 1998 paper was not opened |
