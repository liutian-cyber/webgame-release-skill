#!/usr/bin/env python3
"""Fictional archive and store readback tests. No network or real publisher data."""
import copy,hashlib,json,os,pathlib,subprocess,sys,tempfile,warnings,zipfile
CHECK=pathlib.Path(__file__).with_name('check_recovered_runtime_release.py')
D=lambda b:hashlib.sha256(b).hexdigest()
RUNTIME=[('index.html',b'<!doctype html><script src="game.js"></script>'),('game.js',b'/* fictional game */'),('assets/art.png',b'fictional art bytes')]
META=[('hosting.json',b'{"fictional":true}'),('.gitignore',b'fictional ignore')]
def inventory(rows):return [{'path':n,'sha256':D(b),'bytes':len(b)} for n,b in rows]
def archive(p,rows,compression=zipfile.ZIP_DEFLATED):
 with warnings.catch_warnings():
  warnings.simplefilter('ignore',UserWarning)
  with zipfile.ZipFile(p,'w',compression) as z:
   for n,b in rows:z.writestr(n,b)
def run(label,mut=None,src=None,packed=None,readback=None,recompress_readback=False,readback_alias=None,corrupt=False,want='RUNTIME_DISTRIBUTION_BYTES_CONSISTENT_ONLY',block=None):
 if not CHECK.exists():raise AssertionError('RED: previous core lacks recovered runtime release checker')
 with tempfile.TemporaryDirectory() as td:
  td=pathlib.Path(td);s=td/'source.zip';c=td/'candidate.zip';b=td/'download.zip';r=td/'record.json'
  archive(s,src if src is not None else RUNTIME+META)
  archive(c,packed if packed is not None else RUNTIME,zipfile.ZIP_STORED)
  if corrupt:c.write_bytes(c.read_bytes().replace(b'fictional game',b'fictional damE',1))
  if readback_alias=='same':b=c
  elif readback_alias=='hardlink':os.link(c,b)
  elif readback is None and not recompress_readback:b.write_bytes(c.read_bytes())
  else:archive(b,RUNTIME if readback is None else readback)
  rec={'schema':1,'deployment':{'deployed_revision':'a'*40,'recovered_revision':'a'*40,'deployment_evidence':'fictional-deploy-record','source_fetch_evidence':'fictional-source-record'},'runtime_inventory':inventory(RUNTIME),
     'excluded_metadata':[{**row,'review_evidence':'fictional-not-runtime'} for row in inventory(META)],
     'listing':{'operation':'UPDATE_EXISTING','prior_item':'fictional-item','updated_item':'fictional-item','readback_item':'fictional-item','expected_slot':'fictional-browser-file','readback_slot':'fictional-browser-file','update_status':'CONFIRMED','official_readback_evidence':'fictional-official-download'},
     'host':{'build_sha256':D(c.read_bytes()),'iframe_build':'MATCHED','natural_play':'PASS','save_relaunch':'FAIL','overlay_safe_area':'FAIL','evidence_ref':'fictional-host-run'}}
  if mut:mut(rec)
  r.write_text(json.dumps(rec))
  res=subprocess.run([sys.executable,str(CHECK),str(s),str(c),str(b),str(r)],capture_output=True,text=True)
  assert res.returncode==(1 if want=='HOLD' else 0),(label,res.stdout,res.stderr)
  o=json.loads(res.stdout)
 assert o['status']==want and all(o[k] is False for k in ('official_source_authenticated','official_download_origin_verified','platform_host_verified','release_authorized')),(label,o)
 if block:assert block in o['declared_blockers'],(label,o)
 print('PASS',label)
H='HOLD'
run('source projection exact; official download same bytes; host save still failed',block='host-save-relaunch')
run('same runtime bytes with recompressed official download are not exact store bytes',recompress_readback=True,want=H)
run('source deployed revision not current recovered revision',lambda r:r['deployment'].update(recovered_revision='b'*40),want=H)
run('source fetch evidence missing',lambda r:r['deployment'].update(source_fetch_evidence=''),want=H)
run('changed runtime source bytes',src=[('index.html',b'changed')]+RUNTIME[1:]+META,want=H)
run('new unlisted file not silently ignored',src=RUNTIME+META+[('extra.js',b'new')],want=H)
run('omitted reviewed runtime path',packed=RUNTIME[:-1],want=H)
run('changed candidate byte content',packed=RUNTIME[:-1]+[('assets/art.png',b'changed')],want=H)
run('metadata included in platform package',packed=RUNTIME+META,want=H)
run('arbitrary runtime exclude does not bypass exact whitelist',lambda r:r['excluded_metadata'].append({**inventory([RUNTIME[-1]])[0],'review_evidence':'fake'}),want=H)
run('metadata digest mismatch',lambda r:r['excluded_metadata'][0].update(sha256='b'*64),want=H)
run('duplicate runtime manifest',lambda r:r['runtime_inventory'].append(r['runtime_inventory'][0]),want=H)
run('duplicate source ZIP entry',src=RUNTIME+META+[RUNTIME[0]],want=H)
run('case collision in ZIP',src=RUNTIME+META+[('INDEX.HTML',b'bad')],want=H)
run('path escape rejected',src=RUNTIME+META+[('../bad',b'bad')],want=H)
run('Git internals must not be archived',src=RUNTIME+META+[('.git/config',b'fictional')],want=H)
run('readback different item',lambda r:r['listing'].update(readback_item='fictional-other'),want=H)
run('readback different slot',lambda r:r['listing'].update(readback_slot='fictional-other'),want=H)
run('unknown update outcome no success',lambda r:r['listing'].update(update_status='UNKNOWN'),want=H)
run('separate old host iframe state',lambda r:r['host'].update(iframe_build='UNKNOWN'),block='host-build-identity')
run('host candidate hash differs',lambda r:r['host'].update(build_sha256='f'*64),block='host-build-identity')
run('host all declared pass still never grants approval',lambda r:r['host'].update(save_relaunch='PASS',overlay_safe_area='PASS'))
run('host overlay fail separate from real play success',block='host-overlay-safe-area')
run('unknown host untested honest',lambda r:r['host'].update(iframe_build='UNKNOWN',natural_play='NOT_TESTED',save_relaunch='NOT_TESTED',overlay_safe_area='NOT_TESTED',evidence_ref=None,build_sha256=None),block='host-natural-play')
run('same local file is not independent official download readback',readback_alias='same',want=H)
run('same inode hardlink is not independent download readback',readback_alias='hardlink',want=H)
run('candidate CRC corruption rejected even if readback copy identical',corrupt=True,want=H)
