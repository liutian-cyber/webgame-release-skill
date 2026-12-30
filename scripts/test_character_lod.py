#!/usr/bin/env python3
"""Fictional declarations only; no actual model, license or image."""
import hashlib,json,pathlib,subprocess,sys,tempfile,unittest
HERE=pathlib.Path(__file__).resolve().parent
def dig(s):return hashlib.sha256(s.encode()).hexdigest()
def fixture():
    return dict(scope='INTEGRATED_SOFTWARE_VIEWPORT',physical_device=None,
      tool=dict(version='fictional 1.0',official_release_evidence=dig('toy release'),code_license='GPL-3.0-or-later',
           code_license_evidence=dig('toy code license'),bundled_asset_license='CC0-1.0',
           bundled_license_evidence=dig('toy bundled license'),local_authoring=True,tool_code_in_runtime=False,
           claims_all_output_cc0=False,output_scope='GRAPHICAL_DATA_ONLY'), 
      asset_inventory=[dict(asset_id='toy mesh',origin='BUNDLED_CC0',license='CC0-1.0',license_evidence=dig('toy mesh license'),commercial_rights_reviewed=True,attribution_evidence=None),
                       dict(asset_id='toy tunic',origin='ORIGINAL',license='PROJECT_OWNED_REVIEWED',license_evidence=dig('toy tunic rights'),commercial_rights_reviewed=True,attribution_evidence=None)],
      source_sha256=dig('toy master'),candidate_sha256=dig('toy export'),loader_evidence_sha256=dig('toy import'),
      source_triangles=1000,candidate_triangles=500,source_immutable=True,
      animated_claim=False,runtime_animation_count=0,motion_evidence_sha256=None,
      use_case_plan_sha256=dig('toy plan'),planned_roles=[dict(role=s,expected_visible=True,min_display_css=[6,6],plan_evidence_sha256=dig('toy planned '+s)) for s in ['face','eyes','hands','joints']],
      comparisons=[dict(before_context_sha256=dig('toy locked context'),after_context_sha256=dig('toy locked context'),
                        before_frame_sha256=dig('toy raw full'),after_frame_sha256=dig('toy raw low'),
                        actual_scope='INTEGRATED_SOFTWARE_VIEWPORT',device_session_sha256=None,viewport_css=[240,360],before_native_px=[480,720],after_native_px=[480,720],review_sha256=dig('toy manual review'),
                        regions=[dict(role=s,status='VISIBLE_REVIEWED',before_crop_sha256=dig('toy before '+s),
                            after_crop_sha256=dig('toy after '+s),before_source_frame_sha256=dig('toy raw full'),after_source_frame_sha256=dig('toy raw low'),before_box_px=([20,20,24,24] if s in ('face','eyes') else [100,100,24,24]),after_box_px=([20,20,24,24] if s in ('face','eyes') else [100,100,24,24]),occlusion_reason=None,occlusion_evidence_sha256=None,structure_preserved=True,review_sha256=dig('toy roi review '+s)) for s in ['face','eyes','hands','joints']])])
class Test(unittest.TestCase):
    def check(self,v,expect,code=None):
        with tempfile.TemporaryDirectory() as t:
            p=pathlib.Path(t)/'toy.json';p.write_text(json.dumps(v))
            r=subprocess.run([sys.executable,str(HERE/'check_character_lod.py'),str(p)],capture_output=True,text=True)
        self.assertEqual(r.returncode,expect,r.stdout+r.stderr)
        if code:self.assertIn(code,r.stdout)
    def test_valid(self):self.check(fixture(),0,'CONSISTENT DECLARATIONS ONLY')
    def test_program_code_in_runtime(self):
        v=fixture();v['tool']['tool_code_in_runtime']=True;self.check(v,1,'tool-separation')
    def test_unknown_clothing_rights(self):
        v=fixture();v['asset_inventory'][1].update(origin='THIRD_PARTY',license='UNKNOWN',commercial_rights_reviewed=False);self.check(v,1,'asset-rights')
    def test_unknown_third_party_spelled_case(self):
        v=fixture();v['asset_inventory'][1].update(origin='THIRD_PARTY',license=' ＵＮＫＮＯＷＮ ');self.check(v,1,'asset-rights')
    def test_false_output_cc0(self):
        v=fixture();v['tool']['claims_all_output_cc0']=True;self.check(v,1,'tool-separation')
    def test_static_claims_animation(self):
        v=fixture();v['animated_claim']=True;self.check(v,1,'animation-scope')
    def test_missing_face_crop(self):
        v=fixture();v['comparisons'][0]['regions'][0]['before_crop_sha256']=None;self.check(v,1,'roi-visible')
    def test_missing_face_row(self):
        v=fixture();v['comparisons'][0]['regions'].pop(0);self.check(v,1,'roi-coverage')
    def test_camera_changed(self):
        v=fixture();v['comparisons'][0]['after_context_sha256']=dig('different camera');self.check(v,1,'matched-context')
    def test_only_total_metric(self):
        v=fixture();v['comparisons'][0]['regions']=[];self.check(v,1,'roi-coverage')
    def test_face_distortion(self):
        v=fixture();v['comparisons'][0]['regions'][0]['structure_preserved']=False;self.check(v,1,'roi-visible')
    def test_scope_upgrade(self):
        v=fixture();v['scope']='INTEGRATED_PHYSICAL_DEVICE';self.check(v,1,'comparison-scope')
    def test_duplicate_asset_id(self):
        v=fixture();v['asset_inventory'][1]['asset_id']=' ＴＯＹ  ＭＥＳＨ ';self.check(v,1,'asset-identity')
    def test_unknown_tool_license(self):
        v=fixture();v['tool']['bundled_asset_license']='GPL-3.0-or-later';self.check(v,1,'tool-license')
    def test_face_hidden_all(self):
        v=fixture();v['comparisons'][0]['regions'][0].update(status='NOT_VISIBLE_REVIEWED',before_crop_sha256=None,after_crop_sha256=None,before_box_px=None,after_box_px=None,occlusion_reason='toy table occludes this region',occlusion_evidence_sha256=dig('toy verified occlusion'),structure_preserved=None);self.check(v,1,'roi-coverage')
    def test_hand_occluded_explicit(self):
        v=fixture();v['planned_roles'][2]['expected_visible']=False;v['comparisons'][0]['regions'][2].update(status='NOT_VISIBLE_REVIEWED',before_crop_sha256=None,after_crop_sha256=None,before_box_px=None,after_box_px=None,occlusion_reason='toy table occludes this region',occlusion_evidence_sha256=dig('toy verified occlusion'),structure_preserved=None);self.check(v,0,'CONSISTENT DECLARATIONS ONLY')
    def test_unchanged_total_count(self):
        v=fixture();v['candidate_triangles']=1000;self.check(v,1,'lod-count')
    def test_missing_source_record(self):
        v=fixture();v['source_immutable']=False;self.check(v,1,'master-evidence')
    def test_unknown_license_phrase(self):
        v=fixture();v['asset_inventory'][1].update(origin='THIRD_PARTY',license='UNKNOWN LICENSE');self.check(v,1,'asset-rights')
    def test_ccby_missing_attribution(self):
        v=fixture();v['asset_inventory'][1].update(origin='THIRD_PARTY',license='CC-BY-4.0');self.check(v,1,'asset-rights')
    def test_ccby_reviewed_attribution(self):
        v=fixture();v['asset_inventory'][1].update(origin='THIRD_PARTY',license='CC-BY-4.0',attribution_evidence=dig('toy attribution'));self.check(v,0,'CONSISTENT DECLARATIONS ONLY')
    def test_physical_without_device_evidence(self):
        v=fixture();v['scope']='INTEGRATED_PHYSICAL_DEVICE';v['comparisons'][0]['actual_scope']=v['scope'];self.check(v,1,'device-evidence')
    def test_full_frame_as_roi(self):
        v=fixture();row=v['comparisons'][0];row['regions'][0]['before_crop_sha256']=row['before_frame_sha256'];self.check(v,1,'roi-visible')
    def test_hidden_expected_hand_joint(self):
        v=fixture()
        for r in v['comparisons'][0]['regions'][2:]:r.update(status='NOT_VISIBLE_REVIEWED',before_crop_sha256=None,after_crop_sha256=None,before_box_px=None,after_box_px=None,occlusion_reason='toy table occludes this region',occlusion_evidence_sha256=dig('toy verified occlusion'),structure_preserved=None)
        self.check(v,1,'roi-coverage')
    def test_physical_positive_declaration_only(self):
        v=fixture();v['scope']='INTEGRATED_PHYSICAL_DEVICE';v['comparisons'][0]['actual_scope']=v['scope']
        v['physical_device']=dict(device_identity_sha256=dig('toy real device identity'),session_sha256=dig('toy session'),device_evidence_sha256=dig('toy device proof'))
        v['comparisons'][0]['device_session_sha256']=v['physical_device']['session_sha256']
        self.check(v,0,'declared scope=INTEGRATED_PHYSICAL_DEVICE')
    def test_software_scope_forbids_device_claim(self):
        v=fixture();v['physical_device']=dict(device_identity_sha256=dig('toy device'),session_sha256=dig('toy session'),device_evidence_sha256=dig('toy device proof'));self.check(v,1,'device-evidence')
    def test_full_frame_bounds_as_roi(self):
        v=fixture();v['comparisons'][0]['regions'][0]['before_box_px']=[0,0,480,720];self.check(v,1,'roi-visible')
    def test_roi_tiny(self):
        v=fixture();v['comparisons'][0]['regions'][0]['after_box_px']=[20,20,1,1];self.check(v,1,'roi-visible')
    def test_roi_wrong_frame(self):
        v=fixture();v['comparisons'][0]['regions'][0]['after_source_frame_sha256']=dig('other frame');self.check(v,1,'roi-visible')
    def test_legal_occlusion_requires_reason(self):
        v=fixture();v['planned_roles'][2]['expected_visible']=False;v['comparisons'][0]['regions'][2].update(status='NOT_VISIBLE_REVIEWED',before_crop_sha256=None,after_crop_sha256=None,before_box_px=None,after_box_px=None,occlusion_reason=None,occlusion_evidence_sha256=None,structure_preserved=None);self.check(v,1,'roi-visible')
    def test_roi_other_full_frame_digest(self):
        v=fixture();v['comparisons'][0]['regions'][0]['before_crop_sha256']=v['comparisons'][0]['after_frame_sha256'];self.check(v,1,'roi-visible')
    def test_roi_minimum_trivial_plan(self):
        v=fixture();v['planned_roles'][0]['min_display_css']=[1,1];self.check(v,1,'roi-coverage')
    def test_physical_wrong_session(self):
        v=fixture();v['scope']='INTEGRATED_PHYSICAL_DEVICE';v['comparisons'][0]['actual_scope']=v['scope'];v['physical_device']=dict(device_identity_sha256=dig('toy device'),session_sha256=dig('toy session'),device_evidence_sha256=dig('toy device proof'));v['comparisons'][0]['device_session_sha256']=dig('other session');self.check(v,1,'device-evidence')
    def test_cross_group_crop_alias(self):
        for kind in ('box','digest'):
            with self.subTest(kind=kind):
                v=fixture();face=v['comparisons'][0]['regions'][0];hand=v['comparisons'][0]['regions'][2]
                if kind=='box':hand['before_box_px']=face['before_box_px']
                else:hand['after_crop_sha256']=face['after_crop_sha256']
                self.check(v,1,'roi-cross-group')
if __name__=='__main__':unittest.main()
