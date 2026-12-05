#!/usr/bin/env python3
"""Exact Q(sqrt(2)) verification of two different local distribution laws.

Standard library only.  This certifies a finite geometric inequality, not the
separate asymptotic equidistribution theorem relating it to the poker sequence.
"""
from dataclasses import dataclass
from fractions import Fraction as F
import json

@dataclass(frozen=True)
class Q2:
    a: F = F(0)
    b: F = F(0)
    def __post_init__(self):
        object.__setattr__(self, 'a', F(self.a))
        object.__setattr__(self, 'b', F(self.b))
    @staticmethod
    def cast(x): return x if isinstance(x,Q2) else Q2(x)
    def __add__(self,x):
        x=self.cast(x); return Q2(self.a+x.a,self.b+x.b)
    __radd__=__add__
    def __neg__(self):return Q2(-self.a,-self.b)
    def __sub__(self,x):return self+-self.cast(x)
    def __rsub__(self,x):return self.cast(x)+-self
    def __mul__(self,x):
        x=self.cast(x);return Q2(self.a*x.a+2*self.b*x.b,self.a*x.b+self.b*x.a)
    __rmul__=__mul__
    def __truediv__(self,x):
        x=self.cast(x);norm=x.a*x.a-2*x.b*x.b
        if not norm:raise ZeroDivisionError
        return self*Q2(x.a/norm,-x.b/norm)
    def __rtruediv__(self,x):return self.cast(x)/self
    def __pow__(self,n):
        if n<0:return (1/self)**(-n)
        out=Q2(1)
        for _ in range(n):out=out*self
        return out
    def sign(self):
        if self.b==0:return (self.a>0)-(self.a<0)
        if self.a==0:return (self.b>0)-(self.b<0)
        if self.a>0 and self.b>0:return 1
        if self.a<0 and self.b<0:return -1
        v=self.a*self.a-2*self.b*self.b
        return ((v>0)-(v<0))*(1 if self.a>0 else -1)
    def __lt__(self,x):return (self-self.cast(x)).sign()<0
    def __le__(self,x):return (self-self.cast(x)).sign()<=0
    def __abs__(self):return -self if self.sign()<0 else self
    def __float__(self):return float(self.a)+float(self.b)*2**.5
    def exact(self):return f'({self.a}) + ({self.b}) sqrt(2)'

q=Q2(0,1)
b=q
A=3-q
B=(2+3*q)/7
alpha=q-1
z=Q2(F(47,100))

def pair_touch(u,v):
    """Least z for which displacement (u,v) belongs to K_z-K_z, b=sqrt2."""
    u,v=abs(u),abs(v)
    if u.sign()==0:return b*B*v/(b+1)
    if A*u*u*(b-1)/(b+1)<=B*v:
        return b*B*v/(b+1)+A*b*u*u/(b+1)**2
    return (A*u*u+B*v)**2/(4*A*u*u)

def main():
    # For every z<=1/2, a displacement in K_z-K_z has |u|<9/8, |v|<1.
    z_bound=Q2(F(1,2))
    assert 4*z_bound < A*F(81,64)
    assert z_bound*(b+1)/(b*B) < 1
    assert Q2(1)<q and alpha<F(1,2)
    reports=[]
    for r in [Q2(1),q]:
        # t = r*u + v/(2*q*r); p = alpha*t-v/r.
        t_bound=r*F(9,8)+1/(2*q*r)
        p_bound=alpha*t_bound+1/r
        assert t_bound<2 and p_bound<2
        candidates=[]
        for p in [-1,0,1]:
            for t in [-1,0,1]:
                if p==t==0:continue
                u=(p+(1+q)*t)/(2*q*r)
                v=r*((q-1)*t-p)
                touch=pair_touch(u,v)
                candidates.append((touch,p,t))
        candidates.sort(key=lambda x:x[0])
        minimum=candidates[0][0]
        if r==Q2(1):
            assert all(z<x[0] for x in candidates)
            expected=(10-6*q)/7+(3*q-2)/8
        else:
            assert any(x[0]<z for x in candidates)
            expected=(10*q-12)/7+(3*q-2)/16
        assert minimum==expected and minimum<z_bound
        # All comparisons used above are exact rational comparisons.
        reports.append({
            'phase':r.exact(), 'tested_integer_pairs':8,
            'exact_first_overlap':minimum.exact(),
            'decimal_first_overlap':float(minimum),
            'test_level':'47/100',
            'overlap_at_test_level':minimum<z,
            'candidates':[{'p':p,'t':t,'exact_touch':val.exact(),
                           'decimal_touch':float(val)} for val,p,t in candidates]
        })
    # The uniform first-contact endpoint also has an exact cubic expression.
    # Since alpha=sqrt(2)-1 is an algebraic integer, min |x*y|=1/(2*sqrt(2)).
    C=b*B
    J_squared=4*(B+C)**4/(27*A*(B*C)**3)
    tail_endpoint_cubed=Q2(F(1,8))/J_squared
    assert tail_endpoint_cubed==27*(27*q-38)/56
    tail_constant_squared=16*(1+b)**2/(9*b*b*B*B*A)
    common_tail_mass_squared=tail_constant_squared*tail_endpoint_cubed
    assert common_tail_mass_squared==3/(q*(1+q)**2)
    assert tail_endpoint_cubed < z**3
    print(json.dumps({'status':'All exact field inequalities passed',
        'arithmetic':'fractions.Fraction in Q(sqrt(2)); exact sign decisions',
        'scope':'Strictly different Haar-translation CDFs at z=47/100; asymptotic transfer is proved separately',
        'common_tail_endpoint_cubed':tail_endpoint_cubed.exact(),
        'common_tail_mass_squared':common_tail_mass_squared.exact(),
        'phases':reports},indent=2))

if __name__=='__main__':main()
