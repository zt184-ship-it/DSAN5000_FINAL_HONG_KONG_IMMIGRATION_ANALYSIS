"""Keep the usage log accessible through navigation without inline jump links."""
from pathlib import Path
import os,re
site=Path('_site')
log=site/'technical-details/llm-usage-log.html'
for p in site.rglob('*.html'):
    s=p.read_text()
    if 'id="ref-draft"' not in s:continue
    if p==log:
        s=s.replace('>References</h2><div id="refs"', '>Tool citation</h2><div id="refs"')
    else:
        s=re.sub(r'<span class="citation" data-cites="draft"><sup><a [^>]*href="#ref-draft"[^>]*>[^<]*</a></sup></span>', '', s)
        if s.count('class="csl-entry"')==1:
            s=re.sub(r'<div id="quarto-appendix"[^>]*><section [^>]*id="quarto-bibliography">.*?</section></div>(?=</main>)','',s,flags=re.S)
    p.write_text(s)
