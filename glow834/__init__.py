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


def reset_cglow(jmax=None) -> None:
    global __CGLOW_INIT__
    if jmax is None:
        jmax = cglow.jmax

    # Deallocate all allocatble cglow arrays
    fortran.cglow_release()

    # Re-run cglow_init
    __CGLOW_INIT__ = False
    init_cglow(jmax)


def get_dataset() -> Dataset:
    from .interface import ds
    return ds


def set_egrid(ds: Dataset) -> None:
    'Initialize E and dE in both fortran.cglow and ds.'
    ds.E.data, ds.dE.data = fortran.wrap_egrid()
