# build v2/index.html: inject data.json as seed, then prerender the data-driven blocks (static HTML for no-JS + crawlers)
import json, subprocess, sys, re
src = open('v2/src.html', encoding='utf-8').read()
data = json.load(open('data.json', encoding='utf-8'))
seed = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
page = src.replace('__SEED__', seed)
open('v2/index.html', 'w', encoding='utf-8').write(page)
out = subprocess.run(['node', 'prerender.js'], capture_output=True, text=True)
if out.returncode: sys.exit(out.stderr)
blocks = json.loads(out.stdout)
for bid, html in blocks.items():
    page, n = re.subn(r'(<(\w+)[^>]*\bid="%s"[^>]*>)(</\2>)' % re.escape(bid), lambda m: m.group(1) + html + m.group(3), page, count=1)
    if not n: sys.exit('no empty container #' + bid)
open('v2/index.html', 'w', encoding='utf-8').write(page)
print('built', len(page), 'bytes; prerendered:', ', '.join(blocks))
for cmd in (['node', 'og.js'], ['node', 'minify.js', 'v2/index.html']):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr)
    print(r.stdout.strip() or ' '.join(cmd) + ' ok')
