# IMBH and stellar-BH interactions: captured or ejected? (ADS search, Dec 2026)

Every bibcode below was checked in ADS. Numbers come from the abstract or full text (arXiv) unless marked (?).

## Q1. Merger/capture vs ejection of stellar BHs
- **2014MNRAS.444...29L, Leigh 2014.** NBODY6, IMBH = 1% of Mcl (207–833 Msun), 10 Msun BHs. The heaviest BH pairs with the IMBH within about 100 Myr. The IMBH–BH binary then ejects all the other BHs, taking a few 100 Myr (32k) to several Gyr (128k). **Caveat: there is no GW emission in these runs, so mergers cannot happen.**
- **2016ApJ...832..192H, Haster 2016.** PN2.5 N-body: 12 models, IMBH 50–200 Msun, 10 Msun BHs (1% of cluster mass), 32k–64k stars, about 100 Myr. Every model forms an IMBH–BH binary within 20 Myr, but **only 1 of 12 models had an IMBH–BH merger**. Once the binary forms, all BH ejections come from it, and 3 of 5 companion swaps ejected the old companion.
- **2013A&A...557A.135K, Konstantinidis 2013.** 500 Msun IMBH, 62 BHs, vesc ≈ 17 km/s. 4 of the 10 heaviest BHs were ejected before the first IMRI at 48 Myr. **The recoil from that IMRI ejected the IMBH.**
- **2021A&A...652A..54A, Arca Sedda 2021.** PN N-body of IMBH–BH–BH encounters, IMBH 1e2–1e5 Msun. **The merger (IMRI) outcome is 20–32% of systems on average (5–50% overall), and it rises with IMBH mass.** Otherwise one BH is ejected or the triple stays bound.
- **2016ApJ...819...70M, MacLeod 2016.** 75–150 Msun IMBH over 6–10 Gyr. Companions are swapped about every 2.5–5×10^-7 yr; inspiral rate is about 1e-9/yr. In late epochs the BH supply has been used up by "mergers or ejections".
- **2020MNRAS.498.4287H, Hong 2020.** MOCCA survey. In clusters with initial central density above 1e7 Msun/pc^3 (where fast IMBH growth happens), **in-cluster mergers, mostly into the IMBH, are the main BH sink; only about 1/3 of BHs escape**. Caveat: MOCCA's IMBH prescription assumes 100% mass gain and no recoil.
- **2023MNRAS.526..429A, Arca Sedda 2023 (DRAGON-II).** IMBHs of 100–380 Msun with 20–40 Msun BHs. **All IMBHs are ejected, even with recoil switched off**, by Newtonian scattering (mostly together with a BH companion).
- **2022ApJ...940..131G, González Prieto 2022.** CMC, IMBHs of 120–500 Msun. All are ejected within about 500 Myr; GW recoil causes 64% of the ejections and dynamical kicks the rest.
- **2026A&A...706A.354K, Khan 2026.** N-body, 1 Msun stars + 10 Msun BHs (same setup as ours), but with an IMBH *binary* in an NSC. BHs take energy from the binary and pass it to the stars, then sink back to the centre.

## Q2. Growth efficiency and merger rates
- **2025ApJ...988...15L, Lee 2025.** Nbody6++GPU, IMBH 300–5000 Msun. **IMRI rate Γ ≈ 0.06 Myr⁻¹ (σ_hm/6 km/s)^2.72 (M/1e3 Msun)^0.15**, i.e. 0.06–0.2 per Myr. That is about 6–20 mergers per 100 Myr, or roughly 60–200 Msun if the BHs are 10 Msun. Recoil is not applied.
- **2025ApJ...990L..69G, González Prieto 2025.** CMC ω Cen. **This is essentially our "always captured" assumption.** Seeds of 500 and 5000 Msun grow to about 5×10^4 Msun in 12 Gyr. Most of the mass comes from BH inspirals (mean BH mass 31 Msun, rate (4–8)×10^-8/yr). The authors say themselves that **they neglect IMBH–BH binaries ejecting BHs ("could reduce IMBH growth", citing Leigh 2014)** and do not separate plunges from inspirals.
- **2021A&A...652A..54A, Arca Sedda 2021.** Semi-analytic merger chains with p_mer = 15–30% per interaction. A 100 Msun seed grows by only 20–50% before recoil ejects it; seeds above 300–500 Msun can reach 1e3 Msun or more.
- **2004ApJ...613.1143B, Baumgardt 2004b.** N-body, 1000 Msun IMBH. "Most stellar-mass BHs >5 Msun are lost from the clusters within a few Gyr through mutual encounters in the cusp around the IMBH."
- **2016ApJ...832..192H, Haster 2016.** About 0.1 IMBH–BH mergers per cluster in the first 100 Myr; 0.1–3 per Gyr if the IMBH is retained.

## Q3. GW recoil
- Fit formulae: **2007ApJ...659L...5C (Campanelli 2007)**, **2007PhRvL..98i1101G (González 2007)**, **2012PhRvD..85h4015L (Lousto 2012)**. Kick v ∝ η² ≈ q² for small q = m/M.
- My own Monte Carlo with the Campanelli/Lousto fit and isotropic spins χ ~ U[0,1] (not taken from a paper):

  | q = m/M | median kick | 90th percentile | IMBH spin 0 (median) | P(kick > 20 / 50 km/s) |
  |---|---|---|---|---|
  | 1/10 | 96 km/s | 229 km/s | 62 km/s | 1.0 / 0.98 |
  | 1/30 | 15 km/s | 35 km/s | – | 0.34 / 0.01 |
  | 1/50 | 6 km/s | 13 km/s | – | 0.005 / 0 |
  | 1/100 | 1.6 km/s | – | – | 0 |

  This matches Haster's ≈60 km/s for q = 0.1 and Konstantinidis's kick distribution peaking at about 25 km/s.
- **2008ApJ...686..829H, Holley-Bockelmann 2008.** IMBHs below about 1000 Msun are hard to keep. If BHs above 50 Msun are present, a 1000 Msun IMBH is ejected with probability above 30%.
- **2021A&A...652A..54A, Arca Sedda 2021.** An IMBH below 200 Msun is always ejected by a merger with a BH of 10 Msun or more. At 1e3 Msun, retention is 75–99%, but it drops below 50% if the BH is heavier than 40 Msun. At 1e4 Msun or more, kicks are below 1 km/s and the IMBH is always retained.
- **2024Sci...384.1488F, Fujii 2024.** IMBHs above 1e3 Msun are retained despite recoil.
- **2019MNRAS.486.5008A, Antonini 2019.** Growth from stellar BHs through near-equal-mass hierarchical mergers needs vesc ≳ 300 km/s.
- **2021ApJ...918L..31M, Mahapatra 2021.** Kicks inferred from GWTC-2 events; not specific to IMBHs.
- **Threshold:** recoil stops mattering for **M/m ≳ 30–50**, or roughly **M ≳ 500 Msun for 10 Msun BHs** (≳ 1500 Msun for 30–40 Msun BHs).

## Q4. FP/Monte Carlo vs N-body loss-cone rates
- **2004ApJ...613.1133B, Baumgardt 2004a.** N-body tidal disruption rate agrees with FP/Monte Carlo within a factor of 2.
- **2012ApJ...750...31U, Umbreit 2012.** Monte Carlo and N-body agree on cluster structure. Disruption counts differ, probably because the IMBH wanders in N-body; the effect on the final IMBH mass is negligible in realistic models.
- **2011PhRvD..84d4024M, Merritt 2011.** In PN N-body runs (SMBH case), relativistic precession, the "Schwarzschild barrier", strongly cuts compact-object capture rates compared with standard FP.
- **2011MNRAS.418.1308B, Brockamp 2011.** N-body disruption rate scales as N^0.83 (SMBH case).
- **No paper found that directly compares FP/Monte Carlo and N-body capture rates of stellar BHs by an IMBH when IMBH–BH binaries form.** The closest is to compare Lee 2025's Γ_IMRI with our capture flux.

## Implications for our loss-cone FP model
1. **Split the loss-cone flux of BHs** into a captured fraction f_cap and an ejected fraction 1 − f_cap. Ejected BHs leave the cluster and inject energy of order the cluster binding energy per ejection (a "BH-burning"-like source).
   - The literature supports **f_cap ≈ 0.2–0.35 for M/m ≈ 10–100** (Arca Sedda 2021; Haster 2016 is even lower).
   - f_cap plausibly **rises to about 0.5–0.7 for M ≳ 1e4 Msun in dense cores** (Hong 2020; Arca Sedda's IMRI probability grows with M). This high-mass value is uncertain and not measured directly.
   - Leigh 2014 (f_cap ≈ 0) is a lower bound only, because it has no GW emission.
2. **Recoil:** apply an IMBH retention probability P_ret(q, vesc) per capture.
   - For a 1e2 Msun seed with 10 Msun BHs, the first capture ejects the IMBH unless vesc ≳ 100–200 km/s.
   - Above about 500 Msun (M/m ≳ 50) it can be ignored.
3. **Dynamical ejection of the IMBH itself** (DRAGON-II, González Prieto 2022) matters only for M/m ≲ 10. That is irrelevant for our seeds of 1e2 Msun or more if BHs are 10 Msun, but it matters for 30–40 Msun BHs.
4. **Benchmark:** compare our capture rate with Lee 2025's Γ ≈ 0.06–0.2 Myr⁻¹ and with González Prieto 2025's (4–8)×10^-8 yr⁻¹. If our rate is well above these, that is consistent with the "all captured" over-estimate.

(?) Flags: the f_cap values are per-encounter fractions from Arca Sedda's isolated three-body runs, so they are not exactly a per-BH lifetime fraction. Haster's statistics are small-number.

## Addendum (21/12/2026): is binary heating negligible near an IMBH?
- 1980ApJ...239..685M Marchant & Shapiro 1980 (MC): even a relatively small central BH halts core collapse; quasi-static post-collapse state.
- 2004ApJ...613.1133B Baumgardt+2004a (N-body, equal mass, M_BH = 0.2-10% M_cl): consumption of tightly bound stars + repopulation makes cluster expand, "reversing core collapse without the need for dynamically active binaries"; rho ~ r^-1.75.
- 2004ApJ...613.1143B Baumgardt+2004b (multimass, M_BH=1e3, N<=131k): energy generation in the cusp -> strong expansion; less mass segregation; most stellar BHs (>5 Msun) lost within few Gyr via mutual encounters in the IMBH cusp.
- 2007PASJ...59L..11H Heggie+2007: r_c/r_h ∝ (M_bh/M)^(3/4) for relaxed systems; IMBH sets the core (equal-mass).
- 2007MNRAS.374..857T Trenti+2007 (N-body, primordial binaries, M_BH~1% M_cl): IMBH disrupts binaries faster, large core.
- 2008ApJ...686..303G Gill+2008: IMBH quenches mass segregation (N-body with binaries).
- 2014MNRAS.444...29L Leigh+2014: IMBH ejects/disrupts stellar BH binaries; BH binaries unlikely to coexist with IMBH >~1e3 Msun.
- CAVEAT: all these have M_IMBH/M_cl >~ 1e-3-1e-2 and/or M_IMBH comparable to or larger than the stellar-BH subsystem. Our seeds (1e3 in 1e6-1e7 Msun, BH subsystem 5e4-5e5 Msun) have M_IMBH/M_BHsub ~ 1e-3-2e-2: regime not directly tested. No paper found that shows binary heating negligible for M_IMBH << M_BH,sub.
