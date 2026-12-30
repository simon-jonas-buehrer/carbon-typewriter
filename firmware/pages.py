"""Publish only the offline Studio and local PDF dependencies."""
from pathlib import Path
import shutil
import sys

site = Path(sys.argv[1])
(site / 'vendor').mkdir(parents=True)
for name in ['pdf.mjs', 'pdf.worker.mjs', 'PDF-LICENSE.txt']:
    shutil.copyfile(Path('vendor') / name, site / 'vendor' / name)
page = Path('Preview.html').read_text()
def swap(old, new):
    global page
    assert page.count(old) == 1, old
    page = page.replace(old, new)

swap("const preview=location.protocol==='file:'||location.search==='?preview';", "const preview=true;")
swap('if(!preview)poll();else{', '{')
swap('const missing=[...new Set(p.actions.map(a=>blocked(a,s)).filter(Boolean))];','const missing=[];')
swap('<nav>'+page.split('<nav>')[1].split('</nav>')[0]+'</nav>', '''<nav>
<a href="https://github.com/simon-jonas-buehrer/carbon-typewriter#build-manual">Build manual</a>
<a href="https://github.com/simon-jonas-buehrer/carbon-typewriter/blob/main/docs/07-studio.md">Studio guide</a>
</nav><p>Preview files on this device. To print, open Studio on your AX-15 and select the original file there.</p>''')
swap('</style>', '#studio ~ *,#frompaper,#send,#stop,#mode,#tap,#single,#modifier{display:none!important}</style>')
swap('Machine timing &amp; single keys','Timing estimates')
swap('Special keys can change margins, erase existing marks or move paper.', 'Adjust timing to estimate the duration on your machine.')
swap('type=password','type=hidden')
(site / 'index.html').write_text(page)
