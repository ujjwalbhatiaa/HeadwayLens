"""Measure wait times without assuming regularly spaced departures."""
import csv
import argparse
import re
import json
from collections import defaultdict

def seconds(value):
    if not re.fullmatch(r'[0-9]+:[0-5][0-9]:[0-5][0-9]', value):
        raise ValueError(f"Invalid service time: {value!r}")
    h,m,s = map(int,value.split(':'))
    return 3600*h+60*m+s

def measure(times):
    ordered = sorted(set(times))
    gaps = [b-a for a,b in zip(ordered,ordered[1:])]
    if not gaps:
        return None
    mean = sum(gaps)/len(gaps)
    wait = sum(g*g for g in gaps)/(2*sum(gaps))
    return dict(departures=len(ordered), longest_gap_s=max(gaps),
                mean_gap_s=round(mean,2), expected_wait_s=round(wait,2),
                excess_wait_s=round(wait-mean/2,2))

def report(rows):
    groups = defaultdict(list)
    for i,row in enumerate(rows,2):
        try:
            key = tuple(row[k].strip() for k in ('route','direction','stop'))
            if not all(key):
                raise ValueError('Empty group field')
            groups[key].append(seconds(row['departure']))
        except (KeyError,AttributeError,ValueError,TypeError) as exc:
            raise ValueError(f'CSV line {i}: {exc}') from exc
    return [dict(route=r,direction=d,stop=s,metrics=measure(groups[r,d,s]))
            for r,d,s in sorted(groups)]

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv_file')
    args = parser.parse_args()
    try:
        with open(args.csv_file,encoding='utf-8-sig',newline='') as f:
            print(json.dumps(report(csv.DictReader(f)),indent=2))
    except (OSError,ValueError) as err:
        parser.error(str(err))
