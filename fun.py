#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 00:37:08 2026

@author: Ruddy
"""

import numpy as np
import numpy.random as nr
import scipy as sp

recGamma= lambda z: 1/sp.special.gamma(z)
recGammadot = lambda z: sp.special.digamma(z)/sp.special.gamma(z)


logGamma   = lambda z : np.log( sp.special.gamma(z) )
logGammadot= lambda z : sp.special.digamma(z)



W = lambda z: sp.special.lambertw(z)
dW = lambda z: W(z)/ ( z*W(z) + z )



def Wp(polynomial):
    return lambda z: W( polynomial(z) )

def dWp(polynomial):
    return lambda z: dW( polynomial(z) )* polynomial.deriv()(z)

