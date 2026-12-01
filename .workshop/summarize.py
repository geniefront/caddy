import collections
import json
import sys

counts = collections.Counter()
for line in sys.stdin:
    try:
        entry = json.loads(line)
    except json.JSONDecodeError:
        continue
    if "request" in entry and "status" in entry:
        counts[(entry["request"]["uri"], entry["status"])] += 1
for (uri, status), count in sorted(counts.items()):
    print(f"{status:3}  {count:3}  {uri}")
