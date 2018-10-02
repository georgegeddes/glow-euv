#!/usr/bin/env python
'''glowbasic.py: a port of glowbasic.f90 to python for testing
purposes'''
from glow834 import init_cglow, set_egrid, get_dataset, reset_cglow, set_standard_switches
from glow834.fortran import cglow as cg, mzgrid, maxt, glow, conduct, wrap_egrid
from numpy import zeros
import os


def loop(JMAX) -> None:
    print("Enter date, UT, lat, lon, F107a, F107, F107p, Ap, Ef, Ec")
    try:
        (cg.idate, cg.ut, cg.glat, cg.glong, cg.f107a,
         cg.f107, cg.f107p, cg.ap, cg.ef, cg.ec) = \
             map(float, input().split())
    except (ValueError, EOFError):
        raise StopIteration()
    # !
    # ! Calculate local solar time:
    # !
    stl = (cg.ut/3600. + cg.glong/15.) % 24
    # !
    # ! Call MZGRID to use MSIS/NOEM/IRI inputs on default altitude grid:
    # !
    cwd = os.getcwd()
    os.chdir(cg.data_dir.tolist().strip())

    IRI90_DIR = 'iri90/'

    (cg.z, cg.zo, cg.zo2, cg.zn2, cg.zns, cg.znd, cg.zno, cg.ztn,
     cg.zun, cg.zvn, cg.ze, cg.zti, cg.zte, cg.zxden) = \
        mzgrid(cg.jmax, cg.nex, cg.idate, cg.ut, cg.glat, cg.glong,
               stl, cg.f107a, cg.f107, cg.f107p, cg.ap, IRI90_DIR)

    os.chdir(cwd)

    # !
    # ! Call MAXT to put auroral electron flux specified by namelist input into phitop array:
    # !
    cg.phitop[:] = 0.
    if cg.ef > 0.001 and cg.ec > 1:
        cg.phitop[:] = maxt(cg.ef, cg.ec, cg.ener, ds.dE, cg.itail,
                         cg.fmono, cg.emono)

    # !
    # ! Fill altitude array, converting to cm:
    # !
    cg.zz = cg.z * 1.e5     # ! km to cm at all jmax levels
    # ! call GLOW to calculate ionized and excited species, airglow emission rates,
    # ! and vertical column brightnesses:
    # !
    glow()
    # !
    # ! Call CONDUCT to calculate Pederson and Hall conductivities:
    # !
    pedcond = zeros((JMAX,), cg.z.dtype)
    hallcond = pedcond.copy()
    for j in range(JMAX):
        pedcond[j], hallcond[j] = conduct(cg.glat, cg.glong, cg.z[j], cg.zo[j], cg.zo2[j], cg.zn2[j], cg.zxden[3,j], cg.zxden[6,j], cg.zxden[7,j], cg.ztn[j], cg.zti[j], cg.zte[j])

    # Output section:
    fmt = ' {: 7d}' + ''.join(['{:8.1f}'] * 9)
    print(fmt.format(*(v.tolist() for v in [cg.idate, cg.ut, cg.glat,
                                            cg.glong, cg.f107a,
                                            cg.f107, cg.f107p, cg.ap,
                                            cg.ef, cg.ec])))
    print('   Z     Tn       O        N2        NO      Ne(in)    Ne(out)  Ionrate      O+       O2+      NO+       N(2D)    Pederson   Hall')
    fmt = ' {:5.1f}{:5.0f}.' + ''.join(['{:10.2E}'] * 12)
    for vals in zip(cg.z, cg.ztn, cg.zo, cg.zn2, cg.zno, cg.ze,
                    cg.ecalc, cg.tir, cg.zxden[2, :], cg.zxden[5, :], cg.zxden[6, :], cg.zxden[9, :], pedcond, hallcond):
        print(fmt.format(*vals))
    print('   Z      3371    4278    5200    5577    6300    7320   10400    3644    7774    8446    3726    LBH     1356    1493    1304')
    fmt = ' {:5.1f}' + ''.join(['{:8.2f}'] * 15)
    for vals in zip(cg.z, *cg.zeta[:15, :]):
        print(fmt.format(*vals))
    import matplotlib.pyplot as plt
    get_dataset().zxden.plot(y='z', hue='species')
    plt.show()


def main() -> None:
    set_standard_switches()
    # !
    # ! Set number of altitude levels:
    # !
    JMAX = 102
    # !
    # ! Call CGLOW_INIT (module CGLOW) to set array dimensions and allocate use-associated variables:
    # ! (This was formerly done using common blocks, including common block /cglow/.)
    # !
    init_cglow(JMAX)
    # !
    # ! Call EGRID to set up electron energy grid:
    # !
    wrap_egrid()
    
    for instance in range(1000):
        try:
            loop(JMAX)
        except StopIteration:
            break

        reset_cglow()


if __name__ == '__main__':
    main()
