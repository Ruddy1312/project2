#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov 30 23:47:30 2026

@author: Ruddy
"""

import numpy as np
import numpy.polynomial as npp

from imagetools import hextoRGB, ColourtoC

def grid( height, width, center, vresolution ): # v for vertical
    
    hresolution = int( (width/height) * vresolution )

    real, imag = np.meshgrid( np.linspace(center.real - width/2, center.real + width/2, hresolution) ,
                             np.linspace(center.imag - height/2, center.imag + height/2,vresolution))
    
    return real + 1j*imag



def unipol( n ): #the name of this function comes from unity and polynomial
    #it is a polynomial whose roots are nth roots of unity
    #it is a polynomial in form X^n - 1
    array = np.zeros( [n+1] )
    array[0 ] = -1
    array[-1] =  1
    
    return npp.Polynomial( array )



def interp( x ,y ):
    # can you believe that numpy that has a polynomial library
    # does not have a function fro polynomial interpolation
    # there is Polynomial.fit which is a least squares fit to a polynomial
    # this is practical, but not what i want
    
    n = len(x)
    poly = npp.Polynomial( np.zeros( [n] ) )
    for i in range(n):
        roots = np.append(x[:i] , x[i+1:])
        p = npp.Polynomial.fromroots(roots)
        #want: c * p( x_i  ) = y_i
        c = y[ i ]/p( x[i] )
        poly += c * p
    
    return poly
    
        
        
        


def interpolateColours(roots, colours):
    reds  = []
    greens= []
    blues = []
    deg = len(roots)
    for i in range( deg ):
        r, g, b= hextoRGB( colours[i] )
        
        reds.append( ColourtoC( r) )
        greens.append(ColourtoC(g))
        blues.append(ColourtoC(b))
    
    #the polynomials get capital case
    Red   = interp( roots, reds )
    Green = interp( roots, greens )
    Blue  = interp( roots, blues )
    return Red, Green, Blue
    
