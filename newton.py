#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 17:22:55 2026

@author: Ruddy
"""

import numpy as np

eps = 2**(-30)




def newton( xzero, f, fd, n ):
    x = np.copy( xzero )
    
    res = lambda x : f(x)/( fd(x))
    
    for i in range(n):
        x -= res(x)
    return x


#this is a helper function for finding roots of functions by using newton method
# it will work as follows
# 1. run newton method
# 2. pick a point in the output
# 3. if it is a root and it is distinct from all other roots add it to list of roots
# 4. stop if we fail to find new roots k times in a row
def findroots( xzero,  f, fd, n  ):
    
    k= 1111
    
    
    xn= newton(xzero, f, fd, n)
    roots = []
    tries = 0
    while tries<k:
        candidate = np.random.choice(xn.flatten())
        if f(candidate)<eps:
            new = True
            for r in roots:
                if np.absolute( r - candidate )<eps:
                    new = False
                    
                
            if new:
                roots.append( candidate )
                tries= 0
            else:
                tries+=1
        else:
            tries+=1
    
    return roots
            
            
        
        
    
    
    
    
    

def slownewton(xzero, f, fd, n, c ):
    # the main problem i encounter is that newton method tends to converge too quickly
    # this limits how many repeating paterns you can have as after too many iterations
    # you will just get the usual newton fractal
    
    x = np.copy( xzero )
    
    res = lambda x : f(x)/(c* fd(x))
    
    for i in range(n):
        x -= res(x)
    return x

    
    
