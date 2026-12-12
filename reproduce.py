"""Recalculate the report from its exported item measurements. Standard library, Python 3.11+.
No model, network, or execution of model outputs. Scope and fields are detailed in README.md.
"""
import hashlib, json, random, re
from pathlib import Path

EXPECTED_DIGEST = "df4c24b29e45f9063b759dac561c5841eeae3b32715549cf020e215eeac2c68e"
EXPECTED = {'archive': {'256': {'available': {'both': 316,
                                   'gap_pp': 9.4,
                                   'high': 325,
                                   'high_only': 9,
                                   'low': 372,
                                   'low_only': 56,
                                   'n': 500,
                                   'neither': 119},
                     'high': {'blank': 1, 'emitted': 500, 'null': 174},
                     'high_when_low_missing': 8,
                     'joint': {'both': 301,
                               'gap_pp': -0.632911,
                               'high': 305,
                               'high_only': 4,
                               'low': 303,
                               'low_only': 2,
                               'n': 316,
                               'neither': 9},
                     'low': {'blank': 0, 'emitted': 500, 'null': 128},
                     'low_when_high_missing': 53,
                     'outcome': {'both': 301,
                                 'gap_pp': 8.6,
                                 'high': 313,
                                 'high_only': 12,
                                 'low': 356,
                                 'low_only': 55,
                                 'n': 500,
                                 'neither': 132}},
             '512': {'available': {'both': 372,
                                   'gap_pp': 9.2,
                                   'high': 374,
                                   'high_only': 2,
                                   'low': 420,
                                   'low_only': 48,
                                   'n': 500,
                                   'neither': 78},
                     'high': {'blank': 0, 'emitted': 500, 'null': 126},
                     'high_when_low_missing': 2,
                     'joint': {'both': 357,
                               'gap_pp': -0.268817,
                               'high': 360,
                               'high_only': 3,
                               'low': 359,
                               'low_only': 2,
                               'n': 372,
                               'neither': 10},
                     'low': {'blank': 0, 'emitted': 500, 'null': 80},
                     'low_when_high_missing': 45,
                     'outcome': {'both': 357,
                                 'gap_pp': 8.4,
                                 'high': 362,
                                 'high_only': 5,
                                 'low': 404,
                                 'low_only': 47,
                                 'n': 500,
                                 'neither': 91}}},
 'diagnostics': {'high': {'cached': 0,
                          'length': 188,
                          'length_missing': 186,
                          'max_output': 512,
                          'nonempty': 500,
                          'stopped_missing': 1,
                          'unparsed_nonempty': 187},
                 'low': {'cached': 0,
                         'length': 130,
                         'length_missing': 130,
                         'max_output': 512,
                         'nonempty': 500,
                         'stopped_missing': 1,
                         'unparsed_nonempty': 131}},
 'replay': {'available': {'both': 310,
                          'gap_pp': 11.2,
                          'high': 313,
                          'high_only': 3,
                          'low': 369,
                          'low_only': 59,
                          'n': 500,
                          'neither': 128},
            'high_when_low_missing': 2,
            'joint': {'both': 219,
                      'gap_pp': 1.935484,
                      'high': 223,
                      'high_only': 4,
                      'low': 229,
                      'low_only': 10,
                      'n': 310,
                      'neither': 77},
            'low_when_high_missing': 39,
            'outcome': {'both': 219,
                        'gap_pp': 8.6,
                        'high': 225,
                        'high_only': 6,
                        'low': 268,
                        'low_only': 49,
                        'n': 500,
                        'neither': 226}},
 'sequence': {'high': {'both': 108,
                       'gap_pp': 8.870968,
                       'high': 112,
                       'high_only': 4,
                       'low': 134,
                       'low_only': 26,
                       'n': 248,
                       'neither': 110},
              'low': {'both': 111,
                      'gap_pp': 8.333333,
                      'high': 113,
                      'high_only': 2,
                      'low': 134,
                      'low_only': 23,
                      'n': 252,
                      'neither': 116}}}

def verify(value,why):
    if not value: raise ValueError(why)
def unique(pairs):
    d=dict(pairs)
    verify(len(d)==len(pairs),'duplicate JSON keys')
    return d
def digest(s):
    return isinstance(s,str) and re.fullmatch('[a-f0-9]{64}',s) is not None

def boxed(text):
    # Only accept a final closed, braced command in the final answer channel.
    hits=list(re.finditer(r'(?<!\\)\\boxed(?![A-Za-z])\s*',text))
    if not hits:return None
    i=hits[-1].end()
    if text[i:i+1]!='{':return None
    depth=1;esc=False
    for j in range(i+1,len(text)):
        if esc:
            esc=False
        elif text[j]=='\\':esc=True
        elif text[j]=='{':depth+=1
        elif text[j]=='}':
            depth-=1
            if depth==0:return text[i+1:j].strip() or None
    return None
def fingerprint(content):
    return None if not content else hashlib.sha256(content.strip().encode('utf8')).hexdigest()
def selftest():
    cases=[(r'X \boxed{11}','11'),(r'\boxed{1} \boxed { 2 }','2'),
           (r'\boxed{\frac{1}{2}}',r'\frac{1}{2}'),(r'\boxed{\{3\}}',r'\{3\}'),
           (r'\boxed{7} later \boxed{9',None),(r'\boxed{}',None),(r'\boxed 3',None),
           (r'3',None),(r'\\boxed{9}',None),(r'\boxedword{2}',None)]
    for text,want in cases:
        if boxed(text)!=want:raise ValueError(text)


def pairs(left,right):
    verify(len(left)==len(right) and len(left)>0,'unmatched observations')
    cells=[sum(x==a and y==b for x,y in zip(left,right)) for a,b in [(1,1),(1,0),(0,1),(0,0)]]
    both,l,r,neither=cells
    verify(sum(cells)==len(left),'nonbinary outcome')
    return dict(n=len(left),low=both+l,high=both+r,both=both,low_only=l,high_only=r,neither=neither,
                gap_pp=round(100*(l-r)/len(left),6))
def describe(lo,hi,have_lo,have_hi):
    joint=[i for i,(a,b) in enumerate(zip(have_lo,have_hi)) if a and b]
    all_matches=pairs(lo,hi)
    shared=pairs([lo[i] for i in joint],[hi[i] for i in joint])
    lone_l=sum(x and not b for x,b in zip(lo,have_hi))
    lone_h=sum(y and not a for y,a in zip(hi,have_lo))
    verify(lone_l-lone_h+shared['low']-shared['high']==all_matches['low']-all_matches['high'],'decomposition')
    return dict(available=pairs(have_lo,have_hi),outcome=all_matches,joint=shared,
                low_when_high_missing=lone_l,high_when_low_missing=lone_h)
def calculate(data):
    selftest()
    rows=data['rows']
    verify(set(data)==set('schema flags seed model build suffix files ledger logs rows'.split()),'metadata keys')
    verify(data['schema']=='paired-box-1' and data['seed']==3407 and data['build']=='b13002','scope')
    verify(len(rows)==500 and [r['i'] for r in rows]==list(range(500)),'missing, reordered, or duplicate IDs')
    keys={'low256','high256','low512','high512'}
    verify(set(data['logs'])==keys and all(digest(h) for h in [data['ledger'],*data['logs'].values(),*data['files'].values()]),'source digests')
    ids=list(range(500));rnd=random.Random(470555);rnd.shuffle(ids)
    schedule=['low','high']*62+['low'];rnd.shuffle(schedule)
    for i,r in enumerate(rows):
        verify(set(r)==set('i b position first gold archive low high'.split()),'unexpected column')
        verify(type(r['b']) is int and type(r['position']) is int and 0<=r['b']<125 and 0<=r['position']<4,'block')
        verify(digest(r['gold']) and r['first']==schedule[r['b']] and ids[4*r['b']+r['position']]==i,'allocation')
        verify(r['low']['rendered_sha256']!=r['high']['rendered_sha256'],'same rendered prompt')
        verify(set(r['archive'])==keys,'missing condition')
        for a in r['archive'].values():
            ok,form,emitted=a
            verify(ok in (0,1) and form in ('text','null','blank') and emitted in (0,1) and (not ok or form=='text'),'archive row')
        for name in ('low','high'):
            a=r[name]
            verify(set(a)==set('value nonempty finish input output cached rendered_sha256'.split()),'unexpected field')
            verify(digest(a['rendered_sha256']) and (a['value'] is None or digest(a['value']) and a['nonempty']),'hash')
            verify(type(a['nonempty']) is bool and a['finish'] in ('length','stop'),'response flags')
            verify(type(a['input']) is int and 0<a['input']<7680 and type(a['output']) is int and 0<a['output']<=512 and a['cached']==0,'token controls')
    def values(arm,subset=rows):
        return [int(r[arm]['value']==r['gold']) for r in subset]
    def have(arm):
        return [int(r[arm]['value'] is not None) for r in rows]
    report=dict(replay=describe(values('low'),values('high'),have('low'),have('high')),sequence={},diagnostics={},archive={})
    for arm in ('low','high'):
        subset=[r for r in rows if r['first']==arm]
        report['sequence'][arm]=pairs(values('low',subset),values('high',subset))
        report['diagnostics'][arm]=dict(
            nonempty=sum(r[arm]['nonempty'] for r in rows),
            length=sum(r[arm]['finish']=='length' for r in rows),
            length_missing=sum(r[arm]['finish']=='length' and r[arm]['value'] is None for r in rows),
            stopped_missing=sum(r[arm]['finish']=='stop' and r[arm]['value'] is None for r in rows),
            unparsed_nonempty=sum(r[arm]['nonempty'] and r[arm]['value'] is None for r in rows),
            max_output=max(r[arm]['output'] for r in rows),cached=sum(r[arm]['cached'] for r in rows))
    for budget in ('256','512'):
        left,right=([r['archive'][arm+budget] for r in rows] for arm in ('low','high'))
        out=describe([a[0] for a in left],[a[0] for a in right],[int(a[1]=='text') for a in left],[int(a[1]=='text') for a in right])
        for arm,seq in [('low',left),('high',right)]:
            out[arm]=dict(null=sum(a[1]=='null' for a in seq),blank=sum(a[1]=='blank' for a in seq),emitted=sum(a[2] for a in seq))
        report['archive'][budget]=out
    return report

def main():
    raw=Path(__file__).with_name('ENVIRONMENT_LOCK.json').read_bytes()
    verify(hashlib.sha256(raw).hexdigest()==EXPECTED_DIGEST,'item ledger changed')
    result=calculate(json.loads(raw,object_pairs_hook=unique))
    verify(result==EXPECTED,'recalculated table mismatch')
    print(json.dumps(result,sort_keys=True,indent=2))
    print('ALL_CHECKS_PASSED')
if __name__=='__main__':main()
