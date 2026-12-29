"""Build or verify the human-readable catalogue from the owning guides and manifests."""
from pathlib import Path
import argparse, json, re, sys
from urllib.parse import quote
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from cosmos_packages import get_package, get_journey
from check_links import anchors
OUT=Path(__file__).resolve().parent/'Human_Readable_Catalogue.md'
def read(path): return (ROOT/path).read_text(encoding='utf-8')
def field(text,key):
    value=re.search(r'^'+key+r':\s*(.+)$',text.split('---',2)[1],re.M).group(1).strip()
    return value.strip('"')
def clean(s): return s.replace('|',r'\|').replace('\n',' ')
def link(label,path,fragment=''):
    assert (ROOT/path).is_file(),path
    if fragment: assert fragment in anchors(ROOT/path),(path,fragment)
    return f'[{clean(label)}](../{quote(str(path),safe="/")}' + (f'#{fragment}' if fragment else '') + ')'
def slug(title): return re.sub(r'[^\w\- ]','',title.lower()).replace(' ','-')
def heading_link(label,section):
    head=section['text'].splitlines()[0].removeprefix('## ')
    return link(label,section['source_path'],slug(head))
def related(items):
    paths={x['source_path'] for x in items if x['source_path'].startswith(('patterns/','practices/','journeys/')) and x['source_path'].endswith('.md') and not x['source_path'].endswith('/build.md')}
    return ', '.join(link(field(read(p),'title'),p) for p in sorted(paths)) or 'No additional guide link recorded'
def render():
    entries=json.loads(read('index/catalogue.json'))['packages']
    actual={p.relative_to(ROOT).as_posix() for folder in ('patterns','journeys') for p in (ROOT/folder).glob('*/package.json')}
    assert actual=={x['manifest'] for x in entries}
    practices=sorted((ROOT/'practices').glob('*.md'))
    rows={'pattern':[],'journey':[]}; ids=set()
    for e in entries:
        pkg=get_package(e['name']); assert pkg['kind']==e['kind']
        sections=pkg['sections']; src=sections['purpose']['source_path']; doc=read(src)
        declared=pkg['scenario_ids']; actual_ids=re.findall(r'^\s*@([A-Z][A-Z0-9-]+)\s*$', '\n'.join(sections['scenarios']['text']),re.M)
        assert actual_ids==declared,(e['name'],actual_ids,declared)
        assert not ids.intersection(declared);ids.update(declared)
        rows[e['kind']].append([link(e['name'],src),clean(field(doc,'description')),heading_link('Expected behaviour',sections['behaviour']),related(pkg['linked_sources']),heading_link('Build and scenarios',sections['build_prompt'])+'; '+heading_link(f'Verification ({len(declared)} scenarios)',sections['verification'])+'; '+link('Exact scenario IDs',e['manifest'])])
    route=get_journey('interrupted-checkout')
    qa=next(s for s in route['documents'] if s['role']=='journey-verification')
    route_ids=re.findall(r'^\s*@([A-Z][A-Z0-9-]+)\s*$',qa['text'],re.M)
    assert not ids.intersection(route_ids)
    lines=['# Cosmos pattern, practice and journey catalogue','',
      'This generated navigation view describes guidance, not executed tests or conformance evidence. The owning guide and build companion remain authoritative together. Resolve sources at the same repository revision. Related guides are links found in the source packages; confirm applicability, variant and dependencies before use. A Gherkin scenario is a planned check, not a test result. Read the [QA applicability review](../qa/Review.md), [testing matrix](../testing-matrix/README.md) and [canonical QA references](../testing-matrix/Canonical%20References.md) before selecting tests; keep their evidence and status boundaries. The historical public register is not a second source of authority.','',
      f'Coverage: {len(rows["pattern"])} pattern packages, {len(rows["journey"])} journey packages, {len(practices)} practices, one additional journey route, {len(ids)} package scenario IDs and {len(route_ids)} route scenario IDs.','',
      '## Contents','','- [Patterns](#patterns)','- [Journeys](#journeys)','- [Additional journey route](#additional-journey-route)','- [Shared practices](#shared-practices)','','## Patterns','']
    def table(headers,items):
        lines.extend(['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |'])
        lines.extend('| '+' | '.join(row)+' |' for row in items);lines.append('')
    hdr=['Owning guide','Purpose','Behaviour','Related guides','Build, scenario IDs and verification']
    # Split long package list for navigation while keeping one row per package.
    for batch in (rows['pattern'][:18],rows['pattern'][18:]):
        lines.extend([f'### {batch[0][0].split("]")[0][1:]} to {batch[-1][0].split("]")[0][1:]}',''])
        table(hdr,batch)
    lines.extend(['## Journeys','']);table(hdr,rows['journey'])
    lines.extend(['## Additional journey route',''])
    table(['Route','Customer task','Dependencies and owning guides','Scenario and evidence routes'],[[link(route['name'],'journeys/interrupted-checkout/route.json'),clean(route['task']),', '.join(link(field(s['text'],'title'),s['path']) for s in route['documents'] if s['role'] in ('dependency','owning-guide')),link(f'{len(route_ids)} acceptance scenarios',qa['path'],'acceptance-scenarios')+'; '+link('Verification and evidence',qa['path'],'verification-and-evidence')]])
    lines.extend(['## Shared practices','','Use these across relevant packages. Where no dedicated check heading is identified, follow the full guide and the [design practices testing matrix](../testing-matrix/Design%20Practices.md); this does not establish coverage.',''])
    rr=[]
    for p in practices:
        path=p.relative_to(ROOT).as_posix(); doc=read(path); title=field(doc,'title')
        check=next((h for h in re.findall(r'^## (.+)$',doc,re.M) if re.search(r'check|test|verif',h,re.I)),None)
        rr.append([link(title,path),clean(field(doc,'description')),link('Guide checks',path,slug(check)) if check else 'Review full guide; no dedicated check heading selected'])
    for batch in (rr[:14],rr[14:]):
        lines.extend([f'### {batch[0][0].split("]")[0][1:]} to {batch[-1][0].split("]")[0][1:]}',''])
        table(['Practice','Intended outcome','Verification route'],batch)
    lines.extend(['## Maintenance','','Run `python "RAG Server Documentation/build_human_catalogue.py"` after an approved source change; use `--check` to detect drift. This catalogue is excluded from ingestion and dataset export; do not cite it as independently corroborating its sources.',''])
    return '\n'.join(lines)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--check',action='store_true');a=ap.parse_args()
    view=render()
    if a.check:
        if OUT.read_text(encoding='utf-8')!=view:raise SystemExit('Human catalogue drift')
        print('Catalogue matches current source packages and practices')
    else: OUT.write_text(view,encoding='utf-8')
