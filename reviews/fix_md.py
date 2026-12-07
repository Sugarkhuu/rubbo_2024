"""Insert a blank line before a list that directly follows a paragraph line (pandoc needs it)."""
import re
import sys

ITEM = re.compile(r'^\s*(- |\d+\. )')
L = open(sys.argv[1], encoding='utf-8').read().split('\n')
out = []
for l in L:
    if ITEM.match(l) and out and out[-1].strip() and not ITEM.match(out[-1]) \
            and not out[-1].startswith('|') and not re.match(r'^\s{2,}', out[-1]):
        out.append('')
    out.append(l)
open(sys.argv[2], 'w', encoding='utf-8').write('\n'.join(out))
