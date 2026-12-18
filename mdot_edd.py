#!/usr/bin/env python3
"""
Compute the value of MdotGasOverMbh (and related quantities) to put in the PhaseFlow .ini file
for a black hole that accretes gas at a fixed Eddington ratio f_Edd.

Physics (standard convention):
    L_Edd       = 4 pi G M m_p c / sigma_T
    Mdot_acc    = f_Edd * L_Edd / (eps * c^2)        gas accretion rate onto the BH
    Mdot_BH     = (1 - eps) * Mdot_acc               BH growth rate (a fraction eps is radiated away)
so that
    Mdot_BH / M_BH = f_Edd * (1 - eps) / eps / t_Edd,     t_Edd = sigma_T c / (4 pi G m_p) ~ 0.45 Gyr
which is constant in time: the BH grows exponentially, M(t) = M0 exp(t * Mdot_BH/M_BH),
exactly as implemented by MdotGasOverMbh in PhaseFlow.
Use --no-radiative-loss to drop the (1 - eps) factor, i.e. Mdot_BH = Mdot_acc.

Code units: G = 1, with a mass unit and a length unit chosen by the user
(default: 1 Msun and 1 pc, consistent with speedOfLight ~ 4.5e6 in the example .ini files).

Examples:
    python3 mdot_edd.py --fedd 0.1
    python3 mdot_edd.py --fedd 1 --eps 0.1 --mbh 4e6 --duty 0.5 --tcycle 4 --tend 10 --timeTotal 700
"""
import argparse
import math

# physical constants in CGS
G       = 6.67430e-8          # gravitational constant
C_LIGHT = 2.99792458e10       # speed of light
M_P     = 1.67262192369e-24   # proton mass
SIGMA_T = 6.6524587321e-25    # Thomson cross-section
MSUN    = 1.98847e33          # solar mass
PC      = 3.0856775814913673e18  # parsec
YR      = 3.15576e7           # Julian year


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--fedd', type=float, required=True, help='Eddington ratio f_Edd = L / L_Edd')
    ap.add_argument('--eps', type=float, default=0.1, help='radiative efficiency (default 0.1)')
    ap.add_argument('--no-radiative-loss', action='store_true',
                    help='BH grows by the full accreted mass, Mdot_BH = Mdot_acc (no 1-eps factor)')
    ap.add_argument('--mass-unit', type=float, default=1.0, help='code mass unit in Msun (default 1)')
    ap.add_argument('--length-unit', type=float, default=1.0, help='code length unit in pc (default 1)')
    ap.add_argument('--mbh', type=float, help='initial BH mass in code units (optional: also prints the '
                    'equivalent MdotGasAcc at that mass)')
    ap.add_argument('--duty', type=float, default=1.0, help='fractionGasAccTime (optional, default 1)')
    ap.add_argument('--tcycle', type=float, help='timeTotalCycleGasAcc in code units (optional)')
    ap.add_argument('--tend', type=float, default=float('inf'),
                    help='timeEndGasAcc in code units: accretion permanently off afterwards (optional)')
    ap.add_argument('--timeTotal', type=float, help='total simulation time in code units (optional: '
                    'prints the final BH mass from gas accretion alone)')
    a = ap.parse_args()

    if not (0 < a.eps < 1):
        ap.error('eps must be between 0 and 1')
    if not (0 <= a.duty <= 1):
        ap.error('duty must be between 0 and 1')

    # code units (G = 1)
    mass_unit   = a.mass_unit * MSUN
    length_unit = a.length_unit * PC
    vel_unit    = math.sqrt(G * mass_unit / length_unit)
    time_unit   = length_unit / vel_unit

    # Eddington (Salpeter) timescales
    t_edd = SIGMA_T * C_LIGHT / (4 * math.pi * G * M_P)                  # [s]
    growth_factor = (1.0 if a.no_radiative_loss else (1 - a.eps)) / a.eps
    rate_cgs = a.fedd * growth_factor / t_edd                           # Mdot_BH / M_BH [1/s]
    rate_code = rate_cgs * time_unit

    print('Code units (G=1): mass = %g Msun, length = %g pc' % (a.mass_unit, a.length_unit))
    print('  velocity unit  = %.6g km/s' % (vel_unit / 1e5))
    print('  time unit      = %.6g Myr' % (time_unit / YR / 1e6))
    print('  speedOfLight   = %.6g   (code units, for the .ini file)' % (C_LIGHT / vel_unit))
    print()
    print('f_Edd = %g, eps = %g, %s' % (a.fedd, a.eps,
          'Mdot_BH = Mdot_acc' if a.no_radiative_loss else 'Mdot_BH = (1-eps) Mdot_acc'))
    print('  t_Edd = sigma_T c / (4 pi G m_p) = %.4g Myr' % (t_edd / YR / 1e6))
    if rate_cgs > 0:
        print('  e-folding time of M_BH  = %.4g Myr = %.6g code units' % (1 / rate_cgs / YR / 1e6, 1 / rate_code))
    print()
    print('  MdotGasOverMbh = %.6g' % rate_code)

    if a.mbh is not None:
        print()
        print('At Mbh = %g (code units):' % a.mbh)
        print('  equivalent constant rate MdotGasAcc = %.6g  (code units)' % (rate_code * a.mbh))
        print('  = %.4g Msun/yr' % (rate_cgs * a.mbh * mass_unit / MSUN * YR))
        # suggested timestep limit with the default epsMbh = 0.01
        print('  with epsMbh = 0.01 the timestep during accretion is <= %.4g code units' % (0.01 / rate_code)
              if rate_code > 0 else '')

    if a.timeTotal is not None:
        # total active time over [0, min(timeTotal, tend)], with the cycle starting with an active phase
        t_lim = min(a.timeTotal, a.tend)
        if a.tcycle:
            ton = a.tcycle * a.duty
            n = math.floor(t_lim / a.tcycle)
            t_active = n * ton + min(t_lim - n * a.tcycle, ton)
        else:
            t_active = t_lim * (1.0 if a.duty >= 1 else float('nan'))
        print()
        print('Over timeTotal = %g code units (%.4g Myr):' % (a.timeTotal, a.timeTotal * time_unit / YR / 1e6))
        if math.isnan(t_active):
            print('  (give --tcycle to compute the active time when duty < 1)')
        else:
            factor = math.exp(rate_code * t_active)
            print('  active accretion time = %.6g code units' % t_active)
            print('  Mbh growth factor from gas alone = %.6g' % factor)
            if a.mbh is not None:
                print('  final Mbh from gas alone = %.6g' % (a.mbh * factor))


if __name__ == '__main__':
    main()
