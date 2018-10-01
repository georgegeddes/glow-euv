from os import path
from .fortran import cglow


__all__ = ['cglow']


# Check that jmax is set before we call cglow_init
if not cglow.jmax:
    raise ImportError('Set cglow.jmax first!')

# Initialize variables
cglow.cglow_init()


# Set data_dir and make sure it is space-padded
cglow.data_dir.put(0, path.join(path.dirname(__file__), 'data', ' '*1024))
