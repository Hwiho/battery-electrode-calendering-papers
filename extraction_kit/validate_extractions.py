"""Domain checks for Rollpress extraction data. Run: python validate_extractions.py
Uses Python standard library; this is not a general JSON Schema validator.
"""
from pathlib import Path
import copy, hashlib, json, math, sys
ROOT = Path(__file__).resolve().parent
def read(name): return json.loads((ROOT/name).read_text(encoding='utf-8-sig'))

def check(p, fields):
    errors=[]
    def must(ok, message):
        if not ok: errors.append(p['paper_id']+': '+message)
    def idx(rows,key):
        ids=[r.get(key) for r in rows]
        must(None not in ids and len(ids)==len(set(ids)), 'missing/duplicate '+key)
        return {r.get(key):r for r in rows}
    sources=idx(p.get('sources',[]),'source_id')
    materials=idx(p.get('material_systems',[]),'material_id')
    conditions=idx(p.get('conditions',[]),'condition_id')
    obs=idx(p.get('observations',[]),'observation_id')
    apps=idx(p.get('applications',[]),'application_id')
    reviews=idx(p.get('field_review',[]),'field_id')
    must(set(reviews)==fields,'field dictionary coverage mismatch')
    for c in conditions.values():
        must(c.get('material_id') is None or c['material_id'] in materials,'unknown condition material')
        must(c.get('parent_condition_id') is None or c['parent_condition_id'] in conditions,'unknown parent condition')
    for oid,o in obs.items():
        must(o.get('paper_id')==p['paper_id'],oid+': paper mismatch')
        must(o.get('field_id') in fields,oid+': unknown field')
        must(o.get('condition_id') is None or o['condition_id'] in conditions,oid+': unknown condition')
        must(o.get('material_id') is None or o['material_id'] in materials,oid+': unknown material')
        src=o.get('source',{});sid=src.get('source_id')
        must(sid in sources,oid+': unknown source')
        if sid in sources and sources[sid].get('kind') in {'pdf','remote_pdf'}:
            page=src.get('pdf_page')
            must(type(page) is int and 1<=page<=sources[sid].get('page_count',0),oid+': invalid PDF page')
        numeric=['value_number','value_lower','value_upper','value_normalized','uncertainty_value']
        for k in numeric:
            v=o.get(k)
            must(v is None or (type(v) in (int,float) and math.isfinite(v)),oid+': invalid '+k)
        if o.get('status') in {'not_reported','not_applicable','not_reviewed','source_unavailable','unreadable'}:
            must(all(o.get(k) is None for k in numeric[:4]),oid+': missing information converted to number')
        lo,hi=o.get('value_lower'),o.get('value_upper')
        if lo is not None and hi is not None:must(lo<=hi,oid+': inverted range')
        kind=o.get('value_kind')
        must(kind in {'exact','approximate','range','censored','categorical','unreviewed'},oid+': invalid value_kind')
        if kind=='range':must(lo is not None and hi is not None,oid+': range lacks endpoints')
        if kind=='censored':must(o.get('comparison_operator') in {'<','<=','>','>='},oid+': missing bound operator')
        if kind=='approximate':must(o.get('approximate') is True,oid+': approximation flag missing')
        if o.get('value_normalized') is not None:
            must(bool(o.get('unit_normalized')) and bool(o.get('conversion_formula')),oid+': normalized value lacks unit/formula')
        n=o.get('n_value')
        if n is not None:must(type(n) is int and n>=1 and bool(o.get('n_kind')),oid+': invalid replicate count/unit')
        if o.get('review_status')=='verified':
            must(kind!='unreviewed',oid+': unreviewed value marked verified')
            must(src.get('visual_check')!='pending',oid+': pending visual check marked verified')
            if src.get('extraction_method') in {'table_read','figure_digitized','ocr','equation_transcribed'}:
                must(src.get('visual_check')=='verified',oid+': non-body source lacks visual verification')
    for aid,a in apps.items():
        must(a.get('paper_id')==p['paper_id'],aid+': paper mismatch')
        must(bool(a.get('evidence_ids')) and set(a.get('evidence_ids',[]))<=set(obs),aid+': missing/unknown evidence')
        must(set(a.get('ax_lanes',[]))<={'AX-1','AX-2','AX-3','AX-4','AX-5'},aid+': invalid AX lane')
        must(set(a.get('gates',[]))<={'G0','G1','G2','G3','G4','G5','G7'},aid+': invalid roadmap gate')
        must(bool(a.get('transfer_limit')) and bool(a.get('local_validation')),aid+': missing transfer/validation note')
    if p.get('review_status') in {'complete_main_text','complete_with_supplement'}:
        scope=p.get('review_scope',{})
        must(bool(sources) and bool(obs),'completion requires sources and observations')
        must(all(scope.get(k) is True for k in ['main_text','tables','figures','numeric_values_checked']),'completion requires main-text/numeric review')
        must(all(x.get('status') in {'reviewed','not_reported','not_applicable'} for x in reviews.values()),'completion has unresolved fields')
        must(all(o.get('review_status')=='verified' for o in obs.values()),'completion has unverified observations')
        if p['review_status']=='complete_with_supplement':must(scope.get('supplement') is True,'supplement not reviewed')
    return errors

def main():
    fields_list=read('data/field_dictionary.json');fields={x['field_id'] for x in fields_list}
    errors=[] if len(fields)==len(fields_list) else ['duplicate field IDs']
    papers=read('data/papers.json');packets=[json.loads(f.read_text(encoding='utf-8-sig')) for f in sorted((ROOT/'paper_packets').glob('P*.json'))]
    if {p['paper_id'] for p in packets}!={p['id'] for p in papers}:errors.append('registry/packet mismatch')
    for p in packets: errors.extend(check(p,fields))
    for key,idkey in [('observations','observation_id'),('applications','application_id')]:
        a={r[idkey]:r for p in packets for r in p[key]};b={r[idkey]:r for r in read('data/'+key+'.json')}
        if a!=b:errors.append('packet/master mismatch: '+key)
    sources=read('data/sources.json')
    for s in sources:
        f=ROOT/s['file']
        if not f.is_file(): errors.append('missing PDF: '+s['source_id'])
        elif hashlib.sha256(f.read_bytes()).hexdigest()!=s['sha256']:errors.append('PDF hash changed: '+s['source_id'])
    sample=next(p for p in packets if p['observations'])
    tests=[
      ('premature_completion',lambda p:p.update(review_status='complete_main_text')),
      ('unknown_field',lambda p:p['observations'][0].update(field_id='DOES_NOT_EXIST')),
      ('invalid_page',lambda p:p['observations'][0]['source'].update(pdf_page=99999)),
      ('unreviewed_verified',lambda p:p['observations'][0].update(review_status='verified',value_kind='unreviewed')),
      ('missing_as_zero',lambda p:p['observations'][0].update(status='not_reported',value_number=0)),
      ('invented_gate',lambda p:p['applications'][0].update(gates=['G6']))]
    for name,mutate in tests:
        p=copy.deepcopy(sample);mutate(p)
        if not check(p,fields):errors.append('negative test missed: '+name)
    result={'errors':errors,'paper_count':len(packets),'field_count':len(fields),'source_pdf_count':len(sources),'observation_count':sum(len(p['observations']) for p in packets),'complete_papers':sum(p['review_status'].startswith('complete') for p in packets),'negative_tests':len(tests),'pdf_hashes_checked':len(sources),'limitations':['Integrity checks do not establish scientific correctness.','Pilot records are partial; numeric transcription/full review remain unfinished.','P053 has machine OCR pending visual verification; '+str(sum(not p.get('sources') or not any(s.get('kind')=="pdf" for s in p['sources']) for p in packets))+' papers lack local PDFs.']}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return bool(errors)
if __name__=='__main__':sys.exit(main())
