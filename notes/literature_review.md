# Literature: gas bursts + TDEs + stellar-BH captures in the growth of high-z black holes

Compiled 18 Dec 2026 with SciX/ADS. All 54 arXiv IDs below were checked on SciX.
BibTeX for all of them: `literature_review.bib`.

Overlap marks are judged on the **phenomenon**, regardless of method:
**[strong]** = studies essentially the same phenomenon · **[partial]** = shares a key ingredient · **[context]** = background, observables or constraints.

---

## 1. Reference papers (Kritos & Silk) and their precursors

| arXiv | paper | what it does | overlap |
|---|---|---|---|
| 2510.21709 | Kritos & Silk 2026, ApJ 1004, 226 | Semi-analytic two-mass NSC (stars + stellar BHs), IMBH seed 1e3 Msun, growth by TDEs (50% accreted), stellar-BH captures and imposed episodic Bondi/Eddington gas. Dense NSC (n~1e8 pc^-3) → ~1e7 Msun in a few 10 Myr, ~80% of the mass from stars, gas only +30%. Predicts TDE and capture rates at z=4–6 from LRD abundances. Some numbers inconsistent between tables and text. | [strong] |
| 2602.15929 | Kritos & Silk 2026, ApJL 1000, L21 | Static DF snapshots at five epochs; EMRI rates and LISA SNRs; gas "bursty super-Eddington" only qualitative; loss-cone captures ~25% of growth. Main-sequence TDE rate ~5e3 Gpc^-3 yr^-1 at z=4–6. | [strong] |
| 2404.11676 | Kritos, Berti & Silk 2024, MNRAS | Runaway BH mergers + Eddington-limited accretion in gas-rich NSCs; high-z EMRIs as signature. | [partial] |
| 2212.06845 | Kritos, Berti & Silk 2023, PRD | IMBH formation almost inevitable above NSC density ~1e8 Msun/pc^3. | [context] |
| 2412.15334 | Kritos et al. 2025, ApJ | Same channel in cosmological merger trees; TDE/EMRI rates, GW background. | [partial] |

## 2. Gas accretion and stellar feeding together, with the stellar rates following the growing BH

| arXiv | paper | what it does | overlap |
|---|---|---|---|
| 2510.10821 | Zhang & Amaro Seoane 2026, ApJ | 2D (E,J) Monte Carlo Fokker-Planck (GNC). Multi-mass segregation including stellar BHs, adiabatic response to BH growth, spinning-BH loss cone. TDE/EMRI/plunge rates over 12 Gyr. **When the Salpeter time is shorter than the relaxation time, fast BH growth halts cusp expansion and TDE/EMRI rates rise.** Gas only internal (TDE debris + stellar mass loss), seed 1e4, Milky-Way-type NSCs, no external/episodic accretion, no high z. | [strong] closest prior work |
| 2501.05016 | Zhang & Amaro Seoane 2025, ApJ | The GNC method paper: self-consistent NSC evolution, adiabatic response via radial action. | [partial] |
| 2211.02376 | Lee, Kim & Oh 2023, ApJ | AMR galaxy sim with an NSC; Eddington-capped Bondi + sub-grid TDE accretion recomputed with M_BH. Seeds 1e3 → 1e6–1e7 Msun in 200 Myr, **10–1000x more than gas alone**; TDEs ≥50% of accretion while M_BH < 1e5. Stellar profile imposed (no dynamical response). | [strong] |
| 2606.10000 | Chung et al. 2026, ApJ | Hybrid hydro + direct N-body: runaway collisions → IMBH, then Bondi + resolved TDEs for ~10 Myr (TDEs 23–34% of growth); 100 Myr extrapolation with constant TDE rate, incl. 3x Eddington phase. | [partial] only self-consistent gas+stars+dynamics model, but short |
| 2610.12398 | Zhou et al. 2026 (ACORN I) | Cosmological sim with cluster-based seeding; Bondi (≤2 Eddington) + TDE rate formula recomputed with M_BH and evolving cluster. TDEs dominate below ~1e4 Msun, gas above ~1e5. No stellar-BH captures, cusp imposed. | [partial] |
| 2609.12619 | Wang Z. et al. 2026 | Semi-analytic heavy-seed growth: Eddington gas + disk-induced TDEs from a rate table vs (M_BH, M_NSC); JWST comparison (GN-z11, UHZ1, GHZ9, CAPERS-LRD-z9, QSO1). | [partial] |
| 2609.03701 | Wang M. et al. 2026, ApJ | Direct N-body: an accretion disk captures stars → disk-induced TDEs ~1e-3 Msun/yr, above Eddington for M < 1e5. Growth curve post-processed. | [partial] different mechanism |
| 2612.23485 | Shi 2026 | Steady-state loss cone with gas friction from a TDE-debris envelope: feeding boosted 3–5x, super-Eddington below 1e4 Msun; LRD analogy. No external gas. | [partial] |
| 2608.28947 | Guillochon & Loeb 2026 | Self-sustaining TDE engine in post-starburst nuclei (debris compresses clouds → cusp → more TDEs); needs a BH above a threshold mass. Low z, steady state. | [partial] conceptual analogue of "burst triggers runaway" |

## 3. Seed growth by stars alone in dense clusters (no external gas)

| arXiv | paper | what it does | overlap |
|---|---|---|---|
| 1606.01909 | Stone, Küpper & Ostriker 2017, MNRAS | Runaway tidal captures above a critical NSC density, then TDE growth; "first e-fold" bottleneck; growth turns sub-exponential once the core is eaten. | [partial] |
| 1701.00415 | Alexander & Bar-Or 2017, Nat. Astron. | Universal minimal mass for present-day central BHs from TDE growth; sub-exponential (power-law) tidal growth. | [context] |
| 1810.01985 | Sakurai et al. 2019, MNRAS | N-body first star clusters: TDE rate ∝ M^2; IMBHs stall at ~700–2500 Msun. | [partial] |
| 2211.13320 | Rizzuto et al. 2023, MNRAS | Post-Newtonian N-body: IMBH growth through tidal captures and TDEs. | [partial] |
| 2507.06316 | González Prieto et al. 2025, ApJL | CMC Monte Carlo, omega Cen: 500 → 4.7e4 Msun in 12 Gyr, **dominated by stellar-BH captures** through mass segregation; TDEs negligible; binaries boost TDEs 10x. | [partial] same dominant channel as our small-seed runs |
| 2609.31083 | Cho et al. 2026 | N-body NSCs with partial-mass TDE accretion: feeding peaks early then drops (loss-cone depletion); argues against sustained runaway without refilling. | [partial] key counter-argument |
| 2509.02664 | Pacucci, Hernquist & Fujii 2025, ApJ | Dense LRDs → runaway collisions → VMS ~1e4 Msun in ~1 Myr; leftover core sustains high TDE rates (1D FP for the core). | [partial] |
| 2501.03309 | Bellovary 2025, ApJL | LRDs as TDEs (~1e-4/yr) onto ~1e3 Msun seeds in runaway-collapsing clusters. | [partial] |
| 2503.21879 | Rantala & Naab 2025, MNRAS | Collisional formation and GW-driven mergers of IMBH seeds in assembling clusters. | [context] |

## 4. Time-dependent Fokker-Planck TDE/EMRI rates (methods)

| arXiv | paper | what it does |
|---|---|---|
| 1709.04467 | Vasiliev 2017, ApJ | PhaseFlow. |
| 2205.06277 | Broggi et al. 2022, MNRAS | Two-population time-dependent FP: TDE rates decline, EMRI/plunge rates peak then decay; peaks ≪ 1 Gyr for light BHs in dense nuclei. |
| 2312.11887 | Tang et al. 2024, ApJ | TDE rates for 1e3–1e5 Msun IMBHs in globular clusters (1D FP). |
| 1507.08287 | Aharon et al. 2016, ApJ | TDE history from FP evolution of NSCs. |

## 5. Episodic / super-Eddington growth and JWST constraints

| arXiv | paper | key point |
|---|---|---|
| 2412.14248 | Trinca et al. 2026, MNRAS | Short super-Eddington bursts (0.5–3 Myr), duty cycle ~1–4%, explain overmassive BHs; most BHs dormant. Ignores stellar feeding. |
| 2508.21114 | Zana et al. 2026, A&A | Short low-duty-cycle super-Eddington episodes viable even from light seeds. |
| 2503.05537 | Inayoshi 2025, ApJL | LRDs = first accretion episodes of new seeds; recurring episodes reproduce abundance evolution. |
| 2409.18208 | Pizzati et al. 2025, MNRAS | Clustering/abundance → duty-cycle constraints (contradictory with single-object evidence). |
| 2308.12331 | Pacucci et al. 2023, ApJL | z=4–7 BHs 10–100x above local M_BH–M*. |
| 2508.21748 | Juodžbalis et al. 2026, Nature | First dynamical mass in an LRD (Abell2744-QSO1, z=7.04): ~5e7 Msun, consistent with virial. |
| 2503.16595 | Rusakov et al. 2026, Nature | Electron-scattering broadening → LRD masses up to ~2 dex lower (1e5–1e7). |
| 2306.05448 | Matthee et al. 2024, ApJ | LRD number densities at z~5 (used by Kritos & Silk). |
| 2404.03576 | Kocevski et al. 2025, ApJ | 341 LRDs at z~2–11. |
| 2401.09981 | Kokorev et al. 2024, ApJ | Photometric LRD census at 4<z<9. |

## 6. Observables: TDEs at high z, EMRIs/IMRIs for LISA, ET and deci-Hz

| arXiv | paper | key point |
|---|---|---|
| 2602.04947 | Karmen et al. 2026, ApJ | Semi-empirical TDE rate vs z; yields for LSST (~1.4–2.7e4/yr), Roman HLTDS (~30–70/yr), JWST. Excludes M_BH < 1e5. Useful to turn per-nucleus rates into survey yields. |
| 2606.04740 | Kar Chowdhury et al. 2026, ApJ | FIRE-2: TDE rate per galaxy peaks ~4e-4/yr at z≈2.5. |
| 2504.13248 | Karmen et al. 2025, ApJ | JWST high-z TDE candidate (HZTDE-1, z_phot ≈ 5). |
| 2511.02178 | Graham et al. 2026, Nat. Astron. | Extremely luminous flare at z=2.55 (TDE of a massive star in an AGN disk). |
| 2610.08964 | Gómez Gómez et al. 2026 | LISA EMRIs inside LRD gas models; per-nucleus inspiral rate is a free input and the main uncertainty (5 dex). Needs exactly the rates our models would give. |
| 1703.09722 | Babak et al. 2017, PRD | LISA EMRI rates; best at 1e5–1e6 Msun, horizon z~4 (10 Msun CO). |
| 2007.14403 | Bonetti & Sesana 2020, PRD | EMRI GW background. |
| 2406.19443 | Rom et al. 2024, ApJ | Strong segregation → more EMRIs relative to plunges. |
| 2603.17072 | Speri et al. 2026, PRD | IMRI/EMRI science potential; IMRIs reach z~1–3. |
| 2007.13746 | Arca Sedda et al. 2021, A&A | IMRI rates in clusters for ET (1–600/yr) and DECIGO. |
| 2503.12263 | Abac et al. 2026, JCAP | Science of the Einstein Telescope (IMBH–BH below ~1e3 Msun to z~4). |
| 2512.06094 | Singh et al. 2026, A&A | LISA and LGWA rates for light-seed IMBH mergers. |
| 2612.00175 | Askar 2026 | Imposed exponential gas growth + IMBH delivery → LISA IMBH mergers and heavy IMRIs; no stellar dynamics. |
| 1907.03312 | Sari & Fragione 2019, ApJ | Main-sequence EMRI vs TDE ratio ∝ (r_t/r_s)^2. |

## 7. Seed formation context

| arXiv | paper | key point |
|---|---|---|
| 2603.26872 | Williams et al. 2026, ApJ | Analytic collision framework for high-z dense clusters, NSCs and LRDs; VMS needs ρ_h ≳ 1e5 Msun/pc^3. |
| 2508.14260 | Vergara et al. 2026, A&A | Seeds of 1e3–1e5 Msun from runaway collisions in low-Z dense clusters. |
| 2604.22924 | Rantala 2026 | N-body: stellar BHs embedded in supermassive stars in assembling clusters (LRD analogues). |

---

## What is open (as of Dec 2026)

1. **Imposed episodic / super-Eddington gas histories with observational duty cycles**, coupled to a dynamically responding cluster, and what happens *after* a burst (decay or sustained growth).
2. **Stellar-BH capture rates (IMRI/EMRI/plunge) driven by gas growth**, and their predictions for **ET / deci-Hz** (absent everywhere) and LISA (only fixed-rate assumptions).
3. **TDE rate vs z from growing light seeds (M < 1e5 Msun)** for LSST / Roman.
4. **Runaway triggered by core collapse of the stellar-BH subsystem** and its critical density (needs binary heating → N-body or Monte Carlo check).
5. **Light seeds (1e2–1e3 Msun) in dense high-z nuclei** followed with a dynamical cusp response over 0.1–1 Gyr.
