#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Mar 23 09:07:42 2026

@author: lexfodrowski
"""

from goes2go import GOES
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature


G = GOES().latest()

#Create the projection
fig, ax = plt.subplots(subplot_kw={'projection': G.rgb.crs})

#Plot true color RBG

ax.imshow(G.rgb.TrueColor(), **G.rgb.imshow_kwargs)
#Add coastines
ax.coastlines(resolution='50m', color='white', linewidth=1)

plt.show()

#multi-product plot (GOES-19)

G19 = GOES(satellite=19).latest()

products_list = [
    "WaterVapor",
    "Ash",
    "Dust",
    "NaturalColor",
]
us_extent = [-125,-66,22,50]
map_proj = ccrs.LambertConformal(central_longitude=-96, central_latitude=39)
fig, axes = plt.subplots(1, 4, figsize=[20, 7], subplot_kw={'projection': map_proj})

for p_name, ax18 in zip(products_list, axes):
    nc = getattr(G19.rgb, p_name)()
    
    kwargs = G19.rgb.imshow_kwargs.copy()
    
    kwargs.pop('transform', None)
    
    ax18.imshow(nc, transform=G19.rgb.crs, **kwargs)
    ax18.set_extent(us_extent, crs=ccrs.PlateCarree())
    
    
    ax18.coastlines(resolution='50m', color='white', linewidth=1)
    ax18.add_feature(cfeature.BORDERS, color='white', linewidth=0.5)
    ax18.add_feature(cfeature.STATES, edgecolor='white', linewidth=0.3, alpha=0.6)
   
    ax18.set_title(f"GOES-EAST: {p_name}", loc="left", fontweight='bold')
    ax18.axis('off')


plt.subplots_adjust(wspace=0.02)
plt.show()