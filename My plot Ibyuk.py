#!/usr/bin/env python
# coding: utf-8

# In[8]:


import numpy as np
import matplotlib.pyplot as plt
from impdar.lib import load

get_ipython().run_line_magic('matplotlib', 'inline')


# In[ ]:


from impar.lib import 


# In[23]:


# Load the data and plot the entire image

dat = load.load('mat',['./Desktop/pingo-data/ibyuk/Project4_Line11_interpolated.h5'])[0]

plt.figure()
plt.imshow(dat.data,vmin=-.1,vmax=.1)


# In[10]:


# Get an individual trace (vertical column) and plot that against the two-way travel time

trace = dat.data[:,250]
time = dat.travel_time

plt.figure()
plt.plot(time,trace)
plt.xlabel('two-way travel time (usec)')


# In[11]:


# Plot the along-track coordinates (x and y distance that we walked)

x = dat.x_coord
y = dat.y_coord
d = dat.dist*1000 # saved in km by default so switch to meters

plt.figure()
plt.scatter(x,y,c=d)
plt.colorbar(label='Distance (m)')
plt.axis('equal')


# In[12]:


# Replot the image, now in terms of along-track distance (x-axis) and "approximate" depth (y-axis)

plt.figure()
plt.pcolormesh(dat.dist*1e3,dat.travel_time*169/2.,dat.data,vmin=-.1,vmax=.1)
plt.ylabel('Approximate Depth (m)')
plt.xlabel('Distance (m)')
plt.gca().invert_yaxis()


# In[13]:


# Plot the elevation of the instrument along the survey line

plt.figure()
plt.scatter(x,y,c=dat.elev)
plt.colorbar(label='Elevation (m)')
plt.axis('equal')


# In[14]:


# Correct the image for elevation and plot it elevation-corrected

dat.elev_correct() # ImpDAR function


# In[15]:


plt.figure()
plt.pcolormesh(dat.dist*1e3,dat.elevation,dat.data[:,:-1],vmin=-1,vmax=1,cmap='seismic')
plt.ylabel('Elevation (m)')
plt.xlabel('Along-Track Distance (m)')
plt.ylim(-60,50)


# In[20]:


plt.figure()
plt.pcolormesh(dat.dist*1e3,dat.elevation,dat.data[:,:-1],vmin=-2,vmax=2,cmap='seismic')
plt.ylabel('Elevation (m)')
plt.xlabel('Along-Track Distance (m)')
plt.ylim(-60,50)


# In[ ]:




