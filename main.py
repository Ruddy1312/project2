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

grid = grid(20,20*1.67,4, 1028)


shape= np.shape(grid)
poly = unipol(3)
print( poly.roots() )

#R, G, B= interpolateColours(poly.roots() , [ '5bcefa' , 'f5a9b8', 'ffffff'])

trans = [ '5bcefa' , 'f5a9b8', 'ffffff']
rainbow= ['ff69b4',  'ff0000','ff8e00', 'ffff00', '008e00', '00c0c0', '400098', '8e008e']


#image = CtoColour( R(grid) )
#image= CtoColour(np.transpose([ R(grid), G(grid),B(grid) ], [1,2,0]))

#image = CtoColour( np.exp(grid) )

from newton import newton, slownewton, findroots

from fun import Wp, dWp, logGamma, logGammadot


p8 = unipol(8)
#p8 = np.polynomial.Polynomial.fromroots( [ (1+1j),(1-1j),(-1+1j),(-1-1j),(1),(-1),(0+1j),(0-1j) ] )

#these are some of the roots of log(Gamma(z))
#note that my root finding algorithm found some of them
#but not their complex conjugates 
logGammaroots = [
         1,
         2,
         -1.62665992489826-0.46921805381744547j,
         -1.62665992489826+0.46921805381744547j,
         4.213486149500051+4.253693352179767j,
         4.213486149500051-4.253693352179767j,
         -3.14358088834998,
         -3.955294284858598]


R, G, B = interpolateColours( logGammaroots , rainbow)
Cimage = slownewton(grid, logGamma, logGammadot, 17, 2.3112)


#Cimage = slownewton(grid, p8, p8.deriv(), 18, 2.033)
#Cimage = slownewton(grid, Wp(p8), dWp(p8), 8,1.712)




#Cimage= slownewton(grid, poly, poly.deriv(), 11, 1)

image = arraytoIm(Cimage, R, G, B)
#image = arraytoIm(grid, R, G, B)


plt.imshow(image)


# i would try saving images just by typing cv2.imwrite in console
# it turns out cv2 uses a different colour format than rgb
# see below
def save(filename):
    cv2.imwrite(filename, cv2.cvtColor(image, cv2.COLOR_RGB2BGR))
    

