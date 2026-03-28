#!/usr/bin/env python3
"""ping_impl - Simple ping using subprocess."""
import sys, subprocess, re, time, statistics
def ping(host, count=4, timeout=2):
    results=[]
    for i in range(count):
        try:
            r=subprocess.run(["ping","-c","1","-W",str(timeout),host],
                capture_output=True, text=True, timeout=timeout+1)
            m=re.search(r"time[=<](\d+\.?\d*)", r.stdout)
            if m:
                ms=float(m.group(1)); results.append(ms)
                print(f"Reply from {host}: time={ms:.1f}ms")
            else: print(f"Request timeout for {host}")
        except: print(f"Request timeout for {host}")
    if results:
        print(f"\n--- {host} statistics ---")
        print(f"{count} packets, {len(results)} received, {(count-len(results))/count*100:.0f}% loss")
        print(f"min/avg/max/stdev = {min(results):.1f}/{statistics.mean(results):.1f}/{max(results):.1f}/{statistics.stdev(results) if len(results)>1 else 0:.1f} ms")
    return results
if __name__=="__main__":
    if len(sys.argv)<2: print("Usage: ping_impl <host> [count]"); sys.exit(1)
    count=int(sys.argv[2]) if len(sys.argv)>2 else 4
    ping(sys.argv[1], count)
