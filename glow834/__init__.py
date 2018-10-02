from os import path
from xarray import Dataset, DataArray, Variable
from . import fortran
from .fortran import cglow


__all__ = ['init_cglow', 'reset_cglow', 'get_dataset']


# Set the data directory
data_dir = path.join(path.dirname(__file__), 'data', '')
cglow.data_dir.put(0, '{: <1024s}'.format(data_dir))


__CGLOW_INIT__ = False


def init_cglow(jmax: int) -> None:
    'Initialize cglow variables.'
    global __CGLOW_INIT__
    if __CGLOW_INIT__:
        raise RuntimeError("cglow_init has already been called!")
    cglow.jmax = jmax
    cglow.cglow_init()
    __CGLOW_INIT__ = True


def release_cglow():
    global __CGLOW_INIT__

    # Deallocate all allocatable cglow arrays
    fortran.cglow_release()

    __CGLOW_INIT__ = False


def reset_cglow(jmax=None) -> None:
    if jmax is None:
        jmax = cglow.jmax

    release_cglow()

    init_cglow(jmax)


def get_dataset() -> Dataset:
    from .interface import ds
    return ds


def set_egrid(ds: Dataset) -> None:
    'Initialize E and dE in both fortran.cglow and ds.'
    ds.E.data, ds.dE.data = fortran.wrap_egrid()


def set_standard_switches() -> None:
    # !
    # ! Initialize standard switches:
    # !
    cglow.iscale = 1
    cglow.xuvfac = 3
    cglow.kchem = 4
    cglow.jlocal = 0
    cglow.itail = 0
    cglow.fmono = 0
    cglow.emono = 0


def runglow() -> None:
    'Make sure cglow.zz is set before running subroutine glow'
    cglow.zz = cglow.z * 1e5
    fortran.glow()
