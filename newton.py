#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 17:22:55 2026

@author: Ruddy
"""

import numpy as np


def newton( xzero, f, fd, n ):
    x = np.copy( xzero )
    
    res = lambda x : f(x)/( fd(x))
    
    for i in range(n):
        x -= res(x)
    return x


def slownewton(xzero, f, fd, n, c ):
    # the main problem i encounter is that newton method tends to converge too quickly
    # this limits how many repeating paterns you can have as after too many iterations
    # you will just get the usual newton fractal
    
    x = np.copy( xzero )
    
    res = lambda x : f(x)/(c* fd(x))
    
    for i in range(n):
        x -= res(x)
    return x

    
    
