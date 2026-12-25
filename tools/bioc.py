import sys, json, re, html
for f in sys.argv[1:]:
    d = json.load(open(f)); d = d[0] if isinstance(d, list) else d
    doc = d['documents'][0]; ps = doc['passages']
    print('=' * 10, f, [p['text'] for p in ps if p['infons'].get('section_type') == 'TITLE'][:1])
    for p in ps:
        t = p['infons'].get('type', '')
        if t in ('table_caption', 'table'):
            x = p['infons'].get('xml') if t == 'table' else None
            if x:
                rows = re.findall(r'<tr.*?</tr>', x, re.S)
                for r in rows: print('   ', ' | '.join(html.unescape(re.sub('<[^>]+>', '', c)).strip() for c in re.findall(r'<t[dh][^>]*>.*?</t[dh]>', r, re.S)))
            else: print('--', p['text'][:250])
