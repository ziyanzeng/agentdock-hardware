"""Prepare two small A09-derived fit plates using the existing X1C process."""
from pathlib import Path
import argparse,hashlib,json,shutil,subprocess,zipfile
import xml.etree.ElementTree as ET
import package_r29 as mesh
from review_r31_print import basis,transform,assess,write_stl
from check_p02_print import inspect
CAD=Path(__file__).resolve().parents[1]
OUT=CAD/'prototypes/P07-a09-fit'
PLATES={'Team17_P07-V1_NFCFit_QTY1set_X1C_PLA_0p4':{'P07_N1_NFC_BackGuide':[35,40],'P07_N2_NFC_Front':[85,40],'P07_N3_Card_32x60x3':[135,40]},
        'Team17_P07-V1_PanelBondFit_QTY1set_X1C_PLA_0p4':{'P07_P1_FloorAndPost':[30,38],'P07_P2_ButtonBeam':[30,90],'P07_P3_CoverGauge':[155,40],'P07_G1_SeamLeft':[160,105],'P07_G2_SeamRight':[190,105]}}

def put(n,v):(OUT/'evidence'/n).write_text(json.dumps(v,indent=2)+'\n')

def prepare():
    for d in ('stl','plates','projects','print','profiles','images','evidence'):(OUT/d).mkdir(exist_ok=True)
    data=json.loads((OUT/'evidence/design.json').read_text());meshes={};records=[]
    for p in data['parts']:
        src=CAD/p['stl'];assert hashlib.sha256(src.read_bytes()).hexdigest()==p['stl_sha256']
        vs,ts,qa=mesh.read_stl(src);assert abs(qa['volume_mm3']/p['volume_mm3']-1)<.003
        orient=assess(vs,ts,basis(p['print_up']));points,_=transform(vs,orient['matrix'])
        dest=OUT/'stl'/(p['name']+'.stl');write_stl(dest,points,ts);m=mesh.read_stl(dest);meshes[p['name']]=m
        assert max(abs(v) for v in m[2]['min_mm'])<.001
        assert abs(m[2]['volume_mm3']/qa['volume_mm3']-1)<.0001
        records.append({'name':p['name'],'orientation':orient,'mesh':m[2]})
    mesh.OUT=OUT
    for code,layout in PLATES.items():
        rows=[{'name':n,'xy_mm':xy} for n,xy in layout.items()];mesh.three_mf(code,rows,meshes)
        # The generic packager's historical title does not describe this derived specimen set.
        path=OUT/'plates'/(code+'.3mf')
        with zipfile.ZipFile(path) as z:files={n:z.read(n) for n in z.namelist()}
        model=ET.fromstring(files['3D/3dmodel.model']);model.find('{'+mesh.NS+'}metadata').text=code+' — eight-part A09 fit study, not full device'
        files['3D/3dmodel.model']=ET.tostring(model,encoding='utf-8',xml_declaration=True)
        with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
            for n,b in files.items():z.writestr(n,b)
        bounds=[(n,xy,[xy[i]+meshes[n][2]['max_mm'][i] for i in range(2)]) for n,xy in layout.items()]
        for n,lo,hi in bounds:
            assert min(lo)>=28 and max(hi)<=238,(n,lo,hi)
            for nn,ll,hh in bounds:
                if n<nn:assert hi[0]+10<=ll[0] or hh[0]+10<=lo[0] or hi[1]+10<=ll[1] or hh[1]+10<=lo[1],(n,nn)
    source=CAD/'assemblies/R31-simple/manufacturing/A09-candidate/profiles';provenance=[]
    for name in ('machine.json','filament.json','process-supported.json'):
        p=source/name;shutil.copyfile(p,OUT/'profiles'/name);provenance.append({'source':str(p.relative_to(CAD)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'target':name})
    put('preparation.json',{'parts':records,'plates':PLATES,'profiles':provenance,'settings_changes':None,'automatic_support_enabled':True,'physical_validation':False})
    print('Eight closed specimen meshes, two spaced plates, unchanged X1C/PLA/0.4 process.',flush=True)

def slice_plates():
    commands=[];results=[]
    for code,layout in PLATES.items():
        for sliced in (False,True):
            kind='print' if sliced else 'projects';dest=code+('.gcode.3mf' if sliced else '.3mf');folder=OUT/'evidence/cli-output'/kind/code;folder.mkdir(parents=True,exist_ok=True)
            command=['/Applications/BambuStudio.app/Contents/MacOS/BambuStudio','--datadir','/tmp/agentdock-p07-review-config','--debug','2',
                     '--load-settings',str(OUT/'profiles/machine.json')+';'+str(OUT/'profiles/process-supported.json'),
                     '--load-filaments',str(OUT/'profiles/filament.json'),'--curr-bed-type','Textured PEI Plate','--arrange','0','--orient','0']
            if sliced:command+=['--slice','0']
            command+=['--outputdir',str(folder),'--export-3mf',dest,str(OUT/'plates'/(code+'.3mf'))]
            with (OUT/'evidence'/(code+'-'+kind+'.log')).open('w') as f:r=subprocess.run(command,stdout=f,stderr=subprocess.STDOUT)
            commands.append({'command':command,'returncode':r.returncode});put('slice-commands.json',commands)
            assert r.returncode==0,r.returncode;shutil.move(folder/dest,OUT/kind/dest)
            if sliced:
                review=inspect(OUT,OUT/kind/dest,len(layout),code,'Bambu Lab X1 Carbon')
                report=json.loads((folder/'result.json').read_text())['sliced_plates'][0]
                review.update(support_path_count=sum(v for k,v in review['role_path_counts'].items() if k.startswith('Support')),
                    support_feature_seconds=sum(v for k,v in report['feature_type_times'].items() if k.startswith('Support')),warnings=report['warning_message'])
                assert review['support_path_count']==0 and review['support_feature_seconds']==0 and not review['warnings'],review
                with zipfile.ZipFile(OUT/kind/dest) as z:
                    settings=json.loads(z.read('Metadata/project_settings.config'));assert settings['print_sequence']=='by layer'
                results.append(review);put('toolpath-qa.json',{'pass':True,'plates':results,'physical_validation':False})
                print(code,review['grams'],'g',review['print_seconds'],'seconds; no support paths',flush=True)
    assert len(results)==2

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--slice-only',action='store_true');a=p.parse_args()
    if a.slice_only:slice_plates()
    else:prepare()
