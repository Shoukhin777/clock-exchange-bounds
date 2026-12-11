# Created and owned by Shoukhin.
"""Bound clock offset from four timestamp exchanges without changing clocks."""
import argparse
from fractions import Fraction
import json

def integer(v):
    if type(v) is not int or not -(2**63)<=v<2**63:
        raise ValueError("timestamp must be a signed 64-bit integer")
    return v

def fraction(v):
    return {"numerator":v.numerator,"denominator":v.denominator}

def analyze(samples):
    if not isinstance(samples,list) or not samples or len(samples)>100000:
        raise ValueError("one to 100000 exchanges required")
    rows=[]
    low=None;high=None
    for i,s in enumerate(samples):
        if not isinstance(s,dict):
            raise ValueError("invalid exchange")
        t1,t2,t3,t4=(integer(s.get(k)) for k in ("t1","t2","t3","t4"))
        if t4<t1 or t3<t2:
            raise ValueError("local elapsed times must be nonnegative")
        # Clock B minus clock A, with both one-way delays nonnegative.
        lo=t3-t4;hi=t2-t1
        if lo>hi:
            raise ValueError("negative network round-trip delay")
        midpoint=Fraction(lo+hi,2)
        rows.append({"index":i,"round_trip":hi-lo,"offset_lower":lo,
                     "offset_upper":hi,"midpoint":fraction(midpoint)})
        low=lo if low is None else max(low,lo)
        high=hi if high is None else min(high,hi)
    best=min(rows,key=lambda r:(r["round_trip"],r["index"]))
    return {"samples":rows,"minimum_delay_sample_index":best["index"],
            "constant_offset_consistent":low<=high,
            "intersection": {"lower":low,"upper":high,
                             "midpoint":fraction(Fraction(low+high,2)),
                             "half_width":fraction(Fraction(high-low,2))} if low<=high else None}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:x=json.load(f)
        if not isinstance(x,dict):raise ValueError("object required")
        print(json.dumps(analyze(x.get("samples")),indent=2))
    except (OSError,ValueError):p.error("invalid clock-exchange inventory")
if __name__=="__main__":main()
