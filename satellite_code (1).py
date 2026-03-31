#Satellite Archived Data
#Can be useful for gathering satellite imagery that is a visual image that can be used to compare to other data 

#Imports
from datetime import datetime
import metpy.calc as mpcalc
from metpy.plots import declarative
from metpy.units import units
import numpy as np
from siphon.catalog import TDSCatalog
import xarray as xr

#Data
date = datetime.utcnow()
region = 'CONUS'
channel = 13
satellite = 'east'
data_url =(f'https://thredds.ucar.edu/thredds/catalog/satellite/goes/{satellite}/products/'f'CloudAndMoistureImagery/{region}/Channel{channel:02d}/'f'{date:%Y%m%d}/catalog.xml')
cat = TDSCatalog(data_url)
dataset = cat.datasets.filter_time_nearest(date, regex=r'_s(?P<strptime>\d{13})', strptime='%Y%j%H%M%S')
ds = dataset.remote_access(use_xarray=True)
if channel == 13:ds['Sectorized_CMI'].values = np.sqrt(ds['Sectorized_CMI'].values)
vtime = ds.time.values.astype('datetime64[ms]').astype('O')

#Plotting
img = declarative.ImagePlot()
img.data = ds
img.field = 'Sectorized_CMI'
img.colormap = 'Greys'
panel = declarative.MapPanel()
panel.layers = ['coastline', 'borders', 'states']
panel.left_title = f'GOES East VIS Channel {channel:02d}'
panel.right_title = f'Valid Time: {vtime} UTC'
panel.plots = [img]
pc = declarative.PanelContainer()
pc.size = (15, 15)
pc.panels = [panel]
pc.show()

