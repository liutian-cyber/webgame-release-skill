#!/usr/bin/env python3
"""Synthetic, invented data only. These tests judge the reported-evidence contract, not art."""
import copy, json, pathlib, subprocess, sys, tempfile
ROOT=pathlib.Path(__file__).resolve().parents[1]
SCRIPT=ROOT/'scripts/check_visual_contract.py'
D,E,F,G,H,I,J,K,L,M,N,O=('0123456789ab'[i]*64 for i in range(12))
# Imaginary floating paper garden. All metadata, measurements and digests below are fabricated solely to test the contract.
record={"schema":2,"direction":"Fictional paper garden", "theme_source_sha256":D,
"theme":{"colors":{"ink":"#222222","paper":"#ffffff"},"spacing_css_px":{"base":8},"radius_css_px":{"flat":0},"materials":{"panel":"paper"},"type_min_css_px":{"body":14}},
"comparisons":[{"scene":"fictional unbuilt garden", "locale":"en","viewport_css_px":[640,360],"orientation":"landscape","renderer_method":"synthetic test input", "shared_conditions":"synthetic matched camera and time", "before":{"candidate_sha256":D,"capture_sha256":E},"after":{"candidate_sha256":F,"capture_sha256":G},"texts":[{"role":"body","size_css_px":16,"weight":400,"foreground_token":"ink","background_token":"paper","surface":"solid","fit":True}],"controls":[{"role":"primary","width_css_px":48,"height_css_px":48,"safe_fit":True,"dense_exception":None,"states":{"normal":D,"pressed":E,"selected":{"not_applicable_reason":"fictional one-shot action"},"disabled":F,"loading":G}}]}],
"live_scene":{"comparison_index":0,"scope":"ISOLATED_RUNTIME","actual_runtime_capture":True,"same_camera_state":True,"native_display_size":True,"motion_candidate_sha256":F,
"motion_samples":[{"elapsed_ms":0,"capture_sha256":G,"action_state_sha256":H},{"elapsed_ms":1800,"capture_sha256":I,"action_state_sha256":J}],
"foreground":{"kind":"FIXED_CAMERA_COMPOSITE","camera_constraint":"FIXED_RELATIVE_FOREGROUND","view_lock_evidence_sha256":K,"live_state_binding_sha256":L,"unsupported_view_behavior":"HIDE_OVERLAY"},
"reflection":{"kind":"LIVE_SECOND_RENDER","target_px":[320,180],"draws_off":13,"draws_on":26,"triangles_off":1234,"triangles_on":2468,"refresh_interval_ms":180,"measurement_scope":"SOFTWARE_BROWSER","metric":"CPU_SUBMIT_MS","p95_ms":8.0,"budget_p95_ms":12.0,"sample_evidence_sha256":M,"first_target_sha256":N,"moved_target_sha256":O,"device_fps_claim":False},
"geospatial":{"reference_crs":"FICTIONAL_GRID","registered_crs":"FICTIONAL_GRID","reference_extent":[0,0,12000,12000],"registered_extent":[3000,4000,9000,10000],"reference_date":"2020-04-01","source_date":"2020-04-01","date_difference_review_sha256":None,"source_asset_sha256":D,"registered_texture_sha256":E,"license_evidence_sha256":F,"attribution":"Fictional source credit","attribution_evidence_sha256":G,"texture_source_pixel_m":10,"elevation_source_pixel_m":30,"claimed_texture_pixel_m":10,"claimed_elevation_pixel_m":30},
"route":{"budget_minutes":15,"elapsed_minutes":8,"decision":"ADVANCE_PRIVATE_GATE","technical_status":"PASS","maker_id":"synthetic-maker","reviews":[{"reviewer_id":"synthetic-art-a","verdict":"ACCEPT_DIRECTION","evidence_sha256":H,"observation":"fictional review A"},{"reviewer_id":"synthetic-art-b","verdict":"ACCEPT_DIRECTION","evidence_sha256":I,"observation":"fictional review B"}]}}}

def changed(fn):
    a=copy.deepcopy(record)
    fn(a,a['live_scene'])
    return a

def run(name,fixture,expected,issue=None):
    with tempfile.TemporaryDirectory() as t:
        p=pathlib.Path(t)/'synthetic.json';p.write_text(json.dumps(fixture),encoding='utf-8')
        cmd=subprocess.run([sys.executable,str(SCRIPT),str(p)],capture_output=True,text=True)
        assert cmd.returncode==expected,(name,cmd.stdout,cmd.stderr)
        r=json.loads(cmd.stdout)
        assert r['status']==('HOLD' if expected else 'MEASUREMENTS_CONSISTENT_ONLY'),(name,r)
        assert r['release_approved'] is False and 'synthetic-maker' not in cmd.stdout and 'fictional unbuilt garden' not in cmd.stdout,(name,r)
        if issue: assert issue in r['issue_codes']+r['manual_review'],(name,r)
        print('PASS',name)

run('schema 2 accepts a reported consistent private-gate record',record,0,'independent-live-scene-review')
run('static concept cannot stand in for real runtime',changed(lambda a,s:s.update(actual_runtime_capture=False)),1,'live-scene-native-evidence')
run('same-camera evidence cannot be silently mismatched',changed(lambda a,s:s.update(same_camera_state=False)),1,'live-scene-native-evidence')
run('motion must be bound to the compared candidate',changed(lambda a,s:s.update(motion_candidate_sha256=D)),1,'live-scene-candidate-binding')
run('static image repeated across time cannot prove motion',changed(lambda a,s:s['motion_samples'][1].update(capture_sha256=G,action_state_sha256=H)),1,'live-scene-motion')
run('unconstrained camera cannot claim fixed foreground validity',changed(lambda a,s:s['foreground'].update(camera_constraint='FREE')),1,'fixed-foreground-scope')
run('software render cannot support physical device FPS',changed(lambda a,s:s['reflection'].update(device_fps_claim=True)),1,'reflection-device-fps-scope')
run('reflection must actually change with scene movement',changed(lambda a,s:s['reflection'].update(moved_target_sha256=N)),1,'reflection-motion-evidence')
run('reflection budget overrun cannot advance',changed(lambda a,s:s['reflection'].update(p95_ms=13.0)),1,'reflection-budget-overrun')
run('distant geospatial patch cannot be misregistered',changed(lambda a,s:s['geospatial'].update(registered_extent=[22000,35000,29000,40000])),1,'geospatial-registration')
run('different CRS requires conversion to reference frame',changed(lambda a,s:s['geospatial'].update(registered_crs='FICTIONAL_OTHER_GRID')),1,'geospatial-registration')
run('different observation date needs specific review',changed(lambda a,s:s['geospatial'].update(source_date='2020-05-01')),1,'geospatial-date-review')
run('different date with documented review is not automatic rejection',changed(lambda a,s:s['geospatial'].update(source_date='2020-05-01',date_difference_review_sha256=H)),0,'independent-live-scene-review')
run('10m texture cannot imply 10m elevation',changed(lambda a,s:s['geospatial'].update(claimed_elevation_pixel_m=10)),1,'geospatial-resolution-claim')
run('missing attribution evidence must hold',changed(lambda a,s:s['geospatial'].update(attribution_evidence_sha256=None)),1,'geospatial-rights-evidence')
run('technical pass cannot override visual rejection',changed(lambda a,s:s['route']['reviews'][1].update(verdict='HOLD')),1,'live-scene-art-hold')
run('maker is not independently reviewing their own scene',changed(lambda a,s:s['route']['reviews'][1].update(reviewer_id='synthetic-maker')),1,'live-scene-review-independence')
run('review aliases cannot differ only in case or spacing',changed(lambda a,s:s['route']['reviews'][1].update(reviewer_id=' Synthetic-Art-A ')),1,'live-scene-review-independence')
run('maker cannot masquerade via full-width characters',changed(lambda a,s:s['route']['reviews'][1].update(reviewer_id='ＳＹＮＴＨＥＴＩＣ-maker')),1,'live-scene-review-independence')
run('format-control alias is not safe identity evidence',changed(lambda a,s:s['route']['reviews'][1].update(reviewer_id='synthetic-art-a\u200b')),1,'live-scene-review-independence')
run('exhausted route budget forbids more experimentation',changed(lambda a,s:s['route'].update(elapsed_minutes=18,decision='CONTINUE')),1,'live-scene-route-budget')
run('explicit private hold is not approval',changed(lambda a,s:s['route'].update(decision='HOLD')),1,'live-scene-route-hold')
run('one reviewer cannot replace two independent reviewers',changed(lambda a,s:s['route']['reviews'].pop()),1,'live-scene-review-independence')
run('unsupported visual method can be absent, not invented',changed(lambda a,s:s.update(foreground=None,reflection=None,geospatial=None)),0,'independent-live-scene-review')
run('schema 1 remains backward compatible',dict((k,v) for k,v in {**record,'schema':1}.items() if k!='live_scene'),0,'independent-visual-and-action-review')
print('25 fictional fixtures; evidence consistency only, no release approved.')
