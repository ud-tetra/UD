"""Independent finite-bin integration plus a high-precision short-lag check for UD v0.6."""
import numpy as np
from scipy.linalg import expm
from math import sqrt,asin,pi
import json
import mpmath as mp
from clock_check import path,ring,complex_data,distances

def conditional(r,v,a):
    m=4-v*v/(1-r*r)
    c=(-a-r*v*v/(1-r*r))/m
    return m*(sqrt(1-c*c)+c*asin(c))/(pi**2*sqrt(1-r*r))

def quadrature(cov,eps):
    # Rows (x,y,u,v), with u,v the finite forward differences divided by eps.
    # Integrate directly over the two sign-flip wedges. No conditional slope formula here.
    p=np.linalg.inv(cov)
    norm=1/((2*pi)**2*sqrt(np.linalg.det(cov)))
    x,w=np.polynomial.legendre.leggauss(8);x=(1+x)/2;w=w/2
    phi,wp=np.polynomial.legendre.leggauss(48)
    angles=np.concatenate([(phi+1)*pi/4+k*pi/2 for k in range(4)])
    directions=np.array([np.cos(angles),np.sin(angles)])
    wp=np.tile(wp*pi/4,4)*abs(directions[0]*directions[1])
    total=0.
    for h,a in zip(x,w):
        for k,b in zip(x,w):
            X=np.vstack((-eps*np.array([[h],[k]])*directions,directions))
            q=np.sum(X*(p@X),axis=0)
            total+=a*b*np.sum(wp*2/q**2)
    return total*norm

def study(tops,j):
    D,M,nbr=complex_data(tops)
    m,n=D.shape;d,p=(o[j] for o in distances(nbr,0))
    G=np.block([[np.zeros((m,m)),-D],[D.T,np.zeros((n,n))]])
    x=np.eye(m+n)[-n]
    rows=[]
    for lag in (0.,.75):
        y=expm(G*lag)[-n+j]
        rate=conditional(x@y,x@(y@G),x@(y@G@G))
        seq=[]
        for N in (8,32,128,512):
            eps=1./N;E=expm(G*eps)
            R=np.stack([x,y,(x@E-x)/eps,(y@E-y)/eps])
            value=quadrature(R@R.T,eps)
            seq.append(float(value))
        assert abs(seq[-1]-rate)<2e-7 and abs(seq[-1]-rate)<abs(seq[0]-rate)/1000
        rows.append(dict(lag=lag,joint_limit=float(rate),finite_bins=seq))
    # Direct 80-digit propagation of the reduced equation, no distance terms supplied.
    mp.mp.dps=80;H=mp.matrix(G.tolist());H2=H*H
    if d>1:
        h=mp.mpf(1)/1000;E=mp.expm(h*H)
        r,v,a=(t[m+j,m] for t in (E,H*E,H2*E))
        b=4-v*v/(1-r*r);c=(-a-r*v*v/(1-r*r))/b
        relative=b*(mp.sqrt(1-c*c)+c*mp.asin(c))/(4*mp.sqrt(1-r*r))
        predicted=p**2*h**(4*d-4)/(32*mp.factorial(2*d-2)**2)
        ratio=float((relative-1)/predicted)
        assert abs(ratio-1)<1e-5
    else:ratio=None
    return dict(distance=d,paths=p,cases=rows,short_lag_ratio=ratio)

if __name__=='__main__':
    if not __debug__:raise RuntimeError("enable checks")
    print(json.dumps([study(path(4),i) for i in (1,2,3)]+[study(ring(4),2)],indent=2))
