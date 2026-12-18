# PhaseFlow with gas accretion onto the central black hole

This directory contains a modified version of **PhaseFlow**, the Fokker–Planck solver for
spherical isotropic star clusters that comes with the [Agama](https://github.com/GalacticDynamics-Oxford/Agama)
library (Vasiliev 2017). The modification adds **gas accretion onto the central black hole (BH)**,
which is prescribed by the user rather than computed self-consistently.

The BH can grow at a constant rate or at a constant Eddington ratio. Accretion can be switched on
and off periodically (duty cycle) and switched off permanently after a given time.
The stellar system responds dynamically to the growing BH. The energy budget of the run includes
the work done on the stars by the deepening potential.

Everything else in PhaseFlow (two-body relaxation, loss cone, tidal disruptions and captures,
gravitational-wave losses, star formation, multi-component models) works as in the original code.

Agama is included as a **git submodule** (folder `Agama/`), pinned to upstream commit
[`c507fc3`](https://github.com/GalacticDynamics-Oxford/Agama/tree/c507fc3) (7 December 2024).
That is the version the modified files are based on. `phaseflow.cpp` and
`galaxymodel_fokkerplanck.h/.cpp` are modified copies of the corresponding Agama files, written by
Eugene Vasiliev. Agama is distributed under its own license (see `Agama/LICENSE`).

**Contents**

1. [Quick start](#1-quick-start)
2. [Physical picture](#2-physical-picture)
3. [Units](#3-units)
4. [New parameters](#4-new-parameters)
5. [Choosing the parameters](#5-choosing-the-parameters)
6. [How the parameters interact](#6-how-the-parameters-interact)
7. [Output and the energy check](#7-output-and-the-energy-check)
8. [Examples](#8-examples)
9. [The helper script `mdot_edd.py`](#9-the-helper-script-mdot_eddpy)

Appendices:
[A. Building](#appendix-a-building) ·
[B. Implementation details](#appendix-b-implementation-details) ·
[C. Validation runs](#appendix-c-validation-runs) ·
[D. Limitations and caveats](#appendix-d-limitations-and-caveats)

---

## 1. Quick start

```bash
git clone --recursive https://github.com/ebortolas/phaseflow_gas_accretion.git   # --recursive also fetches Agama
cd phaseflow_gas_accretion
make                                              # builds ./phaseflow (needs GSL)
./phaseflow data/phaseflow_gas_example.ini        # run the example (takes about 1 s)
./phaseflow                                       # without arguments: print the list of all parameters
python3 mdot_edd.py --fedd 0.3                    # convert an Eddington ratio into MdotGasOverMbh
```

Set the parameters in an INI file. Global parameters, including all the gas-accretion parameters,
go in the `[PhaseFlow]` section. Each stellar component has its own section with a `density=...`
line. For a single-component model you can also pass all parameters on the command line as
`key=value` pairs. Parameter names are case-insensitive.

A minimal gas-accretion setup only needs a BH and one rate:

```ini
[PhaseFlow]
Mbh=4e6
MdotGasOverMbh=0.0298      # f_Edd = 0.1 in Msun-pc units, see Section 5
...
```

---

## 2. Physical picture

### What is modelled

At each timestep the BH mass grows by a **prescribed** amount of gas:

* **constant accretion rate** (`MdotGasAcc`): `dMbh/dt = const`, so the BH grows linearly;
* **constant Eddington ratio** (`MdotGasOverMbh`): `dMbh/dt / Mbh = const`, so the BH grows
  exponentially, `Mbh ∝ exp(t · MdotGasOverMbh)`. This is what accretion at a fixed `f_Edd` gives.

On top of this the BH keeps gaining mass from captured and disrupted stars, as in the original
PhaseFlow.

The gas itself is **not** part of the model. It does not contribute to the potential, it does not
interact with the stars, and it has no density profile. Its only effect is the extra mass that ends
up in the BH.

### How the stars respond

When the BH mass grows, its potential `−G Mbh / r` gets deeper. PhaseFlow recomputes the total
potential after every step and remaps the distribution function. The stars keep their phase volume
(an adiabatic invariant), so the response is the **adiabatic contraction** of the cluster around a
slowly growing BH. Physically this is right if the BH grows slowly compared with the orbital
periods. That holds for any realistic accretion rate, since orbital periods in the nucleus are
≪ 1 Myr.

A heavier BH also affects the rest of the dynamics. It enlarges the radius of influence, and it
changes the loss cone and capture rates (more so if the capture radius scales with `Mbh`, see
Section 6). It also changes gravitational-wave losses.

### Duty cycle and end time

Real AGN activity is episodic. The accretion follows a cycle of period `timeTotalCycleGasAcc`. In
each cycle it is **on** during the first `fractionGasAccTime × timeTotalCycleGasAcc` and **off**
for the rest. The first cycle starts at `t = 0` with an active phase. After `timeEndGasAcc` the
accretion is off for good.

```
 accretion ON  ▇▇▇▇▇▇▇▇▇▇▇▇▇           ▇▇▇▇▇▇▇▇▇▇▇▇▇           ▇▇▇▇▇▇▇▇
 accretion OFF              ───────────              ───────────        ────────────────────
               |<--- Ton -->|                                   |
               |<-------- Tcycle ------>|                timeEndGasAcc
  t = 0
               Ton = fractionGasAccTime × timeTotalCycleGasAcc
```

---

## 3. Units

PhaseFlow has no built-in physical units. It uses **G = 1**, and the mass and length units are set
by the values you put in the INI file. Once those are fixed, the time unit follows. The example
files in `data/` use **mass in Msun and lengths in pc**, which gives:

| quantity | code unit |
|---|---|
| velocity | 0.06558 km/s |
| time | **14.91 Myr** |
| speed of light (`speedOfLight`) | 4.571 × 10⁶ |

All the new time-like parameters (`timeTotalCycleGasAcc`, `timeEndGasAcc`) are in code time units.
Rates (`MdotGasAcc`, `MdotGasOverMbh`) are per code time unit. `mdot_edd.py` does the conversion for
you, including for other choices of units (`--mass-unit`, `--length-unit`).

---

## 4. New parameters

All of these go in the `[PhaseFlow]` section.

| parameter | default | meaning |
|---|---|---|
| `MdotGasAcc` | 0 | constant gas accretion rate `dMbh/dt` (mass per code time unit). Linear growth. |
| `MdotGasOverMbh` | 0 | constant specific accretion rate `(dMbh/dt)/Mbh` (per code time unit). Exponential growth at fixed Eddington ratio. |
| `timeTotalCycleGasAcc` | 1 | period of the accretion cycle (on + off), in code time units. Must be > 0. |
| `fractionGasAccTime` | 1 | fraction of each cycle during which accretion is on (clipped to [0, 1]). With 1 the accretion is always on and the period doesn't matter. |
| `timeEndGasAcc` | ∞ | time after which accretion is permanently off, wherever it falls in the cycle. |
| `epsMbh` | 0.01 | timestep control: while accretion is on, each step may change `Mbh` by at most this relative amount due to gas. |

Gas accretion is active only if **at least one** of `MdotGasAcc` and `MdotGasOverMbh` is positive
**and** the BH mass is non-zero (`Mbh > 0`).

New columns in the log file: `Egas` and `Mgas` (see Section 7).

---

## 5. Choosing the parameters

### Rate: linear or exponential?

* Use **`MdotGasOverMbh`** if you think in terms of an **Eddington ratio**. With a constant `f_Edd`
  the specific growth rate is constant:

  ```
  MdotGasOverMbh = f_Edd · (1 − ε)/ε · 1/t_Edd,      t_Edd = σ_T c / (4π G m_p) ≈ 450 Myr
  ```

  Here ε is the radiative efficiency (typically 0.1). A fraction ε of the accreted mass is
  radiated away. For ε = 0.1 the e-folding (Salpeter) time is 50 Myr / f_Edd. Get the number in
  code units from `mdot_edd.py`:

  | f_Edd (ε = 0.1) | `MdotGasOverMbh` (Msun–pc units) | e-folding time |
  |---|---|---|
  | 1 | 0.2979 | 50 Myr = 3.36 code units |
  | 0.3 | 0.08936 | 167 Myr |
  | 0.1 | 0.02979 | 500 Myr |
  | 0.01 | 0.002979 | 5 Gyr |

* Use **`MdotGasAcc`** if you have an **absolute rate** in mind, for example a gas inflow rate in
  Msun/yr. Convert it with `MdotGasAcc = Ṁ[Msun/yr] × (time unit in yr) / (mass unit in Msun)`,
  which is 1.491 × 10⁷ × Ṁ[Msun/yr] in Msun–pc units. The Eddington ratio then drops as the BH
  grows.

You can set both. They are applied one after the other in each step (Section 6).

> **Sanity check on the total growth.** Exponential growth adds up quickly: at f_Edd = 1 the BH
> grows by a factor e every 50 Myr, i.e. a factor ~5 × 10⁸ in 1 Gyr. Always check the expected final
> BH mass with `mdot_edd.py ... --timeTotal T` before launching a run, and limit the accretion
> with the duty cycle and/or `timeEndGasAcc`.

### Duty cycle

* `timeTotalCycleGasAcc` sets how often accretion episodes happen. `fractionGasAccTime` sets how
  long each one lasts relative to the period.
* The **average** specific growth rate is `MdotGasOverMbh × fractionGasAccTime`. Over a time much
  longer than the period, the final BH mass depends only on the total time spent accreting, not on
  how it is divided into episodes. The period matters for the *dynamics*: the stars have time to
  relax between episodes.
* For a single initial burst, use `timeEndGasAcc` (Example 8.3). This is simpler than tuning the
  period: the alternative is a period equal to `timeTotal`, with `fractionGasAccTime` set to the
  burst length divided by `timeTotal`.

### End time

`timeEndGasAcc` sets when accretion stops for good: for instance, the end of the AGN phase, or the
point where gas is used up or expelled. It is applied on top of the cycle: the cycle runs normally
until `timeEndGasAcc`, and nothing happens after that.

### Timestep control `epsMbh`

PhaseFlow picks its timestep from the relaxation time. In galactic nuclei that is much longer than
an accretion episode. Without extra control the BH mass would jump in a few large steps, and the
stars would only "feel" the growth at the end. So while accretion is on, the step is limited to

```
dt ≤ epsMbh / [ MdotGasAcc/Mbh + MdotGasOverMbh ]
```

Each step therefore changes `Mbh` by at most `epsMbh` in relative terms. Steps also always end
exactly when accretion switches on or off, and at `timeEndGasAcc`. When accretion is off, the step
is the normal PhaseFlow one.

* The default 0.01 is accurate and cheap for moderate growth.
* Number of extra steps ≈ **ln(Mbh,final / Mbh,initial) / epsMbh**, for linear and exponential
  growth alike, plus about two steps per switch. Growth by a factor 2 costs about 70 steps, and a
  factor 100 about 460.
* Raise it (to 0.03–0.05) for very large growth factors if runs get slow. Lower it to check
  convergence.

---

## 6. How the parameters interact

**With the original PhaseFlow parameters:**

* **`Mbh`** — gas accretion requires `Mbh > 0`. With `Mbh = 0` the gas parameters are silently
  ignored: there is no seed BH to grow.
* **`initBH=false`** — the BH is inserted adiabatically before the run starts, and gas accretion
  then grows it from `Mbh` from `t = 0` onwards. Works as expected.
* **`updatePotential`** — must be `true` (the default) for the stars to respond to the growing BH.
  With `false` the potential stays frozen at its initial profile: `Mbh` grows in the log, but the
  stellar dynamics doesn't see it. **Not recommended** together with gas accretion.
* **`selfGravity=false`** — the potential is that of the BH only. Gas growth is applied, but the
  stellar potential at the centre `Phi_star(0)` is zero, so `Egas` stays 0 and the energy check has
  no meaning.
* **`captureRadius` and `captureRadiusScalingExp`** (per component) — the capture radius is rescaled
  as `Mbh^exp` at every step, **whatever the cause of the BH growth**, gas included. Use 1/3 for
  tidal disruption of stars (r_t ∝ Mbh^(1/3)) and 1 for direct capture of compact objects
  (r_capt ∝ Mbh). With the default 0 the capture radius stays fixed while the BH grows by a large
  factor, which is usually unphysical.
* **`captureMassFraction`** — affects only the mass gained from stars, not from gas.
* **`speedOfLight`** — the gravitational-wave energy-loss term depends on `Mbh`, so it follows the
  gas-driven growth.
* **`coulombLog`** — fixed for the whole run. If you use the rule of thumb ln(Mbh/Mstar) and the
  BH grows a lot, choose a value that represents the whole run.
* **`dtmax`** — still an upper limit. **`dtmin`** is a lower limit for the relaxation-based step,
  but `epsMbh` and the switching times take precedence over it.
* **`timeOut`** — the timestep ends at the earliest of: the end of the run, the next output time,
  the next on/off switch of accretion. Output times and switch times don't need to be aligned.
* **`eps`** — controls the relaxation-driven step as before. The gas-driven limit is separate.

**Among the new parameters:**

* **`MdotGasAcc` and `MdotGasOverMbh` both set** — both are applied during the same active time in
  each step: first `Mbh += MdotGasAcc · dt_on`, then `Mbh *= exp(MdotGasOverMbh · dt_on)`. The
  combined growth is neither purely linear nor purely exponential. This is rarely what you want:
  normally set only one.
* **`fractionGasAccTime = 1`** (default) — always on; `timeTotalCycleGasAcc` doesn't matter.
* **`fractionGasAccTime = 0`** — never on, whatever the rates.
* **`timeEndGasAcc` inside an active phase** — the accretion stops there, part-way through the
  episode.
* **`timeEndGasAcc ≤ 0`** — accretion never happens.
* **`epsMbh`** — matters only while accretion is on.

---

## 7. Output and the energy check

The log file (`fileLog`, default `<fileOut>.log`) has one line per timestep, written **before** the
step. The values at `t = timeTotal` are therefore not in the log, but they are in the output
profile written at the end. Columns:

```
Time  Phi_star(0)  Etotal  Ekin  Esource  Esink  Egas  Mbh  Mgas  Mass0 … MassN  Msource0 … MsourceN  Msink0 … MsinkN
```

* `Mbh` — current BH mass (initial + stellar captures + gas). ⚠️ It is now the **8th** column (it
  was the 7th in the original PhaseFlow), so update any script that reads the log.
* `Mgas` — total mass the BH has gained from gas so far.
* `Egas` — total work done on the stars by the gas-driven deepening of the BH potential,
  `Σ ΔMbh_gas · Phi_star(0)` (negative: the stars become more bound).

**Energy check.** The conserved quantity is

```
Etotal − Esource − Esink − Egas  =  const   (= its value at t = 0)
```

Without the `Egas` term the check would be wrong by roughly `ΔMbh_gas × |Phi_star(0)|`, which is
not small: in the shipped example (BH growing from 4e6 to 7.3e6) `Egas` reaches −33% of the initial
`|Etotal|`. With it, the residual
is back at PhaseFlow's normal numerical level (Appendix C). Within each active phase the residual
fluctuates briefly, by about one step's worth of `ΔEgas`, because the potential update lags one step
behind. The fluctuation disappears once accretion switches off.

A quick check with awk (residual relative to the initial energy):

```bash
awk 'NR==3{E0=$3} NR>2{print $1, $8, ($3-$5-$6-$7-E0)/(-E0)}' run.log
```

The output profile files (`fileOut` + time) have the same format as in the original PhaseFlow.

---

## 8. Examples

Every example uses the Msun–pc–(14.91 Myr) unit system and the Milky-Way-like nuclear cluster of
`data/phaseflow_bahcallwolfcusp.ini` (`Mbh = 4e6`). Only the `[PhaseFlow]` lines that matter are
shown.

### 8.1 Continuous accretion at fixed Eddington ratio for a limited time

f_Edd = 0.1 for the first 300 Myr (= 20.1 code units):

```ini
MdotGasOverMbh=0.02979
timeEndGasAcc=20.12
```

Expected growth from gas: exp(0.02979 × 20.12) = 1.82, i.e. 4e6 → 7.3e6. Check with:
`python3 mdot_edd.py --fedd 0.1 --mbh 4e6 --tend 20.12 --timeTotal 700`.

### 8.2 Episodic AGN activity (the shipped example)

`data/phaseflow_gas_example.ini`: f_Edd = 0.3, episodes of 10 Myr every 100 Myr, for the first
1 Gyr only:

```ini
MdotGasOverMbh=0.08936          # f_Edd = 0.3, eps = 0.1
timeTotalCycleGasAcc=6.707      # 100 Myr
fractionGasAccTime=0.1          # on for 10 Myr per cycle
timeEndGasAcc=67.07             # stop after 1 Gyr (10 cycles)
epsMbh=0.01
```

The stellar components also set `captureRadiusScalingExp` (1/3 for stars, 1 for stellar BHs), so
the capture radii grow with the BH. Total active time is 10 × 0.6707 = 6.707 code units, and the
expected growth from gas is a factor 1.82. Results of the run (about 1 s, 426 steps):

| t (code) | t (Myr) | Mbh | Mgas |
|---|---|---|---|
| 0 | 0 | 4.000e6 | 0 |
| 6.707 | 100 | 4.249e6 | 2.47e5 |
| 67.07 | 1000 | 7.311e6 | 3.29e6 |
| 700 | 10 440 | 7.622e6 | 3.29e6 |

After 1 Gyr only stellar captures keep growing the BH, by about 3e5 over the following 9.4 Gyr.

### 8.3 A single initial burst

An initial AGN phase at f_Edd = 1 for 50 Myr (3.354 code units), then nothing:

```ini
MdotGasOverMbh=0.2979
timeEndGasAcc=3.354
```

The BH grows by a factor e (4e6 → 1.09e7) during the burst, and the cluster contracts
adiabatically. Afterwards you see how relaxation rebuilds the cusp around the heavier BH.

### 8.4 Constant inflow rate with a duty cycle

0.01 Msun/yr (= 1.491e5 code units) in 5-Myr episodes every 50 Myr, indefinitely:

```ini
MdotGasAcc=1.491e5
timeTotalCycleGasAcc=3.354      # 50 Myr
fractionGasAccTime=0.1          # 5 Myr on
```

Average rate is 1.491e4 per code unit, so the BH gains about 1.5e4 × 700 ≈ 1.0e7 over 10 Gyr
(4e6 → about 1.4e7). Since the rate is absolute, the Eddington ratio falls as the BH grows.

### 8.5 Command-line run (single component)

The same burst as in 8.1 (f_Edd = 0.1 for 300 Myr), for a single-component cluster. At t = 20.12 the
run gives `Mbh` = 7.284e6 (`Mgas` = 3.284e6), as predicted:

```bash
./phaseflow density=Dehnen gamma=0.5 scaleRadius=5 mass=1e8 Mbh=4e6 coulombLog=15 \
            timeTotal=100 MdotGasOverMbh=0.02979 timeEndGasAcc=20.12 fileLog=burst.log
```

---

## 9. The helper script `mdot_edd.py`

It converts an Eddington ratio into PhaseFlow parameters and predicts the growth from gas alone.
It needs only Python 3, with no extra packages.

```bash
python3 mdot_edd.py --fedd F [--eps 0.1] [--no-radiative-loss]
                    [--mass-unit 1] [--length-unit 1]
                    [--mbh M0] [--duty f] [--tcycle T] [--tend Tend] [--timeTotal Ttot]
```

| option | meaning |
|---|---|
| `--fedd` | Eddington ratio (required) |
| `--eps` | radiative efficiency (default 0.1) |
| `--no-radiative-loss` | BH grows by the whole accreted mass (drops the factor 1 − ε) |
| `--mass-unit`, `--length-unit` | code units in Msun and pc (default 1, 1) |
| `--mbh` | initial BH mass: also prints the equivalent `MdotGasAcc`, the rate in Msun/yr and the `dt` limit from `epsMbh` |
| `--duty`, `--tcycle`, `--tend` | same as `fractionGasAccTime`, `timeTotalCycleGasAcc`, `timeEndGasAcc` |
| `--timeTotal` | prints the total active time, the growth factor and the final BH mass from gas alone |

Output for the shipped example:

```
$ python3 mdot_edd.py --fedd 0.3 --mbh 4e6 --duty 0.1 --tcycle 6.707 --tend 67.07 --timeTotal 700
Code units (G=1): mass = 1 Msun, length = 1 pc
  velocity unit  = 0.0655824 km/s
  time unit      = 14.9094 Myr
  speedOfLight   = 4.57124e+06   (code units, for the .ini file)
  ...
  MdotGasOverMbh = 0.0893589
  ...
  active accretion time = 6.707 code units
  Mbh growth factor from gas alone = 1.8209
  final Mbh from gas alone = 7.28359e+06
```

The prediction leaves out stellar captures, so the actual BH ends up slightly heavier
(7.31e6 at t = 67 in the run above, instead of 7.28e6).

---
---

## Appendix A. Building

**Requirements:** a C++11 compiler with OpenMP (g++) and GSL (`libgsl-dev`). The Agama sources come
with the repository as a submodule. Agama doesn't have to be compiled or installed separately: the
Makefile compiles the roughly 30 Agama source files PhaseFlow needs straight from `Agama/src`, into
`obj/agama/`.

```bash
git clone --recursive https://github.com/ebortolas/phaseflow_gas_accretion.git   # fresh clone, including Agama
git submodule update --init                      # if the repository was cloned without --recursive
make                                             # build ./phaseflow
make AGAMA=/path/to/Agama                        # use another Agama tree instead of the submodule
make clean                                       # remove obj/ and the executable
```

**Agama version.** The submodule is pinned to commit `c507fc3`. Newer Agama versions changed parts of
the code, including `galaxymodel_fokkerplanck.cpp` itself (August 2026). Updating the submodule
therefore requires merging those upstream changes into the local copy of the solver; simply moving
the submodule to a newer commit is not guaranteed to compile or give the same results. To see the
exact modifications relative to the original files:

```bash
diff Agama/src/galaxymodel_fokkerplanck.cpp galaxymodel_fokkerplanck.cpp
diff Agama/src/galaxymodel_fokkerplanck.h   galaxymodel_fokkerplanck.h
diff Agama/tests/phaseflow.cpp              phaseflow.cpp
```

The local directory comes first in the include path. This directory therefore **replaces** Agama's
own `galaxymodel_fokkerplanck.h/.cpp` with its modified copies. The Agama tree itself is never
modified. Optional Agama dependencies (Python, Eigen, GLPK, CVXOPT, UNSIO) aren't used.

**Files:**

| file | role |
|---|---|
| `phaseflow.cpp` | main program: parameter parsing, timestep control, log output |
| `galaxymodel_fokkerplanck.h/.cpp` | Fokker–Planck solver with the gas-accretion terms |
| `mdot_edd.py` | Eddington-ratio helper script |
| `data/phaseflow_gas_example.ini` | example with episodic accretion |
| `data/phaseflow_bahcallwolfcusp.ini`, `data/phaseflow_corecollapse.ini` | original PhaseFlow examples (no gas) |
| `Makefile` | build |
| `Agama/` | Agama library (git submodule, pinned to `c507fc3`) |

## Appendix B. Implementation details

### B.1 Solver (`galaxymodel_fokkerplanck.cpp`)

`FokkerPlanckParams` holds the new fields `MdotGasAcc`, `MdotGasOverMbh`, `fractionGasAccTime`,
`timeTotalCycleGasAcc` and `timeEndGasAcc`. `FokkerPlanckSolver::evolve(deltat, timeNow)` now takes
the time at the **start** of the step. After the DF has been advanced and the loss-cone and capture
terms applied, the BH mass is updated in this order:

1. **Active time within the step.** With `Ton = Tcycle · clip(fraction, 0, 1)`, the cumulative
   active time over `[0, t]` is

   ```
   A(t) = floor(t/Tcycle) · Ton + min(t − floor(t/Tcycle) · Tcycle, Ton)
   ```

   and the active time within the step is `dt_on = A(min(t1, tEnd)) − A(min(t0, tEnd))`, with
   `t0 = timeNow`, `t1 = timeNow + deltat`, `tEnd = timeEndGasAcc`. This is exact for any step
   length and any position in the cycle. Thanks to the timestep control in B.2, in practice
   `dt_on` is always either 0 or `deltat`.
2. **Gas growth.** `Mbh += MdotGasAcc · dt_on` and then `Mbh *= exp(MdotGasOverMbh · dt_on)`. The
   exponential update is exact for constant `MdotGasOverMbh`, independent of the step length.
3. **Stellar growth.** `Mbh += accretedMass` (the original PhaseFlow term, with its energy
   correction in `drainEnergy`).
4. **Energy bookkeeping.** With `ΔM_gas` the gas contribution from step 2,
   `gasEnergy += ½ ΔM_gas · Phi_star(0)` before and again after the recomputation of the potential
   (trapezoidal rule over the step). `gasMass += ΔM_gas`.
5. The potential and the advection/diffusion coefficients are recomputed with the new `Mbh`. In
   `reinitAdvDifCoefs` the capture radii are rescaled by `(Mbh/prevMbh)^captureRadiusScalingExp`.

The accessors `gasMass()` and `gasEnergy()` were added to `FokkerPlanckSolver`.

**Why `ΔM · Phi_star(0)`.** For a time-dependent external potential, the stars' energy changes as
`dE/dt = ∫ ρ ∂Φ_ext/∂t dV`. With `Φ_BH = −G Mbh / r` this gives
`dE = dMbh · ∫ ρ (−G/r) dV = dMbh · Phi_star(0)`, where `Phi_star(0)` is the stellar potential at the
origin. PhaseFlow's `Etot` includes the star–BH interaction term `Mbh · Phi_star(0)`, so this is
exactly the term missing from the budget when mass is added to the BH from outside the stellar
system.

### B.2 Timestep control (`phaseflow.cpp`)

A small `GasCycle` helper provides `active(t)` and `nextSwitch(t)`. The latter is the next on/off
transition after `t`, capped at `timeEndGasAcc`, or infinity if accretion never switches. Each
iteration of the main loop:

1. takes the relaxation-based step from the previous iteration
   (`dt = clip(eps · sqrt(t_relax · dt / relChange), dtmin, dtmax)`, unchanged from PhaseFlow);
2. if accretion is active at the current time, applies
   `dt = min(dt, epsMbh / (MdotGasAcc/Mbh + MdotGasOverMbh))`;
3. sets the end of the step to the earliest of `t + dt`, the next output time (`timeOut`), the
   next gas switch (if `Mbh > 0`) and `timeTotal`;
4. calls `fp.evolve(dt, t_start)`.

To avoid zero-length steps from rounding, phases within 10⁻¹² · Tcycle of the end of a cycle count
as the start of the next one.

### B.3 Changes relative to the original Agama PhaseFlow

* `FokkerPlanckSolver::evolve()` takes an additional argument, `timeNow`. Other programs that call
  the solver need to pass it (pass 0 if gas accretion isn't used).
* Two new log columns (`Egas` after `Esink`, `Mgas` after `Mbh`).
* New parameters as listed in Section 4. With all of them at their defaults the code behaves like
  the original PhaseFlow.
* The step-selection code was rewritten in a more compact form (earliest of several limits). It
  gives the same result as the original in runs without gas.
* `galaxymodel_fokkerplanck.h` now includes `<cmath>` (needed for the `INFINITY` default).

## Appendix C. Validation runs

**Short test** (Milky-Way cluster, `timeTotal=10`, `MdotGasAcc=1e5`, `timeTotalCycleGasAcc=4`,
`fractionGasAccTime=0.5`):

* steps end exactly at t = 2, 4, 6, 8 (the switches); active phases take 5 steps of ≈0.4 each
  (`epsMbh = 0.01`);
* `Mbh` gains exactly 2e5 per active phase. In the off phases it changes only through stellar
  captures (≈ 500 per phase);
* with `timeEndGasAcc=5` the step ends at t = 5.000 with `Mgas` = 3.0000e5 (0–2 plus 4–5) and no
  further gas growth. With `fractionGasAccTime=1, timeEndGasAcc=3`: `Mgas` = 3.0000e5 at t = 3, and
  unchanged afterwards.

**Energy budget** in the short test, at t ≈ 9.8:

| run | change of `Etotal` | residual of `Etotal − Esource − Esink − Egas` |
|---|---|---|
| no gas | +1.0e11 | −2.7e10 |
| gas, without the `Egas` term | −7.7e12 | −7.7e12 |
| gas, with the `Egas` term | −7.7e12 | −2.1e10 |

(|Etotal| ≈ 1.5e14.)

**Shipped example** (`phaseflow_gas_example.ini`, 700 code units): residual relative to |E₀|:

| run | t = 67 (end of accretion) | t = 300 | t = 700 |
|---|---|---|---|
| with gas | −5.9e-4 | 3.2e-4 | 3.1e-2 |
| same setup without gas | 1.1e-5 | 5.4e-4 | 1.5e-2 |

During the accretion phase, the gas bookkeeping keeps the budget at the 10⁻⁴ level. The slow
growth of the residual over many Gyr also appears **without** gas, so it is a property of the
original PhaseFlow bookkeeping (loss-cone draining and boundary fluxes), not of the gas terms. It
grows faster with a heavier BH, which drains stars more strongly. Taking 1/3 and 1 for
`captureRadiusScalingExp` or leaving it at 0 makes little difference to this.

## Appendix D. Limitations and caveats

* **Prescribed accretion.** The rates are inputs. They don't depend on the stellar system, on
  stellar mass loss, or on any gas reservoir. Feedback isn't modelled.
* **The gas isn't a component.** It adds no density and no potential term, and it doesn't drag on
  the stars. Only the BH mass is affected.
* **Adiabatic response only.** The potential is updated once per step, and the DF is remapped at
  fixed phase volume. That is appropriate when the BH grows slowly compared with orbital times,
  which is always the case for Eddington-limited growth in galactic nuclei.
* **Fixed Coulomb logarithm.** `coulombLog` doesn't follow the BH mass.
* **The BH stays at the centre.** As in PhaseFlow, the BH is a fixed central point mass, with no
  wandering and no recoil.
* **Spherical, isotropic.** The limitations of PhaseFlow apply. The loss cone is treated through the
  energy-space draining approximation.
