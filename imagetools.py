#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 00:01:42 2026

@author: Ruddy
"""

import cv2
import numpy as np
import matplotlib.pyplot as plt
import complextools as c


def compose(functions):
    #this has to be the best helper function i have written
    #it allows me to make a list of operations to apply without needing to track brackets
    if len(functions)==2:
        return lambda x: functions[0]( functions[1](x) )
    else:
        return lambda x: functions[0]( compose( functions[1:] )(x) )


def CtoColour( array ):
    shape = np.shape(array)
    real, imag = array.real, array.imag
    
    #nom is the name for a part of the function that swollows the colour from imaginary numbers
    noise = np.empty(shape)
    nom = compose( [np.sqrt, 
                    np.log,
                    lambda x: x+1,
                    np.abs] )(imag)
    
    nom= np.where( np.abs(imag)>0.002, nom + noise, nom )
    
    output = np.array(256*((np.arctan( np.where( real>0, real, real/(nom*imag)  ) )) / (nom+ (np.pi/2))) ,
                      dtype=np.uint8)
    
    return output

def ColourtoC(array): #yes, this will map values near 255 to values near inf
                    #  we are okay with this 
    return np.tan((np.array( array, dtype=np.complex128 )/256)* (np.pi/2))


def hextoRGB( hexx ): 
    Rs , Gs, Bs = hexx[-6:-4],hexx[-4:-2], hexx[-2:]
    return int(Rs, 16), int(Gs,16), int(Bs,16)

def arraytoIm( array, R, G, B ):
    
    
    rgb = CtoColour( np.array([R(array), G(array), B(array)]) )
    
    # calling CtoColour sequentually(as bellow) results in the noise patern to be 
    # same each time. instead i 
    
    # red   = CtoColour( R(array))
    # green = CtoColour( G(array))
    # blue  = CtoColour( B(array))
    return np.transpose(rgb , [1,2,0])
    
    
    
    
    

print( hextoRGB("#123456") )

