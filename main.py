#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov 30 23:21:12 2026

@author: Ruddy
"""

import numpy as np
import cv2

import matplotlib.pyplot as plt
from complextools import grid , unipol, interpolateColours
from imagetools import CtoColour ,arraytoIm

testimage = cv2.imread( "image2.jpg" )

grid = grid(2.3,2.3,0, 500)
shape= np.shape(grid)
poly = unipol(3)
print( poly.roots() )

R, G, B= interpolateColours(poly.roots() , [ '5bcefa' , 'f5a9b8', 'ffffff'])



#image = CtoColour( R(grid) )
#image= CtoColour(np.transpose([ R(grid), G(grid),B(grid) ], [1,2,0]))

#image = CtoColour( np.exp(grid) )

from newton import newton, slownewton

Cimage= slownewton(grid, poly, poly.deriv(), 9, 1.88)

image = arraytoIm(Cimage, R, G, B)
#image = arraytoIm(grid, R, G, B)


plt.imshow(image)


# i would try saving images just by typing cv2.imwrite in console
# it turns out cv2 uses a different colour format than rgb
# see below
def save(filename):
    cv2.imwrite(filename, cv2.cvtColor(image, cv2.COLOR_RGB2BGR))
    

