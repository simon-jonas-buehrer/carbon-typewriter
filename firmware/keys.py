"""Physical keys from docs/photos/keyboard.jpg, row order."""
import json
from pathlib import Path
rows=[
 ['Margin release',*'1234567890',"'",'^','Reloc','Index'],
 ['L Mar', 'Tab',*'qwertzuiop','ü','¨','Backspace'],
 ['T+', 'Lock',*'asdfghjkl','ö','ä','$','Return'],
 ['Code','Shift L',*'yxcvbnm',',','.','-','Shift R'],
 ['Word Out','Space','Correction']]
shift=dict(zip('1234567890', '+"*ç%&/()='), **{"'":"?",'^':'`','ü':'è','¨':'´','ö':'é','ä':'à','$':'£',',':';','.':':','-':'_'})
code={'L Mar':'R MAR','Tab':'L IND','T+':'T−','Reloc':'⇤','Index':'REV','Backspace':'⇇','Word Out':'LINE OUT','w':'[','u':']','x':'§','v':'°','1':'CTR','2':'RMF','3':'XXX ON','4':'XXX OFF','6':'AUTO ON','7':'AUTO OFF','8':'↥','9':'↧'}
keys=sum(rows,[])
assert len(keys)==len(set(keys))==61
header=['#pragma once','constexpr int NKEYS = %d;'%len(keys)]
for key in ['Shift L','Shift R','Code','Lock','Space','Return','Backspace','Correction']:
    header.append('constexpr int K_'+key.upper().replace(' ','_')+' = '+str(keys.index(key))+';')
header+=['const char *const labels[NKEYS] = '+json.dumps(keys,ensure_ascii=False).replace('[','{').replace(']','}')+';']
header+=['const char *const shifted[NKEYS] = {'+', '.join(json.dumps(shift.get(k,k.upper() if len(k)==1 else k),ensure_ascii=False) for k in keys)+'};']
Path('Learn/Keys.h').write_text('\n'.join(header)+'\n')
page=Path('page.html').read_text().replace('__ART__',Path('art.js').read_text()).replace('__STUDIO__',Path('studio.js').read_text()).replace('__ROWS__',json.dumps(rows,ensure_ascii=False)).replace('__SHIFT__',json.dumps(shift,ensure_ascii=False)).replace('__CODE__',json.dumps(code,ensure_ascii=False))
Path('Learn/Page.h').write_text('static const char page[] PROGMEM=R"AXHTML('+page+')AXHTML";\n')
Path('Preview.html').write_text(page)
