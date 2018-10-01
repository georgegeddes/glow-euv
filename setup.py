from numpy.distutils.core import Extension, setup


glow = Extension(
    name="glow834.fortran",
    sources = [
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
        "wrap_egrid.f90",
    ],
)


setup(
    name='glow834',
    ext_modules=[glow],
    packages=['glow834'],
    package_data={'glow834': ['data/*.dat', 'data/iri90/*.asc']},
)
