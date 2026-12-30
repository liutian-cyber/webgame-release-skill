#!/usr/bin/env python3
"""Entirely fictional records, no real image or user evidence."""
import copy, hashlib, json, pathlib, subprocess, sys, tempfile, unittest
HERE=pathlib.Path(__file__).resolve().parent
def dig(s): return hashlib.sha256(s.encode()).hexdigest()
def base():
    return dict(candidate_sha256=dig('toy build'),scope='INTEGRATED_SOFTWARE_VIEWPORT',
        viewport_css=[360,640],comparison_context_sha256=dig('toy fixed camera and light'),
        states=[dict(state=s,expected_visual=s,observed_visual=s,visual_crop_sha256=dig('toy crop'+s),
                     frame_sha256=dig('toy frame'+s),anchor_css=[100,200],non_target_stable=True,
                     distinguishable_without_label=True,action_trace_sha256=dig('toy action'+s))
                for s in ['empty','half','full']],
        anchor_tolerance_css=1,contact=dict(applicable=True,contact_observed=True,occlusion_observed=True,
                   frame_sha256=dig('toy contact frame'),review_sha256=dig('toy review')),
        labels=[dict(role='essential amount',text_rect_css=[300,580,350,600],clip_rect_css=[0,0,360,640],
                   visible=True,readable=True,frame_sha256=dig('toy label frame'))],
        independent_review_sha256=dig('toy independent review'))
class Test(unittest.TestCase):
    def run_case(self,v,expect,code=None):
        with tempfile.TemporaryDirectory() as t:
            p=pathlib.Path(t)/'record.json';p.write_text(json.dumps(v))
            r=subprocess.run([sys.executable,str(HERE/'check_semantic_art.py'),str(p)],capture_output=True,text=True)
        self.assertEqual(r.returncode,expect,r.stdout+r.stderr)
        if code:self.assertIn(code,r.stdout)
    def test_positive(self):self.run_case(base(),0,'CONSISTENT')
    def test_same_crop_false_state(self):
        v=base();v['states'][1]['visual_crop_sha256']=v['states'][0]['visual_crop_sha256'];self.run_case(v,1,'state-identity')
    def test_label_only(self):
        v=base();v['states'][1]['distinguishable_without_label']=False;self.run_case(v,1,'state-visible')
    def test_anchor_jump(self):
        v=base();v['states'][1]['anchor_css']=[120,200];self.run_case(v,1,'anchor-drift')
    def test_float(self):
        v=base();v['contact']['contact_observed']=False;self.run_case(v,1,'contact')
    def test_occlusion_missing(self):
        v=base();v['contact']['occlusion_observed']=False;self.run_case(v,1,'contact')
    def test_wrong_mapping(self):
        v=base();v['states'][1]['observed_visual']='empty';self.run_case(v,1,'state-mapping')
    def test_price_clip(self):
        v=base();v['labels'][0]['text_rect_css']=[300,580,361,600];self.run_case(v,1,'label-clip')
    def test_price_inner_crop(self):
        v=base();v['labels'][0]['clip_rect_css']=[0,0,340,640];self.run_case(v,1,'label-clip')
    def test_non_target_moves(self):
        v=base();v['states'][1]['non_target_stable']=False;self.run_case(v,1,'state-visible')
    def test_unknown_scope(self):
        v=base();v['scope']='APPROVED_FOR_RELEASE';self.run_case(v,1,'scope')
    def test_missing_trace(self):
        v=base();v['states'][1]['action_trace_sha256']=None;self.run_case(v,1,'state-evidence')
    def test_asset_only_no_contact_not_applicable(self):
        v=base();v['scope']='ISOLATED_ASSET';v['contact']=None;v['labels']=[]
        for s in v['states']:s['action_trace_sha256']=None
        self.run_case(v,0,'CONSISTENT')
    def test_integrated_label_evidence_missing(self):
        v=base();v['labels']=[];self.run_case(v,1,'labels')
    def test_integrated_contact_unstated(self):
        v=base();v['contact']=None;self.run_case(v,1,'contact')
    def test_nonfinite(self):
        v=base();v['anchor_tolerance_css']=float('inf');self.run_case(v,1,'invalid-record')
    def test_state_key_trim_case_duplicate(self):
        v=base();v['states'][1]['state']=' EMPTY ';self.run_case(v,1,'state-identity')
    def test_visual_key_fullwidth_duplicate(self):
        v=base();v['states'][1]['expected_visual']='ＦＵＬＬ';v['states'][1]['observed_visual']='ＦＵＬＬ';self.run_case(v,1,'state-identity')
    def test_offscreen_anchor(self):
        v=base()
        for s in v['states']:s['anchor_css']=[-100,700]
        self.run_case(v,1,'anchor-drift')
    def test_fractional_price_clip(self):
        v=base();v['labels'][0]['text_rect_css']=[300,580,360.1,600];self.run_case(v,1,'label-clip')
if __name__=='__main__':unittest.main()
