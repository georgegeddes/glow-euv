from os import path
from setuptools import setup
from setuptools.command.build_ext import build_ext as _build_ext
from numpy.distutils.core import Extension


# GLOW fortran extension
glow = Extension(
    name="glow834.fortran",
    sources = [path.join('src', 'GLOW', file) for file in [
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
    ]] + [path.join('src', 'tweaks', file) for file in [
        "wrap_egrid.f90",
    ]],
)


# patch setuptools build_ext to build numpy Extension
# see, https://stackoverflow.com/questions/19919905/how-to-bootstrap-numpy-installation-in-setup-py
class build_ext(_build_ext):
    def finalize_options(self):
        _build_ext.finalize_options(self)
        __builtins__.__NUMPY_SETUP__ = False
        import numpy
        self.include_dirs.append(numpy.get_include())


setup(
    name='glow834',
    ext_modules=[glow],
    cmdclass={'build_ext': build_ext},
    packages=['glow834'],
    data_files=[
        ('glow834/data/', [
            'src/GLOW/data/ssflux_hint.dat',
            'src/GLOW/data/ssflux_euvac.dat',
            'src/GLOW/data/ephoto_xn2.dat',
            'src/GLOW/data/ephoto_xo.dat',
            'src/GLOW/data/snoem_eof.dat',
            'src/GLOW/data/ephoto_xo2.dat',
        ]),
        ('glow834/data/iri90/', [
            'src/GLOW/data/iri90/ursi14.asc',
            'src/GLOW/data/iri90/ursi15.asc',
            'src/GLOW/data/iri90/ccir20.asc',
            'src/GLOW/data/iri90/ursi13.asc',
            'src/GLOW/data/iri90/ursi17.asc',
            'src/GLOW/data/iri90/ccir15.asc',
            'src/GLOW/data/iri90/ccir16.asc',
            'src/GLOW/data/iri90/ursi16.asc',
            'src/GLOW/data/iri90/ccir21.asc',
            'src/GLOW/data/iri90/ccir11.asc',
            'src/GLOW/data/iri90/ccir12.asc',
            'src/GLOW/data/iri90/ccir17.asc',
            'src/GLOW/data/iri90/ursi11.asc',
            'src/GLOW/data/iri90/ccir13.asc',
            'src/GLOW/data/iri90/ursi22.asc',
            'src/GLOW/data/iri90/ursi18.asc',
            'src/GLOW/data/iri90/ursi12.asc',
            'src/GLOW/data/iri90/ursi21.asc',
            'src/GLOW/data/iri90/ccir19.asc',
            'src/GLOW/data/iri90/ursi20.asc',
            'src/GLOW/data/iri90/ccir14.asc',
            'src/GLOW/data/iri90/ccir18.asc',
            'src/GLOW/data/iri90/ursi19.asc',
            'src/GLOW/data/iri90/ccir22.asc',
        ]),
    ]
)
