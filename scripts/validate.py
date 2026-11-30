from pathlib import Path
import re
root=Path(__file__).resolve().parents[1]
skills=list((root/'skills').glob('*/SKILL.md'))
assert len(skills)==5
for p in skills:
    text=p.read_text(encoding='utf-8');front=text.split('---',2)[1]
    assert re.search(r'^name:\s*'+re.escape(p.parent.name)+r'\s*$',front,re.M)
    assert re.search(r'^description:\s*\S',front,re.M)
    for link in re.findall(r'\]\(([^)]+)\)',text):
        if '://' not in link and not link.startswith('#'):assert (p.parent/link.split('#')[0]).exists(),(p,link)
for required in ('LICENSE','ATTRIBUTION.md','engineering-rules.md','examples/growth-dashboard-brief.md'):
    assert (root/required).is_file()
assert 'C:\\Users\\elida' not in (root/'README.md').read_text(encoding='utf-8')
print('Five skills, local linked references, reuse notices and fictional-data exercise validated')
