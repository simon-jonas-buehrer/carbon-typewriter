"""Publish only the offline Studio and image planner."""
from pathlib import Path
import sys

site = Path(sys.argv[1])
site.mkdir(parents=True)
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
</nav><p>Your image stays on this device. To print, open Studio on your AX-15 and select the original file there.</p>''')
swap('</style>', '#studio ~ *,#send,#stop,#mode,#tap,#single,#modifier{display:none!important}</style>')
swap('Machine timing &amp; single keys','Timing estimates')
swap('Special keys can change margins, erase existing marks or move paper.', 'Adjust timing to estimate the duration on your machine.')
swap('type=password','type=hidden')
(site / 'index.html').write_text(page)
