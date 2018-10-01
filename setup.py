import os
import setuptools
from numpy.distutils.core import Extension, setup


# GLOW fortran extension
glow = Extension(
    name="glow834.fortran",
    sources = [os.path.join('src', 'GLOW', file) for file in [
        "cglow.f90",
        "glow.f90",
        "bands.f90",
        "conduct.f90",
        "egrid.f90",
        "ephoto.f90",
        "etrans.f90",
        "exsect.f",
        "fieldm.f",
        "gchem.f90",
        "geomag.f90",
        "maxt.f90",
        "mzgrid.f90",
        "qback.f90",
        "rcolum.f90",
        "snoem.f90",
        "snoemint.f90",
        "solzen.f90",
        "ssflux.f90",
        "iri90.f",
        "nrlmsise00.f",
    ]] + [os.path.join('src', 'tweaks', file) for file in [
        "wrap_egrid.f90",
        "cglow_release.f90"
    ]],
)


def listfiles(path):
    return [os.path.join(path, file) for file in os.listdir(path)]


setup(
    name='glow834',

    ext_modules=[glow],
    packages=['glow834'],
    scripts=['glowbasic.py'],
    data_files=[
        ('glow834/data/', listfiles('src/GLOW/data')),
        ('glow834/data/iri90/', listfiles('src/GLOW/data/iri90')),
    ],

    setup_requires=['numpy'],
    install_requires=['numpy', 'xarray'],
    zip_safe=False,
    test_suite='glow834.test',
)
