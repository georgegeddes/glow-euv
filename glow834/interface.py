from xarray import Dataset, DataArray, Variable
from .fortran import cglow


__all__ = ['data']


try:
    # TODO: Fix z to be in km instead of cm
    ds = Dataset(coords={'z': ('z', cglow.zz, {'standard_name': 'altitude',
                                               'long_name': 'altitude',
                                               'units': 'cm'}),
                         'E': ('E', cglow.ener, {'long_name': 'energy',
                                                 'units': 'eV'})})
except ValueError:
    raise ImportError('cglow has not been initialized yet!')


data = ds
ds['dE'] = ('E', ds.E.data.copy(), {'units': 'eV',
                                    'comment': 'width of energy bin'})


density_attrs = {
    'long_name': 'number density',
    'units': 'cm-3',
}

# Neutral Densities
ds['O']  = Variable('z', cglow.zo,  density_attrs)
ds['O2'] = Variable('z', cglow.zo2, density_attrs)
ds['N2'] = Variable('z', cglow.zn2, density_attrs)
ds['NO'] = Variable('z', cglow.zno, density_attrs)

# Ion Densitites
ds['zxden'] = Variable(('species', 'z'), cglow.zxden, density_attrs)
ds['zxden'].attrs['comment'] = 'excited state and ion density'
ds.coords['species'] = ['O+(2P)', 'O+(2D)', 'O+(4S)',
                        'N+', 'N2+', 'O2+', 'NO+',
                        'N2(A)', 'N(2P)', 'N(2D)',
                        'O(1S)', 'O(1D)']

# Temperatures
temperature_attrs = {
    'long_name': 'temperature',
    'units': 'K',
}

ds['Tn'] = Variable('z', cglow.ztn, temperature_attrs)
ds['Tn'].attrs['comment'] = 'netural temperature'

ds['Ti'] = Variable('z', cglow.zti, temperature_attrs)
ds['Ti'].attrs['comment'] = 'ion temperature'

ds['Te'] = Variable('z', cglow.zti, temperature_attrs)
ds['Te'].attrs['comment'] = 'electron temperature'

# Emissions
ds['ver'] = Variable(('emission', 'z'), cglow.zeta, {
    'long_name': 'volume emission rate',
    'units': 'cm-3/s',
})

ds.coords['emission'] = ['3371', '4278', '5200', '5577', '6300',
                         '7320', '10400', '3644', '7774', '8446',
                         '3726', 'LBH', '1356', '1493', '1304', '834']

# Bands
ds['LBH_bands'] = Variable(("v'", 'z'), cglow.zlbh, ds.ver.attrs)
ds.LBH_bands.attrs['comment'] = "LBH (v', 0) band volume emission rate"
ds.coords["v'"] = ("v'", list(range(cglow.zlbh.shape[0])), {'comment': 'LBH upper state vibrational level.'})

# Vertical Column Brightness
ds['vcb'] = Variable('emission', cglow.vcb,
                     {'long_name': 'column brightness',
                      'units': 'R',
                      'comment': 'vertical column brightness',})

# Electron Flux
ds['phi0'] = Variable('E', cglow.phitop,
                      {'long_name': 'electron flux',
                       'comment': 'energetic electron flux into top of atmosphere',
                       'units': 'cm-2/s/eV',})

# Electron Heating
ds['eheat'] = Variable('z', cglow.eheat,
                       {'long_name': 'heating rate',
                        'units': 'eV/(cm3.s)',
                        'comment': 'ambient electron heating rate',})

ds['tez'] = Variable('z', cglow.tez,
                     {'long_name': 'energy deposition',
                      'units': 'eV/(cm3.s)',
                      'comment': 'total energetic electron energy deposition',})

# Solar Flux
ds['sflux'] = Variable('wave', cglow.sflux,
                       {'long_name': 'solar flux',
                        'units': 'photons / cm2 / s',
                        'comment': 'scaled solar flux'})
wave_attrs = {'long_name': 'wavelength',
              'units': 'Å'}
ds.coords['wave1'] = ('wave', cglow.wave1, wave_attrs)
ds.coords['wave1'].attrs['comment'] = 'longwave edge of solar flux wavelength range'
ds.coords['wave2'] = ('wave', cglow.wave2, wave_attrs)
ds.coords['wave1'].attrs['comment'] = 'shortwave edge of solar flux wavelength range'
