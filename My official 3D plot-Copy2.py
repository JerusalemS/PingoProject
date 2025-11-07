#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np
import matplotlib.pyplot as plt
from impdar.lib import load



# In[2]:


dat = load.load('mat',['./Desktop/pingo-data/ibyuk/Project4_Line11_interpolated.h5'])[0]

dat_two = load.load('mat',['./Desktop/pingo-data/ibyuk/Project3_Line17_interpolated.h5'])[0]


# In[3]:


# Get an individual trace (vertical column) and plot that against the two-way travel time

trace = dat.data[:,250]
time = dat.travel_time

trace_two = dat_two.data[:,250]
time_two = dat_two.travel_time

x = dat.x_coord
y = dat.y_coord
d = dat.dist*1000 # saved in km by default so switch to meters


x_t = dat_two.x_coord
y_t = dat_two.y_coord
d_t = dat_two.dist*1000 # saved in km by default so switch to meters


plt.figure()
plt.scatter(x,y,c=d)
plt.colorbar(label='Distance (m)')
plt.axis('equal')

plt.figure()
plt.scatter(x_t,y_t,c=d_t)
plt.colorbar(label='Distance (m)')
plt.axis('equal')


# In[4]:


# Replot the image, now in terms of along-track distance (x-axis) and "approximate" depth (y-axis)
plt.figure()
plt.pcolormesh(dat.dist*1e3,dat.travel_time*169/2.,dat.data,vmin=-.1,vmax=.1)
plt.ylabel('Approximate Depth (m)')
plt.xlabel('Distance (m)')
plt.gca().invert_yaxis()


plt.figure()
plt.pcolormesh(dat_two.dist*1e3,dat_two.travel_time*169/2.,dat_two.data,vmin=-.1,vmax=.1)
plt.ylabel('Approximate Depth (m)')
plt.xlabel('Distance (m)')
plt.gca().invert_yaxis()


# In[5]:


plt.figure()
plt.scatter(x,y,c=dat.elev)
plt.colorbar(label='Elevation (m)')
plt.axis('equal')

plt.figure()
plt.scatter(x_t,y_t,c=dat_two.elev)
plt.colorbar(label='Elevation (m)')
plt.axis('equal')


# In[6]:


# Correct the image for elevation and plot it elevation-corrected

dat.elev_correct() # ImpDAR function


# In[7]:


plt.figure()
plt.pcolormesh(dat.dist*1e3,dat.elevation,dat.data[:,:-1],vmin=-2,vmax=2,cmap='seismic')
plt.ylabel('Elevation (m)')
plt.xlabel('Along-Track Distance (m)')
plt.ylim(-60,50)


# In[8]:


dat_two.elev_correct() # ImpDAR function

plt.figure()
plt.pcolormesh(dat_two.dist*1e3,dat_two.elevation,dat_two.data[:,:-1],vmin=-2,vmax=2,cmap='seismic')
plt.ylabel('Elevation (m)')
plt.xlabel('Along-Track Distance (m)')
plt.ylim(-60,50)


# In[9]:


fig = plt.figure(figsize=(10,10))

# Have matplotlib guess at which layers should be on top of which?
computed_zorder=False
# Camera angle
azim = 85
elev = 15

ax = plt.subplot(projection='3d',computed_zorder=computed_zorder,
                 azim=azim,elev=elev)

fig.canvas.show()


# In[10]:


import matplotlib.pyplot as plt
import matplotlib.colors

# Domains
# (subset to a smaller size if you have issue with lagginess)
# (can also change rstride/cstride below I believe)
x = dat.x_coord
y = dat.y_coord
z = dat.elevation
color_dimension = dat.data   # change to desired fourth dimension

# convert to 2d matrices
X, Z = np.meshgrid(x, z)    # 50x50
Y, Z = np.meshgrid(y, z)    # 50x50

# colorbar limits
clim = 2e-5
minn, maxx = -clim,clim
# Normalize colorbar
norm = matplotlib.colors.Normalize(minn, maxx)
# create a mappable to which data will be assigned
m = plt.cm.ScalarMappable(norm=norm, cmap='Greys_r')
# assign with an empty array
m.set_array([])
# assign with colors
fcolors = m.to_rgba(color_dimension)


# In[11]:


import matplotlib.pyplot as plt
import matplotlib.colors

# Domains
# (subset to a smaller size if you have issue with lagginess)
# (can also change rstride/cstride below I believe)
x_t = dat_two.x_coord
y_t = dat_two.y_coord
z_t = dat_two.elevation
color_dimension = dat_two.data   # change to desired fourth dimension

# convert to 2d matrices
X_t, Z_t = np.meshgrid(x_t, z_t)    # 50x50
Y_t,Z_t = np.meshgrid(y_t, z_t)    # 50x50

# colorbar limits
clim = 2e-5
minn, maxx = -clim,clim
# Normalize colorbar
norm = matplotlib.colors.Normalize(minn, maxx)
# create a mappable to which data will be assigned
m_t = plt.cm.ScalarMappable(norm=norm, cmap='Greys_r')
# assign with an empty array
m_t.set_array([])
# assign with colors
fcolors = m_t.to_rgba(color_dimension)


# In[11]:


import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors

get_ipython().run_line_magic('matplotlib', 'inline')

# Domains
x = dat.x_coord#[::5]
y = dat.y_coord#[::5]
z = dat.elevation#[::10]
color_dimension = dat.data#[::10,::5]   # change to desired fourth dimension

# convert to 2d matrices
X, Z = np.meshgrid(x, z)    
Y, Z = np.meshgrid(y, z)    

# colorbar limits
clim = 2e-5
minn, maxx = -clim, clim

# Normalize colorbar
norm = matplotlib.colors.Normalize(minn, maxx)

# create a mappable to which data will be assigned
m = plt.cm.ScalarMappable(norm=norm, cmap='Greys_r')
m.set_array(color_dimension)

# create the 3D plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(X, Y, Z, rstride=20, cstride=2, facecolors=m.to_rgba(color_dimension), shade=False)

# set labels and title
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
plt.title('3D Plot')

# add colorbar
#fig.colorbar(m, shrink=0.5, aspect=5)

# display the plot
plt.show()


# In[12]:


import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors


get_ipython().run_line_magic('matplotlib', 'inline')

# Domains
x_t = dat_two.x_coord#[::5]
y_t = dat_two.y_coord#[::5]
z_t = dat_two.elevation#[::10]
color_dimension = dat_two.data#[::10,::5]   # change to desired fourth dimension

# convert to 2d matrices
X_t, Z_t = np.meshgrid(x_t, z_t)    
Y_t, Z_t = np.meshgrid(y_t, z_t)    

# colorbar limits
clim = 2e-5
minn, maxx = -clim, clim

# Normalize colorbar
norm = matplotlib.colors.Normalize(minn, maxx)

# create a mappable to which data will be assigned
m_t = plt.cm.ScalarMappable(norm=norm, cmap='Greys_r')
m_t.set_array(color_dimension)

# create the 3D plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(X_t, Y_t, Z_t, rstride=20, cstride=2, facecolors=m_t.to_rgba(color_dimension), shade=False)

# set labels and title
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
plt.title('3D Plot')

# add colorbar
#fig.colorbar(m, shrink=0.5, aspect=5)

# display the plot
plt.show()


# In[13]:


import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors


get_ipython().run_line_magic('matplotlib', 'inline')

# Domains
x_t = dat_two.x_coord#[::5]
y_t = dat_two.y_coord#[::5]
z_t = dat_two.elevation#[::10]
color_dimension = dat_two.data#[::10,::5]   # change to desired fourth dimension

# convert to 2d matrices
X_t, Z_t = np.meshgrid(x_t, z_t)    
Y_t, Z_t = np.meshgrid(y_t, z_t)    

# Domains
x = dat.x_coord#[::5]
y = dat.y_coord#[::5]
z = dat.elevation#[::10]
color_dimension = dat.data#[::10,::5]   # change to desired fourth dimension

# convert to 2d matrices
X, Z = np.meshgrid(x, z)    
Y, Z = np.meshgrid(y, z)    

# colorbar limits
clim = 2e-5
minn, maxx = -clim, clim

# Normalize colorbar
norm = matplotlib.colors.Normalize(minn, maxx)

# create a mappable to which data will be assigned
m_t = plt.cm.ScalarMappable(norm=norm, cmap='Greys_r')
m_t.set_array(color_dimension)

m = plt.cm.ScalarMappable(norm=norm, cmap='Greys_r')
m.set_array(color_dimension)


# create the 3D plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(X, Y, Z, rstride=20, cstride=2, facecolors=m.to_rgba(color_dimension), shade=False)
ax.plot_surface(X_t, Y_t, Z_t, rstride=20, cstride=2, facecolors=m_t.to_rgba(color_dimension), shade=False)

# set labels and title
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
plt.title('3D Plot')

# add colorbar
#fig.colorbar(m, shrink=0.5, aspect=5)

# display the plot
plt.show()


# In[ ]:


pip install vtk


# In[ ]:


import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors
import vtk
from vtk.util.numpy_support import numpy_to_vtk

# Domains
x = dat.x_coord[::5]
y = dat.y_coord[::5]
z = dat.elevation[::10]
color_dimension = dat.data[::10,::5]   # change to desired fourth dimension

# convert to 2d matrices
X, Z = np.meshgrid(x, z)    
Y, Z = np.meshgrid(y, z)    

# colorbar limits
clim = 2e-5
minn, maxx = -clim, clim

# Normalize colorbar
norm = matplotlib.colors.Normalize(minn, maxx)

# create a mappable to which data will be assigned
m = plt.cm.ScalarMappable(norm=norm, cmap='Greys_r')
m.set_array(color_dimension)

# create the 3D plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(X, Y, Z, rstride=20, cstride=2, facecolors=m.to_rgba(color_dimension), shade=False)

# set labels and title
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
plt.title('3D Plot')

# add colorbar
#fig.colorbar(m, shrink=0.5, aspect=5)

# Save the 3D plot data in VTK format
points = vtk.vtkPoints()
points.SetData(numpy_to_vtk(np.column_stack((X.flatten(), Y.flatten(), Z.flatten())), deep=True))
polydata = vtk.vtkPolyData()
polydata.SetPoints(points)
writer = vtk.vtkPolyDataWriter()
writer.SetFileName('3d_plot.vtk')
writer.SetInputData(polydata)
writer.Write()

# display the plot
plt.show()


# In[ ]:


pip install plotly


# In[ ]:





# In[ ]:


pip install mayavi


# In[ ]:


pip install configobj


# In[ ]:


import numpy as np
from mayavi import mlab

# Domains
x_t = dat_two.x_coord  # [::5]
y_t = dat_two.y_coord  # [::5]
z_t = dat_two.elevation  # [::10]
color_dimension = dat_two.data  # [::10,::5]   # change to desired fourth dimension

# convert to 2d matrices
X_t, Z_t = np.meshgrid(x_t, z_t)    
Y_t, Z_t = np.meshgrid(y_t, z_t)    

# colorbar limits
clim = 2e-5
minn, maxx = -clim, clim

# Normalize colorbar
color_dimension_norm = np.clip(color_dimension, minn, maxx)
color_dimension_norm = (color_dimension_norm - minn) / (maxx - minn)

color_dimension_norm = np.pad(color_dimension_norm, ((0, 1), (0, 0)), mode='constant', constant_values=0)

# Verify the new shape
print(f"color_dimension_norm shape: {color_dimension_norm.shape}")

# create the 3D plot
fig = mlab.figure(size=(800, 600))
surface = mlab.mesh(X_t, Y_t, Z_t, scalars=color_dimension_norm, colormap='pink')

mlab.xlabel('X')
mlab.ylabel('Y')
mlab.zlabel('Z')
mlab.title('3D Plot')

# add colorbar
#mlab.colorbar(surface, title='Color Dimension', orientation='vertical')

# display the plot
mlab.show()


# In[ ]:


print(f"X_t shape: {X_t.shape}")
print(f"Y_t shape: {Y_t.shape}")
print(f"Z_t shape: {Z_t.shape}")
print(f"color_dimension shape: {color_dimension.shape}")
print(f"color_dimension_norm shape: {color_dimension_norm.shape}")


# In[10]:


import numpy as np
from mayavi import mlab

# Domains
x = dat.x_coord#[::5]
y = dat.y_coord#[::5]
z = dat.elevation#[::10]
color_dimension = dat.data#[::10,::5]   # change to desired fourth dimension

# convert to 2d matrices
X, Z = np.meshgrid(x, z)    
Y, Z = np.meshgrid(y, z)    

# colorbar limits
clim = 2e-5
minn, maxx = -clim, clim

# Normalize colorbar
color_dimension_norm = np.clip(color_dimension, minn, maxx)
color_dimension_norm = (color_dimension_norm - minn) / (maxx - minn)

color_dimension_norm = np.pad(color_dimension_norm, ((0, 1), (0, 0)), mode='constant', constant_values=0)

# Verify the new shape
print(f"color_dimension_norm shape: {color_dimension_norm.shape}")

# create the 3D plot
fig = mlab.figure(size=(800, 600))
surface = mlab.mesh(X, Y, Z, scalars=color_dimension_norm, colormap= 'viridis')

# set labels and title
mlab.xlabel('X')
mlab.ylabel('Y')
mlab.zlabel('Z')
mlab.title('3D Plot')

# add colorbar
#mlab.colorbar(surface, title='Color Dimension', orientation='vertical')

# display the plot
mlab.show()


# In[ ]:





# In[ ]:


import numpy as np
from mayavi import mlab


# Domains
x_t = dat_two.x_coord#[::5]
y_t = dat_two.y_coord#[::5]
z_t = dat_two.elevation#[::10]
color_dimension = dat_two.data#[::10,::5]   # change to desired fourth dimension

# convert to 2d matrices
X_t, Z_t = np.meshgrid(x_t, z_t)    
Y_t, Z_t = np.meshgrid(y_t, z_t)    

# Domains
x = dat.x_coord#[::5]
y = dat.y_coord#[::5]
z = dat.elevation#[::10]
color_dimension = dat.data#[::10,::5]   # change to desired fourth dimension

# convert to 2d matrices
X, Z = np.meshgrid(x, z)    
Y, Z = np.meshgrid(y, z)    

# colorbar limits
clim = 2e-5
minn, maxx = -clim, clim

# Normalize colorbar

color_dimension_norm = (color_dimension - minn) / (maxx - minn)
color_dimension_norm = np.pad(color_dimension_norm, ((0, 1), (0, 0)), mode='constant', constant_values=0)

# create the 3D plot

fig = mlab.figure(size=(800, 600))
surface = mlab.mesh(X_t, Y_t, Z_t, colormap='Spectral')
surface = mlab.mesh(X, Y, Z, colormap='Spectral')



# set labels and title
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
plt.title('Combined 3D Plot')


# display the plot
mlab.show()


# In[13]:


import numpy as np
from mayavi import mlab


# Domains
x_t = dat_two.x_coord#[::5]
y_t = dat_two.y_coord#[::5]
z_t = dat_two.elevation#[::10]
color_dimension = dat_two.data#[::10,::5]   # change to desired fourth dimension

# convert to 2d matrices
X_t, Z_t = np.meshgrid(x_t, z_t)    
Y_t, Z_t = np.meshgrid(y_t, z_t)    

# Domains
x = dat.x_coord#[::5]
y = dat.y_coord#[::5]
z = dat.elevation#[::10]
color_dimension = dat.data#[::10,::5]   # change to desired fourth dimension

# convert to 2d matrices
X, Z = np.meshgrid(x, z)    
Y, Z = np.meshgrid(y, z)    

# colorbar limits
clim = 2e-5
minn, maxx = -clim, clim

# Normalize colorbar

color_dimension_norm = (color_dimension - minn) / (maxx - minn)
color_dimension_norm = np.pad(color_dimension_norm, ((0, 1), (0, 0)), mode='constant', constant_values=0)

# create the 3D plot

fig = mlab.figure(size=(800, 600))
surface = mlab.mesh(X_t, Y_t, Z_t, scalars=color_dimension_norm, colormap='pink')
surface = mlab.mesh(X, Y, Z, scalars=color_dimension_norm, colormap='Spectral')



# set labels and title
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
plt.title('Combined 3D Plot')


# display the plot
mlab.show()


# In[ ]:


import numpy as np
from mayavi import mlab


# Domains
x_t = dat_two.x_coord#[::5]
y_t = dat_two.y_coord#[::5]
z_t = dat_two.elevation#[::10]
color_dimension_two = dat_two.data#[::10,::5]   # change to desired fourth dimension

# convert to 2d matrices
X_t, Z_t = np.meshgrid(x_t, z_t)    
Y_t, Z_t = np.meshgrid(y_t, z_t)    

# Domains
x = dat.x_coord#[::5]
y = dat.y_coord#[::5]
z = dat.elevation#[::10]
color_dimension = dat.data#[::10,::5]   # change to desired fourth dimension

# convert to 2d matrices
X, Z = np.meshgrid(x, z)    
Y, Z = np.meshgrid(y, z)    

# colorbar limits
clim = 2e-5
minn, maxx = -clim, clim

# Normalize colorbar

color_dimension_norm = np.clip(color_dimension, minn, maxx)
color_dimension_norm = (color_dimension - minn) / (maxx - minn)

color_dimension_norm = np.pad(color_dimension_norm, ((0, 1), (0, 0)), mode='constant', constant_values=0)


color_dimension_normt = np.clip(color_dimension_two, minn, maxx)
color_dimension_normt = (color_dimension_two - minn) / (maxx - minn)

color_dimension_normt = np.pad(color_dimension_normt, ((0, 1), (0, 0)), mode='constant', constant_values=0)



# create the 3D plot

fig = mlab.figure(size=(800, 600))
surface = mlab.mesh(X_t, Y_t, Z_t, scalars=color_dimension_normt, colormap='Spectral')
surface = mlab.mesh(X, Y, Z, scalars=color_dimension_norm, colormap='Spectral')



# set labels and title
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
plt.title('Combined 3D Plot')


# display the plot
mlab.show()


# In[2]:


dat_two = load.load('mat',['./Desktop/pingo-data/ibyuk/Project3_Line17_interpolated_re-picked.h5'])[0]


# In[3]:


plt.figure()
plt.imshow(dat_two.data,cmap='Greys_r',vmin=-.1,vmax=.1,aspect='auto')
plt.plot(dat_two.picks.samp1[0]) # this is the one to use probably
plt.plot(dat_two.picks.samp2[0])
plt.plot(dat_two.picks.samp3[0])
#plt.ylim(500,250)


# In[ ]:




