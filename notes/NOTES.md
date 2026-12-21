# Appunti di progetto: crescita di BH ad alto z con gas + TDE + catture (PhaseFlow)

Ultimo aggiornamento: 18 dicembre 2026. Raccoglie i punti salienti della discussione.
Bibliografia completa e verificata: `literature_review.md` / `literature_review.bib`.

---

## 1. Codice

**Repository:** `~/phaseflow_gas` → https://github.com/ebortolas/phaseflow_gas_accretion.
Agama è incluso come submodule, fissato al commit `c507fc3` (7 dic 2024), la versione da cui partono le modifiche.
La documentazione d'uso è in `README.md` (inglese).

**Cosa aggiunge a PhaseFlow:** accrescimento di gas imposto sul BH centrale.

Parametri (sezione `[PhaseFlow]`):
- `MdotGasAcc`: Ṁ costante, crescita lineare;
- `MdotGasOverMbh`: Ṁ/M costante, crescita esponenziale a f_Edd fisso;
- `timeTotalCycleGasAcc`, `fractionGasAccTime`: duty cycle (ogni ciclo inizia acceso);
- `timeEndGasAcc`: spegnimento definitivo;
- `epsMbh`: Mbh cambia al massimo di questa frazione per step mentre il gas è acceso, e gli step finiscono esattamente alle accensioni e agli spegnimenti.

Bilancio energetico: nuove colonne del log `Egas` (= Σ ΔM_gas·Φ★(0)) e `Mgas`. La quantità conservata è `Etot − Esource − Esink − Egas`.
⚠️ Nel log `Mbh` ora è l'**8ª colonna**.

**`mdot_edd.py`:** converte f_Edd in `MdotGasOverMbh`. Convenzione: Ṁ_BH = (1−ε) f_Edd L_Edd/(εc²) con ε = 0.1.
- `--no-radiative-loss` dà invece Ṁ_BH = f_Edd·L_Edd/(εc²).
- Si è deciso di **lasciare il default così com'è**.
- Unità: M☉, pc, G = 1, quindi l'unità di tempo è 14.91 Myr e c = 4.571e6.

**Profili con nucleo piatto e BH centrale.**
- Con `initBH=true` (default) PhaseFlow azzera la parte di f(E) che risulterebbe negativa. Entro il raggio d'influenza ne risulta la cuspide isotropa più piatta possibile, **ρ ∝ r^(−1/2)**; fuori il profilo è quello richiesto e le masse totali coincidono. Verificato su un EFF da 1e6 M☉, r_½ = 0.5 pc, seed 1e3 M☉: ρ/ρ_EFF = 1.06 a 0.01 pc, 1.7 a 1e-3 pc, 45 a 1e-6 pc.
- Con `initBH=false` (DF senza BH, poi BH adiabatico) il programma si interrompe con "f(h) is nowhere positive". Il passaggio adiabatico in sé funziona (pendenza interna circa −1.43), il crash avviene dopo. Un tentativo di correzione non ha funzionato ed è stato rimosso: il codice è tornato all'originale.
- **Soluzione pratica:** trattare il centro con due casi limite, (a) `initBH=true` (cuspide minima, γ = 0.5) e (b) un profilo da file ρ = ρ_EFF·(1 + r_infl/r)^(3/2), cioè la cuspide adiabatica di Young (1980), fisicamente più motivata.

---

## 2. Letteratura: cosa c'è e cosa è aperto

**Kritos & Silk 2025** (ApJ, arXiv:2510.21709): modello semi-analitico a due masse; gas a episodi imposti (Bondi/Eddington), TDE (50% accresciuto), catture di BH stellari.
- Nell'NSC denso: circa 1e7 M☉ in qualche decina di Myr, circa 80% dalle stelle, il gas aggiunge circa il 30%.
- Nel modello baseline, con gli afflussi di gas il "duty cycle" dei TDE cresce più in fretta; nell'NSC denso non cambia.
- L'unico effetto adiabatico che considerano è l'espansione quando il gas viene espulso. Non isolano l'effetto "catalizzatore".
- Nel paper ci sono alcune incongruenze numeriche tra tabelle e testo.

**Kritos & Silk 2026** (ApJL, arXiv:2602.15929): istantanee statiche, EMRI per LISA, gas solo qualitativo.

**Lavori più vicini a noi:**
- Zhang & Amaro-Seoane 2025–26: Fokker–Planck Monte Carlo 2D; una crescita rapida contrae la cuspide e i tassi di TDE/EMRI risalgono; il gas però è solo interno.
- Lee+ 2023: gas + TDE nello stesso modello, ma profilo stellare imposto.
- Chung+ 2026: idro + N-body, solo circa 10 Myr.
- Zhou+ 2026 (ACORN): simulazione cosmologica con formula analitica per i TDE.
- Wang M./Z.+ 2026, Shi 2026: catture di stelle da parte di disco o inviluppo di gas.
- González Prieto+ 2025 (ω Cen, CMC): crescita dominata dalle catture di BH stellari.

**Aperto:**
1. storie di gas episodiche con duty cycle osservativo, accoppiate a un ammasso che risponde dinamicamente;
2. tassi di IMRI/EMRI/plunge guidati dalla crescita, con previsioni per ET e rivelatori deci-Hz (assenti ovunque) e per LISA;
3. tassi di TDE in funzione di z per seed sotto 1e5 M☉ (LSST/Roman);
4. runaway innescato dal collasso del sottosistema di BH stellari;
5. seed da 1e2–1e3 M☉ in nuclei densi ad alto z.

**Criterio di novità concordato:** conta il **fenomeno**, non il metodo. Gli N-body sono considerati più affidabili di un Fokker–Planck.

---

## 3. Vincoli osservativi e teorici sull'accrescimento

**Duty cycle:**
- circa 1%: Sun+ 2026 (fase BH*/LRD di circa 10 Myr), Matthee+ 2025;
- 1–4% con burst super-Eddington di 0.5–3 Myr: Trinca+ 2026.

**f_Edd** (nella nostra convenzione f = 10 corrisponde a Ṁ ≈ 90 L_Edd/c²):
- f = 3–10 è **plausibile**: dischi simulati in RMHD con Ṁ = 100–500 L_Edd/c² (Jiang+, Sądowski+), Lupi+ 2024;
- f = 100 è **ottimistico**: richiede condizioni quasi iper-Eddington (Inayoshi+ 2016), e il feedback lo rende difficile (Massonneau+ 2023, Smith+ 2018).
- Le osservazioni JWST danno λ = L/L_Edd ≈ 0.1–0.5, ma λ satura nei dischi super-Eddington e non esclude Ṁ alti.

**Con i duty cycle osservati, f_Edd ≈ 1 non fa crescere nulla** in 100 Myr. Servono f_Edd ≳ 10.

---

## 4. Risultati dei run (in `~/phaseflow_runs`)

**Modello di base dei run:**
- 95% stelle da 1 M☉ e 5% BH stellari da 10 M☉, senza segregazione iniziale;
- raggio di cattura delle stelle = raggio mareale (∝ M^(1/3)), con il 50% della stella accresciuto;
- raggio di cattura dei BH stellari = 8GM/c² (∝ M);
- lnΛ = 12, perdite per onde gravitazionali attive;
- **niente riscaldamento da binarie, niente collisioni, seed fisso al centro.**

**Risultati principali:**
1. **Seed da 1e5 M☉:** il burst non innesca un runaway. I tassi di TDE sono limitati dal rilassamento e dipendono poco da M_BH; dopo il burst calano.
2. **Seed da 1e2–1e3 M☉ in un ammasso moderato** (1e7 M☉, a = 1 pc): durante il burst i TDE aumentano di 100–200 volte e le catture di circa 20 volte; le stelle arrivano a circa il 40% della massa finale. **Nessun runaway auto-sostenuto**: dopo il burst i tassi calano, ma restano 10–100 volte sopra il caso senza gas.
3. **Confronto con Kritos & Silk** (`ks_compare.py`, stessi profili a legge di potenza spezzata):
   - dense: noi 5.5e6 contro circa 1e7 a 100 Myr. Il nostro runaway a circa 34 Myr nasce dal collasso del sottosistema di BH stellari, **probabilmente sovrastimato senza riscaldamento da binarie**;
   - baseline: noi 0.6–1.9e4 contro 3e5 a 10 Gyr. Il loro ammasso si contrae (R₁ da 1 a 0.1 pc), probabilmente in modo non fisico.
   - I tassi iniziali coincidono entro un fattore 2.
4. **Profili con r_½ = 1 pc e 1e7 M☉, seed 300 M☉, episodi da 10 Myr a f_Edd = 10** (`profile_study.py`, `steep_study.py`):
   - **un singolo burst non produce un runaway con nessun profilo.** Il nutrimento stellare scala come Ṁ★ ∝ M^α con α ≲ 1, quindi non c'è una soglia oltre cui le stelle accelerano.
   - Nei profili con cuspide (γ ≈ 1–1.75) ogni M☉ di gas fa arrivare **2–7 M☉ in più dalle stelle** ("catalizzatore"); l'effetto è massimo per γ ≈ 1–1.75 e cala per cuspidi più ripide.
   - **"Staffetta" con episodi ripetuti** (10 Myr ogni 100 Myr): la massa finale è **×5–36** rispetto al solo gas, perché la massa stellare accumulata tra un episodio e l'altro viene moltiplicata dal gas. Le stelle contribuiscono direttamente solo il 5–20%.
   - Per γ ≥ 2.25 c'è un **transitorio iniziale non fisico**: lo svuotamento del loss cone porta il seed da 300 a 1e4–1e5 M☉ nel primo Myr.
   - **Ospiti realistici:** NSC tipo Via Lattea (2.5e7 M☉, R_e = 4.2 pc) debole; bulge da soli nulli; NSC più bulge uguale all'NSC da solo.
5. **Dimensione dell'ammasso** (`radius_study.py`): il catalizzatore funziona **solo per NSC compatti**, cioè r_½ ≲ 2–3 pc per 1e7 M☉, oppure ρ_h ≳ 5e4–1.5e5 M☉/pc³, oppure t_rh ≲ 1.5–3 Gyr. Gli NSC locali tipici (R_e circa 3.5 pc) sono sotto soglia. La forma del profilo conta meno della dimensione.
6. **Griglia "alto z"** (`highz_study.py`, `highz_compact.py`; M = 1e6–1e7 M☉, R_e = 0.3–8 pc, seed 300 e 3e3 M☉, 500 Myr). Criterio richiesto: senza gas G₀ ≤ 3, con gas G ≥ 10, quota del gas ≤ 50%.
   - **Non è mai soddisfatto del tutto.**
   - Zona di transizione (1e6 M☉ con R_e = 0.3–0.5 pc; 1e7 M☉ con R_e = 2.5–4 pc): G₀ ≈ 4–10, G ≈ 14–30, gas al 37–55%. Qui la parte stellare viene soprattutto dalle catture di BH stellari, i TDE sono solo il 9–22%.
   - Crescita dominata dai TDE (50–63%) solo negli ammassi da 1e7 M☉ molto compatti, dove però il seed cresce anche senza gas.
   - **Caso di riferimento proposto:** 1e6 M☉, R_e = 0.5 pc, seed 300 M☉, una fase LRD da 10 Myr a f_Edd = 10. Dà G₀ ≈ 5, G ≈ 16, gas circa 48%.
7. **Ammassi EFF "da simulazione"** (`eff_study.py`, `analyze_eff.py`, `fig_eff_mass.png`; seed 1e3 M☉, 500 Myr, 105 run):
   - il centro (cuspide minima r^(−1/2) contro cuspide adiabatica r^(−3/2)) cambia la massa finale solo del 10–30%; la frazione di BH stellari (5% contro 10%) conta poco;
   - **1e5 M☉** e **1e6 M☉ con r_½ = 1 pc**: la crescita è quasi solo gas (72–98%);
   - **1e6 M☉, r_½ = 0.3 pc** (ammasso singolo appena formato, come in Lahén+): il caso **più vicino al criterio**. A 100 Myr G₀ ≈ 3, G ≈ 13–15, gas 56–59%; a 300 Myr G₀ ≈ 4.5–5, G ≈ 16–18, gas 45–47%; TDE al 18–27% della crescita. Con il gas il seed arriva a 1e4 M☉ in 14–29 Myr; senza, mai entro 500 Myr;
   - **1e7 M☉, r_½ = 1–2 pc**: senza gas il seed resta fermo e poi "decolla" a circa 75–100 Myr (1 pc) o circa 200 Myr (2 pc), quasi certamente per la segregazione dei BH stellari. Una fase LRD all'inizio **anticipa di circa 150–180 Myr** il raggiungimento di 1e4 M☉; a 300–500 Myr il gas è solo il 10–25% della crescita;
   - 1e7 M☉, r_½ = 0.5 pc: il seed cresce da solo.
   - 4 run falliti per un errore numerico di PhaseVolume (potenziale non monotono a raggi enormi), rilanciati con `rmax` = 50 a (`rerun_failed.py`).
8. **Formazione stellare nel nucleo durante il burst** (termine sorgente costante, test di 45 Myr): i TDE aumentano di 10–50 volte. Dipende dal modello: con l'iniezione isotropa alcune stelle nascono già dentro il loss cone.

---

## 5. Condizioni iniziali per l'alto z (dalle simulazioni)

Simulazioni di riferimento: Lahén+ 2025, Garcia+ 2025, Ma+ 2020, Polak+ 2024, Grudić+ 2018, Williams+ 2025, Rantala+ 2024, Chon+ 2021/2025.

- **Ammassi appena formati:** r_½ ≈ 0.1–1 pc (Lahén+), raggi ≲ 3 pc nelle simulazioni cosmologiche con risoluzione 0.1 pc; masse 1e4–2e5 M☉, fino a circa 1e6.
- **NSC a z ~ 9:** circa 2.4e5 M☉, costruito per l'83% da fusioni (Garcia+).
- **Profilo:** con nucleo, tipo **EFF** (Σ ∝ R^(−2…−3) all'esterno; Grudić+ 2018). Una cuspide si forma solo dopo. In Agama: `Spheroid` con α = 2, β = γ_EFF + 1, γ = 0, più `outerCutoffRadius`. Per γ_EFF = 2.5 e taglio a 30a vale r_½ = 3.125 a.
- **Seed:** circa **1e3 M☉** da stelle molto massicce nate per collisioni (Lahén+ circa 1000 M☉, Rantala+ fino a 2200 M☉).
- **IMF:** più ricca di stelle massicce a Z ≲ 1e-2 Z☉, quindi probabilmente più BH stellari di quanto assumiamo.
- **Densità:** non scartare i raggi piccoli solo per motivi osservativi. Le dimensioni osservate sono limiti superiori, e il limite Σ_max cresce come (Z☉/Z) (Crocker+ 2018).
- **Coerenza seed–ammasso:** con ρ_h ≳ 1e6–1e8 M☉/pc³ le collisioni producono seed da 1e3–1e4 M☉ (Vergara+, Kritos+ 2023) e diventano importanti, mentre PhaseFlow non le include.

---

## 6. Limiti noti del modello

- **Niente riscaldamento da binarie:** le catture di BH stellari, che dominano la crescita "stellare" in molti casi, e il collasso del loro sottosistema sono probabilmente sovrastimati.
- **Seed fisso al centro:** nella realtà un seed leggero vaga e non si nutre (Ma+ 2021). Sarebbe una soglia fisica vera, cioè un possibile "interruttore".
- **Niente collisioni stellari**, problema rilevante negli ammassi più densi.
- **Niente riserva di gas finita:** gli episodi ripetuti possono far superare al BH la massa dell'ammasso.
- **Formazione stellare costante nel tempo**, non legata agli episodi di gas; iniezione isotropa.
- **Modello 1D isotropo:** non rappresenta sotto-strutture, rotazione, stati non virializzati o interazioni stelle–disco.

---

## 6b. Riscaldamento da binarie e CMC (in corso, 18 dicembre 2026)

**In PhaseFlow** (opzione A, disattivata di default; regressione verificata: identico a prima senza riscaldamento):
- per ogni componente, `threeBodyBinaries=true`; parametri globali `binaryHeatingFactor` (κ) e `binaryEjectionNumber` (N_ej);
- binarie formate al tasso di Goodman & Hut 1993, Γ = 0.75 n³ (Gm)⁵/σ⁹ (ρ e σ dalla DF della componente);
- ogni binaria cede κ m σ² alla componente che la forma (advezione mediata sulle orbite, ḣ = 16π²∫ε r² v dr) e N_ej particelle vengono rimosse localmente;
- nel log, colonne nuove in fondo: `Eheat`, `Eeject`, `Meject<c>`. Quantità conservata: Etot − Esource − Esink − Egas − Eheat − Eeject.

**CMC** compilato in `~/CMC` (sorgenti in `~/CMC-COSMIC`):
- modifiche locali: `find_package(MPI COMPONENTS C)`, perché l'OpenMPI di sistema non ha i binding Fortran; submodule COSMIC/BSE scaricato;
- per lanciare serve `LD_LIBRARY_PATH=$HOME/anaconda3/lib` (HDF5);
- condizioni iniziali campionate con Agama dallo stesso modello di PhaseFlow (`~/cmc_runs/make_cmc_ic.py`); ini da `make_cmc_ini.py` con niente evoluzione stellare, niente collisioni, `STOPATCORECOLLAPSE=0`, `CMC_GAMMA=0.01`.

**Problema di costo:** negli ammassi densi con IMBH CMC fa circa 6 s per passo con passi di circa 7 kyr (con 1e5 particelle: giorni per 300 Myr). Anche senza IMBH, il collasso del nucleo dei BH riduce i passi a circa 0.1 kyr.

**Strategia:** calibrare κ e N_ej (adimensionali) su un ammasso meno denso senza IMBH: 1e5 M☉, r_½ = 2 pc, 2 Gyr. Due run CMC (con e senza binarie) contro una griglia PhaseFlow (`~/phaseflow_runs/cal/cal_grid.py`). Le catture da parte dell'IMBH andranno verificate a parte con run CMC brevi.

---

## 7. Decisioni aperte e prossimi passi

1. Finire il test della correzione `initBH=false` e lanciare la **griglia EFF**: ammasso singolo (1e5–1e6 M☉, r_½ = 0.3–1 pc) e NSC giovane (1e6–1e7 M☉, r_½ = 0.5–2 pc); seed 1e3 M☉ (300 per confronto); 5% e 10% di BH stellari.
2. **Formazione stellare legata agli episodi di gas** (punto 2 della lista di "interruttori").
3. **Riscaldamento da binarie in PhaseFlow:**
   - opzione A (consigliata): sorgente locale da binarie a tre corpi più espulsione dei BH stellari, con efficienza calibrata su **CMC** (CMC-COSMIC supporta binarie a tre corpi, BH centrale e loss cone);
   - opzione B: principio di Hénon.
   - **Decisione ancora da prendere**, così come l'installazione di CMC in `~/CMC`.
4. Riserva di gas finita per gli episodi ripetuti.
5. Più avanti: previsioni osservative (IMRI per ET/deci-Hz, EMRI per LISA, TDE ad alto z per LSST/Roman), da convertire con i modelli di Karmen+ 2026 e Gómez Gómez+ 2026.

---

## 8. Contesto

L'idea è stata condivisa con Lucio, ed è emersa la possibilità di un follow-up legato al paper a cui sta lavorando Angel.
Messaggio chiave: il gas fa da **catalizzatore** di TDE e catture, cioè la direzione causale opposta a "TDE → riserva di gas". Kritos & Silk lo vedono in parte (il tasso di TDE cresce più in fretta con il gas nel loro modello baseline), ma non lo isolano.

---

## 9. File principali in `~/phaseflow_runs`

| file | contenuto |
|---|---|
| `run_nsc.py` | genera l'INI (qualsiasi profilo Agama), lancia PhaseFlow, stampa i tassi |
| `ks_compare.py` | modelli di Kritos & Silk da profili di massa a legge di potenza spezzata |
| `profile_study.py`, `steep_study.py`, `radius_study.py`, `host_study.py`, `highz_study.py`, `highz_compact.py` | griglie di run |
| `analyze_study.py`, `analyze_highz.py` | metriche: τ★, quota del gas, quota dei TDE, criterio di innesco |
| `plot_*.py`, `fig_*.png` | figure |
| `literature_review.md/.bib` | 54 paper verificati su SciX |

### 6c. Calibrazione heating – primi risultati (19/12/2026)
- CMC bin1 (con binarie 3 corpi BH) arrivato a ~410 Myr su 2 Gyr (lento, Dt ~4 kyr). CMC bin0 finito (2 Gyr).
- CMC bin1: collasso del core BH a ~100 Myr, poi espulsioni costanti ~0.3 BH/Myr (N_BH 500 -> 430 a 300 Myr, 401 a 400 Myr). r1/r10/r50 BH a 300 Myr = 0.015/0.054/0.31 pc.
- PhaseFlow senza heating (k0) va in collasso fuori controllo (Phi0 x20, fermo a 63 Myr): conferma che serve la sorgente.
- PhaseFlow: miglior accordo kappa=40, N_ej=1: tasso di espulsione post-collasso 0.29 BH/Myr e r1/r10 (0.017/0.054 pc a 300 Myr) quasi identici a CMC; r50 0.35 vs 0.31.
  Differenza: PF espelle gia' prima del collasso (~19 BH entro 100 Myr vs 1 in CMC): il tasso di Goodman&Hut e' acceso in modo continuo, CMC forma binarie solo con durezza minima.
- CMC bin0 (senza binarie) NON e' un buon riferimento "senza heating": perde 200 BH in 2 Gyr per espulsioni da incontri a 2 corpi nel core collassato.
- Script: cal/compare_cal.py
- Run aggiuntivi kappa=60, 80 (N_ej=1). Tasso espulsione 100-400 Myr: k40 0.29, k60 0.21, k80 0.17 BH/Myr vs CMC 0.33.
  N_BH a 400 Myr: k40 394, k60 422, k80 438 vs CMC 400. r1/r10 insensibili a kappa (0.019-0.020/0.057-0.060 pc); r50 0.34-0.35 vs CMC 0.27.
  Scelta: kappa=40, N_ej=1 (incertezza: kappa 30-60).

### 6d. Casi chiave col gas + heating (19/12/2026, analyze_heat.py)
- m6r0.3 e m7r1, c05/c15, nogas/lrd10/burst3, kappa 40 e 60 (run h_*_k40/k60): risultati IDENTICI ai run senza heating (differenze < 0.1%), BH espulsi ~0.
- Motivo: con IMBH al centro la sorgente di energia dominante e' il consumo di BH stellari nel loss cone (Esink ~1e11-1e12) mentre Eheat ~1e6 (5 ordini in meno); sigma kepleriana alta -> tasso GH (prop. sigma^-9) trascurabile.
- Attenzione: il modello locale GH NON include binarie IMBH-BH e espulsioni di BH stellari da parte dell'IMBH (Leigh+2014 ecc.). Il punto critico e' quindi se l'IMBH cattura (PF) o espelle (N-body) i BH stellari: va verificato con CMC con IMBH.

### 6e. Letteratura IMBH-BH + frazione di cattura dei BH (19/12/2026)
- Report: literature_imbh_bh.md. N-body: IMBH 1e2-1e3 + BH 10 Msun -> binaria IMBH-BH che espelle gli altri BH; f_cap per incontro ~0.2-0.35 (Arca Sedda+2021), Haster+2016 1 merger/12 modelli; MOCCA (Hong+2020) piu' merger nei cluster densissimi. Rinculo GW trascurabile per M/m >~ 30-50 (seme 1e3 ok, 1e2 espulso salvo v_esc >~100-200 km/s). Nessun confronto diretto FP/MC vs N-body per catture di BH da IMBH.
- CMC: la massa centrale e' fissa + loss cone, non puo' testare cattura vs espulsione.
- Test PhaseFlow captureMassFraction (BH) = 1, 0.5, 0.3 (fcap_study.py, analyze_fcap.py):
  * senza gas la crescita crolla in modo non lineare (m7r1 c15: 33.6e3 -> 12.9e3 -> 7.1e3 Msun a 500 Myr; 1e4 mai raggiunto con fcap 0.3);
  * con la fase LRD (f_Edd=10 per 45 Myr) si arriva comunque a 1e4 in 115-155 Myr; m7r1 fcap 0.3, 500 Myr: G0=6-7, G=19-22, gas 31-35% del totale; a 300 Myr c05: G0=3.2, G=13.8, gas 50% (al limite del criterio).
  * Con fcap realistico il gas conta relativamente di piu': il caso 1e7 Msun / 1 pc diventa il miglior candidato per "gas innesca, stelle/BH fanno il grosso".

### 6f. Confronto CMC vs PhaseFlow con IMBH (1e5 Msun, r_h=1 pc, seme 1e3, 100 Myr; cmcimbh/)
- Massa finale: CMC 1315 (bin1) / 1337 (bin0, senza binarie) vs PF 1079 Msun.
- TDE: CMC 85 / 77 vs PF 59 (entro ~30-40%).
- BH stellari catturati: CMC 23 / 26 vs PF 2.0 -> fattore ~10. Non dipende dalle binarie (bin0 uguale).
- Cuspide di BH: raggi lagrangiani al 1/3/10% della massa in BH a 30 Myr: CMC 0.0004/0.0036/0.031 pc, PF 0.019/0.039/0.079 pc;
  pendenza interna PF rho_BH ~ r^-1.75 (Bahcall-Wolf), CMC ~ r^-2.5. Raggio di meta' massa uguale (~0.25-0.3 pc).
- PF convergente (gridSizeDF 400, eps 0.005: identico).
- Da capire se la cuspide di BH di CMC (piu' ripida di Bahcall-Wolf con BH dominanti) e' fisica o artefatto Hénon vicino alla massa centrale.
