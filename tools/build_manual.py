#!/usr/bin/env python3
"""Assemble current and adopted normative text; no validators or music engines."""
from pathlib import Path
from urllib.parse import urlsplit, unquote
import hashlib
import json
import re
import zipfile

ROOT=Path(__file__).resolve().parents[1]
ARCHIVE=ROOT/'inherited/OSTF_5.3.0_GitHub_Release.zip'
CURRENT=['SPECIFICATION.md','MUSICAL_EXPRESSION.md','PORTABLE_DSP.md','REPRODUCIBILITY.md',
 'IMPLEMENTATION_PROFILES.md','OSTF_LITE.md','EFFICIENT_EXCHANGE.md','SDK_CONTRACT.md',
 'GENERATION_INTEGRATION.md','PACKAGE_AND_MIGRATION.md','CONFORMANCE.md','REFERENCES.md']
PREVIOUS=['SPECIFICATION.md','GENERATIVE_MUSIC.md','EDITABILITY.md','GENERATION_EXCHANGE.md',
 'PACKAGE_AND_MIGRATION.md','CONFORMANCE.md','REFERENCES.md']
LINK=re.compile(r'(?<!!)\[([^\]]*)\]\(([^)]+)\)')

def sha(data):return hashlib.sha256(data).hexdigest()

def old_navigation(body):
    changes=[];lines=[];in_code=False
    for line in body.splitlines():
        if re.match(r'^\s*(```|~~~)',line):in_code=not in_code;lines.append(line);continue
        if in_code:lines.append(line);continue
        def adapt(match):
            label,target=match.groups();p=urlsplit(target.strip('<>'))
            if p.scheme or p.netloc or (not p.path and p.fragment):return match.group(0)
            path=unquote(p.path)
            if path.startswith('../schema/'):return match.group(0)
            if path in PREVIOUS:
                new='#current53-'+path.lower().replace('.md','').replace('_','-')
                result='['+label+']('+new+')'
            elif path=='COMPLETE_MANUAL.md':
                new='#'+p.fragment if p.fragment else '#baseline-5-3'
                result='['+label+']('+new+')'
            else:
                member=path[3:] if path.startswith('../') else 'docs/'+path
                new='../inherited/OSTF_5.3.0_GitHub_Release.zip'
                result='['+label+']('+new+') (5.3 archive member `'+member+'`)'
            changes.append({'from':target,'to':new});return result
        lines.append(LINK.sub(adapt,line))
    return '\n'.join(lines)+'\n',changes

def main():
    with zipfile.ZipFile(ARCHIVE) as z:raw=z.read('docs/COMPLETE_MANUAL.md')
    previous,changes=old_navigation(raw.decode('utf-8'))
    lines=['# OSTF 5.4.0 — Complete integrated normative manual','',
     '**Official written specification · 2026-11-26 · `v5.4.0`**','',
     'This complete volume contains every current normative chapter and the complete adopted 5.3 manual, including its retained 5.2 and earlier source bodies. It complements the [Japanese implementation manual](COMPLETE_MANUAL.ja.md), [complete structural reference](PARAMETER_REFERENCE.md) and [example guide](EXAMPLES_GUIDE.md).','',
     '## Authority and historical scope','',
     'Exact current schemas govern structure. Current 5.4 normative amendments govern their named subjects; unamended musical, production, notation, audio, generation and authority semantics remain inherited. Historical version labels and reports in the adopted body describe their original releases, not new 5.4 verification. The publisher explicitly requested this written release without validation, tests or processor execution.','',
     'The six new schema families are optional and independent. Minimal applications need only their declared actions and module contracts. Lite is an explicit input projection. Public DSP equations do not promise equivalence to every vendor plugin. Reproducibility declarations, actual observations and authored expected results are different records.','',
     '## Current normative chapters','']
    sources=[]
    for name in CURRENT:lines.append('- ['+name+'](#current54-'+name.lower().replace('.md','').replace('_','-')+')')
    lines += ['','- [Complete adopted 5.3 manual](#baseline-5-3)','']
    for name in CURRENT:
        content=(ROOT/'docs'/name).read_bytes();anchor='current54-'+name.lower().replace('.md','').replace('_','-')
        sources.append({'source':'docs/'+name,'sha256':sha(content),'anchor':anchor})
        lines += ['','---','','<a id="'+anchor+'"></a>','## Current source: '+name,'',
         'Source: ['+name+']('+name+') · UTF-8 source SHA-256: `'+sha(content)+'`.','',content.decode('utf-8')]
    lines += ['','---','','<a id="baseline-5-3"></a>','## Complete adopted 5.3 foundation','',
     'The following is the complete body of `docs/COMPLETE_MANUAL.md` from the preserved 5.3 archive. Its original UTF-8 SHA-256 is `'+sha(raw)+'`. It includes the seven 5.3 current chapters and the complete adopted 5.2 foundation with its earlier source bodies. Original wording, identifiers and code remain; historical local navigation is adapted to its actual version.','',
     'Links to non-standalone historical files identify their member inside [the exact 5.3 archive](../inherited/OSTF_5.3.0_GitHub_Release.zip). The nested 5.2 archive remains inside that source. Baseline schema links still resolve to unchanged files in this distribution.','',
     '<details>','<summary>Read the complete adopted 5.3, 5.2 and earlier normative sources</summary>','',previous,'','</details>','']
    target=ROOT/'docs/COMPLETE_MANUAL.md';target.write_text('\n'.join(lines)+'\n')
    p=ROOT/'docs/BASELINE_PROVENANCE.json';meta=json.loads(p.read_text())
    meta['manualAssembly']={'currentSourceCount':len(sources),'currentSources':sources,
      'baselineSource':{'archive':'inherited/'+ARCHIVE.name,'member':'docs/COMPLETE_MANUAL.md','sha256':sha(raw)},
      'historicalNavigationChanges':changes,'verificationPerformed':False}
    p.write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'currentChapters':len(sources),'manualBytes':target.stat().st_size,'navigationChanges':len(changes)}))

if __name__=='__main__':main()
