"""Exact checks for the chain estimates. Run with Python 3.10+ without -O."""
from fractions import Fraction as F
from math import lcm
from itertools import product
import sys

if not __debug__:
    sys.exit("Please disable optimization so the assertions run.")

def q(n):
    return F(n,1000)

K=[q(n) for n in (0,40,100,175,300,550,900,2000)]
GX=[F(n,100000) for n in (5765,5265,5092,4946,4792,4636,4540,4435)]
GY=[F(n,100000) for n in (5765,5118,4728,4448,4195,3972,3850,3732)]
GXX=[F(n,100000) for n in (5765,5375,5178,5018,4852,4686,4580,4470)]
top=F(578,10000)
half=F(1,2)
# Given values at 0, 1/3, 2/3, 1, return 6 times the Bernstein coefficients.
def convert(v):
    a,b,c,d=v
    return (6*a, -5*a+18*b-9*c+2*d, 2*a-9*b+18*c-5*d, 6*d)

# Subinterval coefficients, scaled by 8 in each dimension.
def bisect(v):
    a,b,c,d=v
    g=a+3*b+3*c+d
    return ((8*a,4*(a+b),2*(a+2*b+c),g),
            (g,2*(b+2*c+d),4*(c+d),8*d))
def trans(m):
    return tuple(zip(*m))
def split(m):
    for a in trans(map(bisect,m)):
        for b in trans(map(bisect,trans(a))):
            yield trans(b)

def coeff(fun,L,R):
    z=[L+(R-L)*F(i,3) for i in range(4)]
    w=[[fun(F(i,3),v) for v in z] for i in range(4)]
    b=trans(map(convert,trans(map(convert,w))))
    den=lcm(*(a.denominator for line in b for a in line))
    return tuple(tuple(int(a*den) for a in line) for line in b)

def check(test,L,R,good=(),weak=False):
    def rec(M,depth):
        global nodes,maxdepth
        nodes+=1
        maxdepth=max(depth,maxdepth)
        if all(min(map(min,b))>0 for b in M[:len(good)]) and good:
            return
        if all(min(map(min,b))>=(0 if weak else 1) for b in M[len(good):]):
            return
        if depth>=18:
            raise AssertionError((L,R,depth,[min(map(min,b)) for b in M]))
        for sub in zip(*(split(m) for m in M)):
            rec(sub,depth+1)
    rec([coeff(f,L,R) for f in (*good,*test)],0)

def segments(g):
    # Linear upper bound p + r*h <= a + r*b.
    for j,k in enumerate(K):
        L=k/(1+k)
        if j==len(K)-1:
            yield L,F(1),g[j],F(1,4)
        else:
            l=K[j+1]
            m=(g[j+1]-g[j])/(l-k)
            yield L,l/(1+l),g[j]-m*k,F(1,4)+m

def upper(s,z,a,b):
    x=s*z
    t=s-x
    return x*(1-s)*t+t*t*(a*t+b*x)
def dval(s,z,kind):
    return s*z if kind=='X' else 1-s

def envelope(kind,g,goal):
    for L,R,a,b in segments(g):
        def diff(j):
            return lambda s,z:goal[j]+K[j]*(half-dval(s,z,kind))**2-upper(s,z,a,b)
        for j in range(len(K)):
            check([diff(j)],L,R,weak=True)
    print("envelope",kind,goal[1],nodes)

def trial(x,t,h=F(1,4),p=F(1,32)):
    return x*(1-x-t)*t+x*t*t*h+t**3*p

def boundstep(kind,g,limits,testx,testt,h,p,region):
    dl,dr,tl,tr,rl,rr=map(q,region)
    xt,tt=q(testx),q(testt)
    dt=xt if kind=='X' else 1-xt-tt
    value=trial(xt,tt,h,p)
    for L,R,a,b in segments(g):
        x=lambda s,z:s*z
        t=lambda s,z:s*(1-z)
        d=lambda s,z:dval(s,z,kind)
        good=(lambda s,z:d(s,z)-dl, lambda s,z:dr-d(s,z),
              lambda s,z:t(s,z)-tl, lambda s,z:tr-t(s,z),
              lambda s,z:x(s,z)-rl*t(s,z), lambda s,z:rr*t(s,z)-x(s,z),
              lambda s,z:1-s)
        def diff(k):
            return lambda s,z:value-upper(s,z,a,b)+k*((half-d(s,z))**2-(half-dt)**2)
        check([diff(q(k)) for k in limits],L,R,good)
    print("region",kind,limits,nodes)

def upper_checks():
    # The first letter has no effect at zero bias.
    assert all(a<=b for a,b in zip(GY,GX))
    envelope("Y",GX,GY)
    envelope("X",GY,GX)
    envelope("X",GX,GXX)
    # A test on YXXY with the rest concentrated at one point.
    weights=[q(i) for i in (133,0,313,133,190,68,43,77,43)]
    assert sum(weights)==1
    total=0
    for i,a in zip((0,2,4,6),(2,4,7,8)):
        v=weights[a]
        x,y=weights[i:i+2]
        t=sum(weights[i+2:])
        total+=x*y*t+x*v*(t-v)
    assert total>top
    for L,R,a,b in segments(GXX):
        check([lambda s,z:F(7,120)-upper(s,z,a,b)],L,R)
        check([lambda s,z:top-upper(s,z,a,b)],L,R,
              (lambda s,z:s*(1-z)-F(4,5),
               lambda s,z:10*z-(1-z),lambda s,z:1-z-5*z))
    print("prefix",total,nodes)
    boundstep('X',GX,(100,200),350,500,q(430)*q(570),
              trial(q(430),q(410)),(250,470,320,620,500,2000))
    for letter,trials,region in [
            ('X',[(500,1000,440,400),(1000,2000,475,370)],
             (380,520,305,500,750,1600)),
            ('Y',[(500,1000,250,310),(1000,2000,235,290)],
             (380,520,240,380,550,1100))]:
        for l,r,x,t in trials:
            boundstep(letter,GX,(l,r),x,t,F(1,4),F(1,32),region)
    assert trial(q(480),q(360))-2*q(20)**2>q(43)
    assert max(GY[5:])<q(41)
    assert (GY[4]+4*GY[5])/5<q(41)


def curvature():
    # Check the two-by-two negative Hessian on the larger rectangles.
    count=0
    for X in [True,False]:
        b0,b1=(q(750),q(770)) if X else (q(1230),q(1250))
        for i,j in product(range(380,520,5),range(305,500,5) if X else range(240,380,5)):
            count+=1
            lo,hi=q(i),q(i+5)
            l,t=q(j),q(j+5)
            r0,r1=(lo/t,hi/l) if X else ((1-hi)/t,(1-lo)/l)
            # r0,r1 bound |g2|. Compute at k=1/2 and m=.06.
            B0=2*b0*l-1+2*lo
            B1=2*b1*t-1+2*hi
            if X:
                C0=2*b0*lo-6*q(58)*t
                C1=2*b1*hi-6*F(1,32)*l
            else:
                C0=2*(b0*lo-q(250))+6*(q(230)-q(58))*l
                C1=2*(b1*hi-q(230))+6*(q(250)-F(1,32))*t
            e=q(60)*t
            A=1+2*l-e
            C=C0-e*r1*r1
            B=B1+e*r1 if X else B1-q(60)*l*r0
            assert B0>0 and (X or B0-e*r1>0)
            det=A*C-B*B
            assert C>0 and det>F(1,10)
            if lo>half or 1-2*hi>b1*t*t/(half+t):
                continue
            delta=min(1-2*lo,b1*t*t/(half+t))
            # The numerator of the ratio derivative cancels the rank-one term.
            E=C1+r1*B1 if X else max(C1-r0*B0,r1*B1-C0)
            assert delta*delta*C1<q(60)*det, ('V',X,i,j)
            assert delta*E<q(950)*l*det, ('r',X,i,j,delta*E/(l*det))
    print("curvature boxes",count)

nodes=maxdepth=0
if __name__=="__main__":
    upper_checks()
    print("Bernstein boxes",nodes,"maximum depth",maxdepth)

    curvature()
