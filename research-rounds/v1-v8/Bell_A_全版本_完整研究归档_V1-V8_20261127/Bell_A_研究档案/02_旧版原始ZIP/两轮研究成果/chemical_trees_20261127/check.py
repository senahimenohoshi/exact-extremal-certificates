"""Rational certificate for the alkane Voronoi cells; Python standard library."""
from fractions import Fraction as Q

K = (1, 1, 2, 2, 2, 3, 3, 3, 4, 4)
# Arithmetic on closed rational intervals.
def add(x,y): return (x[0]+y[0], x[1]+y[1])
def scale(c,x): return tuple(sorted((c*x[0],c*x[1])))
def pt(c): return (Q(c),Q(c))
def norm(x): return max(abs(x[0]),abs(x[1]))
def product_positive(x,y):
    assert x[0]>=0 and y[0]>=0
    return (x[0]*y[0],x[1]*y[1])

def log_interval(base):
    z=Q(base-1,base+1)
    value=2*sum(z**(2*i+1)/(2*i+1) for i in range(12))
    return (value,value+2*z**25/(25*(1-z*z)))

def scaled_increment(base,t):
    # (exp(t log(base))-1)/t, continuously extended at t=0.
    l,h={2:(Q(6931,10000),Q(6932,10000)),3:(Q(10986,10000),Q(10987,10000))}[base]
    lower,upper=log_interval(base)
    assert l<lower<=upper<h
    t0,t1=t
    assert 0<=t0<=t1 and t1*h<3
    return (l+l*l*t0/2, h+h*h*t1/(2*(1-t1*h/3)))

def certificate(r,t):
    U,V=(scaled_increment(b,t) for b in (2,3))
    u,v=product_positive(t,U),product_positive(t,V)
    A=add(pt(2),add(scale(2,u),scale(-1,v)))
    B=add(pt(10),add(scale(-6,u),v))
    k=K[r]
    X=add(scale(Q(1,2),V),scale(Q(r,2)-k,A))
    Y=add(add(pt(12),scale(-4,u)),add(add(scale(Q(4,5),U),scale(Q(-3,10),V)),scale(Q(3*r,10)-k,B)))
    slack=min(A[0]-norm(X),B[0]-norm(Y),A[0]+B[0]-2*(norm(X)+norm(Y)))
    assert slack>0, (r,t,float(slack))
    return slack

if __name__=='__main__':
    starts=(10,21,12,3,14,5,6,7,8,9)
    tail=[certificate(r,(Q(0),Q(1,n))) for r,n in enumerate(starts)]
    small=[certificate(n%10,pt(Q(1,n))) for n in (2,4,11)]
    assert min(tail+small)>Q(1,50)
    for r,(n,gap) in enumerate(zip(starts,tail)):
        print(f"residue {r}, n >= {n}: slack >= {int(gap*1000)}/1000")
    print("All orders verified by ten infinite intervals and the singletons 2, 4, 11.")
