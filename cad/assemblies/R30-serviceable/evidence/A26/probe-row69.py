"""Read-only candidate optical routes against the current native assembly."""
from pathlib import Path
import json,math,hashlib,traceback
import adsk
import adsk.core as core

SOURCE='assemblies/R30-serviceable/native/AgentDock_R30_A25_ReaderMounts.f3d'
LEDS=[('D1','SLOT1',(151,69),(151,69)),('D2','SLOT2',(166,69),(166,69)),('D3','SLOT3',(181,69),(181,69)),('D4','REC',(186,59),(196,69)),('D7','VALID',(152,28),(140,69))]

def rod(H,M,A,p,q,r):
 d=[q[i]-p[i] for i in range(3)];length=math.sqrt(sum(x*x for x in d));b=H.cyl(0,0,0,r,length)
 if abs(d[0])+abs(d[1])>1e-8:
  t=core.Matrix3D.create();t.setToRotation(math.atan2(math.hypot(*d[:2]),d[2]),core.Vector3D.create(-d[1],d[0],0),A.point(0,0,0));assert M.transform(b,t)
 return H.moved(b,*p)

def run(ns,mode):
 A,C,H,M,CAD=(ns[k] for k in ('A','C','H','M','CAD'));ev=CAD/'assemblies/R30-serviceable/evidence/A26';ev.mkdir(parents=True,exist_ok=True)
 def put(n,v):(ev/n).write_text(json.dumps(v,indent=2)+'\n')
 old=None
 try:
  put('probe-status.json',{'state':'running'});ns['load']('cloud_sync').close_launcher(A.APP,require_empty=False);old=A.APP.activeDocument
  rec=json.loads((CAD/'registry/fusion-cloud-map.json').read_text())['files'][SOURCE];assert hashlib.sha256((CAD/SOURCE).read_bytes()).hexdigest()==rec['sha256'];df=A.APP.data.findFileById(rec['file_id']);assert df.isComplete and df.latestVersion.versionNumber==rec['version']
  assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(CAD/SOURCE)));C.activate();A.colors();A.REPORT={};_,w=A.component('_optics_probe');H.WORK=w
  S=ns['load']('r30_shell');S.A=A;S.C=C;S.H=H;S.M=M;F=ns['load']('r30_readers');F.S=S
  fixed=S.visible();rows=[]
  for ref,signal,p,q in LEDS:
   start=(*p,16);end=(*q,71.8);body=rod(H,M,A,start,end,1.7)
   near=[r for r in fixed if 'LED_0805' in r[0] and all(abs((r[2]['min'][j]+r[2]['max'][j])/2-p[j])<.01 for j in range(2))]
   assert len(near)==1,(ref,len(near))
   outside_cover=[r for r in fixed if not r[0].startswith('AD-R30A14_FRONT_') and 'LIGHT_GUIDE' not in r[0]]
   hits=F.pairs([(ref,body,H.bounds(body))],outside_cover)
   cup=H.box(p[0]-2.5,p[1]-2.5,14.9,5,5,8)
   cuphits=F.pairs([('pickup_outer_reserve',cup,H.bounds(cup))],fixed)
   rows.append({'ref':ref,'signal':signal,'source_native':near[0][0],'source_bounds':near[0][2],'rod_start_mm':start,'rod_end_mm':end,'rod_plus_sleeve_diameter_mm':3.4,'length_mm':math.dist(start,end),'rod_hits_except_reworked_cover':hits,'pickup_outer_reserve_hits':cuphits})
  rail=H.box(135,65.5,62,68,8,5.5);rail_hits=F.pairs([('output_rail_reserve',rail,H.bounds(rail))],[r for r in fixed if not r[0].startswith('AD-R30A14_FRONT_') and 'LIGHT_GUIDE' not in r[0]])
  put('route-study-row69.json',{'source':SOURCE,'routes':rows,'output_rail_reserve_hits':rail_hits,'note':'Read-only coarse fit probes; no printed mounting, optical efficiency or actual rod material/diameter qualified.'})
  assert A.APP.activeDocument.close(False)
  if old and old.isValid:old.activate()
  (ev/'probe-row69.py').write_bytes(Path(__file__).read_bytes());put('probe-status.json',{'state':'complete','remaining_documents':A.APP.documents.count});A.APP.userInterface.messageBox('Optical route study saved; own document closed.')
 except Exception:
  put('probe-status.json',{'state':'failed','error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())
