"""What the {{...}} numbers and ! checks in the course texts may use."""
import math
from fractions import Fraction
from statistics import mean, median, stdev, pstdev, mode
from scipy import stats as S
def near(a, b, t=.006): return abs(a - b) <= t
def quart(d):
    d = sorted(d); n = len(d); lo, hi = d[:n // 2], d[(n + 1) // 2:]
    return median(lo), median(d), median(hi)
def corr(x, y):
    a, b = mean(x), mean(y); return sum((p - a) * (q - b) for p, q in zip(x, y)) / math.sqrt(sum((p - a) ** 2 for p in x) * sum((q - b) ** 2 for q in y))
def slope(x, y): return corr(x, y) * stdev(y) / stdev(x)
def icpt(x, y): return mean(y) - slope(x, y) * mean(x)
def base(n, b):
    s = ''
    while n: s = '0123456789ABCDEF'[n % b] + s; n //= b
    return s or '0'
ENV = dict(vars(math)); ENV.update(near=near, F=Fraction, mean=mean, median=median, sd=stdev, psd=pstdev, mode=mode, quart=quart, corr=corr, slope=slope, icpt=icpt, base=base,
    Phi=S.norm.cdf, zq=S.norm.ppf, tcdf=S.t.cdf, tq=S.t.ppf, chi=S.chi2.cdf, chiq=S.chi2.ppf, fcdf=S.f.cdf, fq=S.f.ppf, binom=S.binom.pmf, binomc=S.binom.cdf, pois=S.poisson.pmf, poisc=S.poisson.cdf, int=int, format=format, comb=math.comb, sum=sum, abs=abs, round=round, min=min, max=max, len=len, range=range, sorted=sorted, set=set, all=all, any=any, zip=zip)
