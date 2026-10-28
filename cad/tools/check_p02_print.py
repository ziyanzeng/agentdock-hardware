"""Verify resolved profiles, toolpaths, integrity and bed bounds for P02 evidence."""
from pathlib import Path
import hashlib,json,zipfile
import xml.etree.ElementTree as ET
from collections import Counter
from study_r30_frame_print import load_helper

CAD=Path(__file__).resolve().parents[1]
STUDY=CAD/'assemblies/R30-serviceable/manufacturing/P02-frame-study'


def inspect(folder,path,count,code,printer_model='Bambu Lab P1S'):
    helper=load_helper('check_s01_toolpaths');helper.OUT=folder
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        raw=z.read('Metadata/plate_1.gcode')
        assert hashlib.md5(raw).hexdigest()==z.read('Metadata/plate_1.gcode.md5').decode().strip().lower()
        settings=json.loads(z.read('Metadata/project_settings.config'))
        bbox=json.loads(z.read('Metadata/plate_1.json'))
        xml=ET.fromstring(z.read('Metadata/slice_info.config'))
        meta={r.attrib['key']:r.attrib['value'] for r in xml.find('plate').findall('metadata')}
        for n in ('plate_1.png','top_1.png'):(folder/'images'/(code+'-'+n)).write_bytes(z.read('Metadata/'+n))
    expected={'printer_model':printer_model,'nozzle_diameter':['0.4'],'filament_type':['PLA'],
              'curr_bed_type':'Textured PEI Plate','layer_height':'0.16','enable_support':'1'}
    for k,v in expected.items():assert settings[k]==v,(code,k,settings[k])
    assert meta['outside']=='false' and len(bbox['bbox_objects'])==count
    segments=helper.paths(raw.decode())
    lo=[float('inf')]*3;hi=[float('-inf')]*3
    for s in segments:
        for x,y in s['points']:
            for i,v in enumerate((x,y,s['z'])):lo[i]=min(lo[i],v-s['width']/2 if i<2 else v);hi[i]=max(hi[i],v+s['width']/2 if i<2 else v)
    assert min(lo)>=0 and max(hi)<=256,(code,lo,hi)
    assert all(x>=18 or y>=28 for s in segments for x,y in s['points'])
    zs=sorted(set(r['z'] for r in segments))
    for height in (.2,1.0,6.5):
        z=min(zs,key=lambda v:abs(v-height));helper.svg(code,segments,z,bbox['bbox_all'],f'{code}-layer-{z:.2f}.svg')
    return {'file':str(path.relative_to(CAD)),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
            'gcode_sha256':hashlib.sha256(raw).hexdigest(),'md5_verified':True,'profiles':expected,
            'object_count':count,'print_seconds':int(meta['prediction']),'grams':float(meta['weight']),
            'support_used':meta['support_used'],'extrusion_width_bounds_mm':[lo,hi],
            'exclude_region_clear':True,'role_path_counts':dict(Counter(r['role'] for r in segments)),
            'extrusion_z_plane_count':len(zs),'physical_validation':False}


def main():
    results=[]
    for path in sorted((STUDY/'sliced-study').glob('*.gcode.3mf')):
        code=path.name.split('_study')[0]
        row=inspect(STUDY,path,1,code)
        report=json.loads((STUDY/'evidence/cli-output'/code/'result.json').read_text());assert report['return_code']==0
        plate=report['sliced_plates'][0];assert plate['warning_message']==''
        row['orientation']=code;row['support_feature_seconds']=sum(v for k,v in plate['feature_type_times'].items() if k.startswith('Support'))
        results.append(row)
    (STUDY/'evidence/toolpath-qa.json').write_text(json.dumps({'pass':True,'orientations':results,'scope':'digital study only; support removal and mechanical fitness unproven'},indent=2)+'\n')
    print(json.dumps([{k:r[k] for k in ('orientation','print_seconds','grams','support_feature_seconds')} for r in results],indent=2))
    coupon=CAD/'prototypes/P02-flip-mount';path=coupon/'print/P02_P1S_PLA_04.gcode.3mf'
    if path.exists():
        row=inspect(coupon,path,2,'P02')
        report=json.loads((coupon/'evidence/cli-output/print/result.json').read_text());assert report['return_code']==0 and report['sliced_plates'][0]['warning_message']==''
        row['pass']=True;(coupon/'evidence/toolpath-qa.json').write_text(json.dumps(row,indent=2)+'\n');print(json.dumps(row,indent=2))


if __name__=='__main__':main()
