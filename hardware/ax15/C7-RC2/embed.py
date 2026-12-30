"""Embed local PDF.js for the phone browser. Keep the generated array out of Git."""
import gzip
from pathlib import Path
out=Path('Learn/PdfData.h')
text='#pragma once\n'
for name,asset in [('pdfModule','pdf'),('pdfWorker','pdf.worker')]:
    blob=gzip.compress(Path('vendor/'+asset+'.mjs').read_bytes(),mtime=0)
    text+='static const unsigned char '+name+'[] PROGMEM={\n'
    text+='\n'.join(','.join(map(str,blob[i:i+64]))+',' for i in range(0,len(blob),64))+'\n};\n'
if not out.exists() or out.read_text()!=text:out.write_text(text)
