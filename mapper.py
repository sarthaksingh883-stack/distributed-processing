#!/usr/bin/env python3
import sys
import re

LOG_PATTERN = re.compile(r'^(\S+) \S+ \S+ \[.*?\] "\S+ (\S+) \S+" \d+ \d+')

for line in sys.stdin:
    line = line.strip()
    match = LOG_PATTERN.match(line)
    if match:
        ip = match.group(1)
        endpoint = match.group(2)
        
        print("IP:{}\t1".format(ip))
        print("ENDPOINT:{}\t1".format(endpoint))
