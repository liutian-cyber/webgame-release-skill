"""Explicitly fictional inputs; contains no real project details."""
import copy,json,pathlib,subprocess,sys,tempfile
ROOT=pathlib.Path(__file__).resolve().parents[1]
script=ROOT/'scripts/check_visual_contract.py'
d='1'*64;e='2'*64;f='3'*64;g='4'*64
record={"schema":1,"direction":"Fictional exercise: pale paper and dark ink","theme_source_sha256":d,"theme":{"colors":{"ink":"#222222","paper":"#ffffff","weak":"#eeeeee"},"spacing_css_px":{"base":8},"radius_css_px":{"flat":0},"materials":{"panel":"paper"},"type_min_css_px":{"body":14}},"comparisons":[{"scene":"invented-sample","locale":"en","viewport_css_px":[390,844],"orientation":"portrait","renderer_method":"fictional data only","shared_conditions":"fictional fixed sample","before":{"candidate_sha256":d,"capture_sha256":e},"after":{"candidate_sha256":f,"capture_sha256":g},"texts":[{"role":"body","size_css_px":16,"weight":400,"foreground_token":"ink","background_token":"paper","surface":"solid","fit":True}],"controls":[{"role":"primary","width_css_px":48,"height_css_px":48,"safe_fit":True,"dense_exception":None,"states":{"normal":d,"pressed":e,"selected":{"not_applicable_reason":"fictional one-shot action"},"disabled":f,"loading":g}}]}]}
def run(x,expected,code=None):
 with tempfile.TemporaryDirectory() as tmp:
  p=pathlib.Path(tmp)/"fictional.json";p.write_text(json.dumps(x) if not isinstance(x,str) else x)
  out=subprocess.run([sys.executable,str(script),str(p)],capture_output=True,text=True)
  assert out.returncode==expected,(out.stdout,out.stderr)
  r=json.loads(out.stdout);assert not r["release_approved"] and "invented-sample" not in out.stdout
  if code: assert code in r['issue_codes']+r['manual_review'],r
def modified(fn):
 a=copy.deepcopy(record);fn(a,a['comparisons'][0]);return a
run(record,0,'independent-visual-and-action-review')
run(modified(lambda a,c:c['texts'][0].update(foreground_token='weak')),1,'text-contrast')
run(modified(lambda a,c:c['texts'][0].update(size_css_px=13)),1,'type-size')
run(modified(lambda a,c:c['texts'][0].update(surface='complex')),0,'manual-complex-background')
run(modified(lambda a,c:c['controls'][0].update(width_css_px=43)),1,'control-size')
run(modified(lambda a,c:c['controls'][0].update(width_css_px=35,dense_exception={'reason':'fictional board','touch_capture_sha256':g})),0,'manual-dense-touch')
run(modified(lambda a,c:c['controls'][0].update(safe_fit=False)),1,'control-geometry')
run(modified(lambda a,c:c['controls'][0]['states'].pop('pressed')),1,'state-coverage')
run(modified(lambda a,c:c['controls'][0]['states'].update(normal={'not_applicable_reason':'not allowed'})),1,'state-evidence')
run(modified(lambda a,c:c['before'].update(capture_sha256='absent')),1,'capture-digest')
run(modified(lambda a,c:c.update(orientation='landscape')),1,'viewport-orientation')
run(modified(lambda a,c:a.update(unexpected='do not export this')),1,'record-shape')
run('{"schema":1,"schema":1}',1,'invalid-input')
run(json.loads((ROOT/'resources/visual-contract.json').read_text()),1,'contract-identity')
print('14 fictional fixtures passed: valid values, failures, manual-only cases; no approved release.')
