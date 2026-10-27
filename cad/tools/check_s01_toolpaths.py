"""Audit actual slicer output and draw selected extrusion layers, including arcs."""
from pathlib import Path
from collections import Counter
import hashlib, html, json, math, re, zipfile
import xml.etree.ElementTree as ET

CAD=Path(__file__).resolve().parents[1]
R29=CAD/'prototypes/R29-integrable'
OUT=R29/'slicing/S01-P1S-PLA-04'
MODEL_ROLES={'Outer wall','Inner wall','Gap infill','Bottom surface','Top surface',
             'Sparse infill','Internal solid infill','Overhang wall','Bridge','Floating vertical shell'}


def paths(gcode):
    pos={'X':0.,'Y':0.,'Z':0.,'E':0.}
    relative=False;active=False;z=0.;width=.42;role='Custom';obj=0
    result=[]
    for line in gcode.splitlines():
        if line.startswith('; CHANGE_LAYER'):active=True
        if line.startswith('; Z_HEIGHT:'):z=float(line.split(':')[1])
        if line.startswith('; FEATURE:'):role=line.split(':',1)[1].strip()
        if line.startswith('; LINE_WIDTH:'):width=float(line.split(':')[1])
        if line.startswith('; OBJECT_ID:'):obj=int(line.split(':')[1])
        code=line.split(';')[0].strip()
        if not code:continue
        command=code.split()[0]
        if command=='M83':relative=True
        if command=='M82':relative=False
        if command not in ('G0','G1','G2','G3','G92'):continue
        values={k:float(v) for k,v in re.findall(r'([XYZEFIJK])(-?\d*\.?\d+)',code)}
        if command=='G92':pos.update({k:v for k,v in values.items() if k in pos});continue
        start=(pos['X'],pos['Y']);end=(values.get('X',pos['X']),values.get('Y',pos['Y']))
        extrude=values.get('E',0.) if relative else values.get('E',pos['E'])-pos['E']
        if active and extrude>0 and role!='Custom' and (start!=end or command in ('G2','G3')):
            points=[start,end]
            if command in ('G2','G3'):
                cx=start[0]+values.get('I',0);cy=start[1]+values.get('J',0)
                r=math.hypot(start[0]-cx,start[1]-cy)
                a=math.atan2(start[1]-cy,start[0]-cx);b=math.atan2(end[1]-cy,end[0]-cx)
                sweep=(b-a)%(2*math.pi) if command=='G3' else -((a-b)%(2*math.pi))
                n=max(2,math.ceil(abs(sweep)*max(r,1)/.1))
                points=[(cx+r*math.cos(a+sweep*i/n),cy+r*math.sin(a+sweep*i/n)) for i in range(n+1)]
                points[-1]=end
            result.append({'z':round(z,4),'role':role,'width':width,'object':obj,'points':points})
        for key in 'XYZ':pos[key]=values.get(key,pos[key])
        if 'E' in values:pos['E']=pos['E']+values['E'] if relative else values['E']
    return result


def svg(code,segments,z,bounds,filename):
    x0,y0,x1,y1=bounds;w=x1-x0;h=y1-y0
    rows=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0-3} {-y1-9} {w+6} {h+15}">',
          f'<rect x="{x0-3}" y="{-y1-9}" width="{w+6}" height="{h+15}" fill="white"/>',
          f'<text x="{x0}" y="{-y1-4}" font-size="2.5" font-family="sans-serif">{html.escape(code)} actual extrusion / Z {z:.2f} mm</text>']
    for p in segments:
        if abs(p['z']-z)>.001:continue
        color='#b4bec6' if p['role']=='Brim' else ('#1398a7' if p['role'].startswith('Support') else '#d8651c')
        if not any(x0<=x<=x1 and y0<=y<=y1 for x,y in p['points']):continue
        points=' '.join(f'{x:.3f},{-y:.3f}' for x,y in p['points'])
        rows.append(f'<polyline points="{points}" stroke="{color}" stroke-width="{p["width"]:.3f}" fill="none" stroke-linejoin="round" stroke-linecap="round"/>')
    rows.append('</svg>');(OUT/'evidence'/filename).write_text('\n'.join(rows))


def crossings(segments,z,axis,position,interval):
    found=[]
    i=0 if axis=='X' else 1;j=1-i
    for p in segments:
        if abs(p['z']-z)>.001 or p['role'] not in MODEL_ROLES:continue
        for a,b in zip(p['points'],p['points'][1:]):
            if min(a[i],b[i])<=position<max(a[i],b[i]):
                t=(position-a[i])/(b[i]-a[i]);v=a[j]+t*(b[j]-a[j])
                if interval[0]<=v<=interval[1]:found.append((round(v,3),p['width'],p['role']))
    return sorted(set(found))


def main():
    reports=[]
    for code,count in [('N3',4),('B3',21),('S10',1),('S14',1)]:
        file=OUT/'print'/f'{code}_P1S_PLA_04.gcode.3mf'
        with zipfile.ZipFile(file) as archive:
            assert archive.testzip() is None
            raw=archive.read('Metadata/plate_1.gcode');gcode=raw.decode()
            assert hashlib.md5(raw).hexdigest()==archive.read('Metadata/plate_1.gcode.md5').decode().strip().lower()
            settings=json.loads(archive.read('Metadata/project_settings.config'))
            bbox=json.loads(archive.read('Metadata/plate_1.json'))
            assert len(bbox['bbox_objects'])==count
            expected={'printer_model':'Bambu Lab P1S','nozzle_diameter':['0.4'],
                      'filament_type':['PLA'],'curr_bed_type':'Textured PEI Plate','layer_height':'0.16'}
            for k,v in expected.items():assert settings[k]==v,(code,k,settings[k])
            xml=ET.fromstring(archive.read('Metadata/slice_info.config'))
            meta={m.attrib['key']:m.attrib['value'] for m in xml.find('plate').findall('metadata')}
            assert meta['outside']=='false'
            for name in ['plate_1.png','top_1.png']:
                (OUT/'evidence'/f'{code}-{name}').write_bytes(archive.read('Metadata/'+name))
        log=(OUT/'evidence'/f'{code}-print.log').read_text()
        assert not any(word in log for word in ['[error]','slicing warnings:','failed'])
        segs=paths(gcode)
        ox,oy=map(float,settings['extruder_offset'][0].split('x'))
        points=[(x,y,p['z']) for p in segs for x,y in p['points']]
        lo=[min(p[i] for p in points) for i in range(3)];hi=[max(p[i] for p in points) for i in range(3)]
        assert lo[0]>=0 and lo[1]>=0 and hi[0]<=256 and hi[1]<=256 and hi[2]<=256
        assert all(x>=18 or y>=28 for x,y,_ in points)
        target=min({p['z'] for p in segs},key=lambda z:abs(z-.84))
        viewbox=bbox['bbox_all']
        svg(code,segs,.2,viewbox,code+'-first-layer.svg')
        svg(code,segs,target,viewbox,code+'-thin-layer.svg')
        cross={}
        if code=='N3':
            cross['first_layer_arm']=crossings(segs,.2,'Y',50,[130,134])
            cross['arm_at_0.84']=crossings(segs,target,'Y',50,[130,134])
            svg(code,segs,target,[127,31,139,75],code+'-latch-detail.svg')
            assert len(cross['first_layer_arm'])>=2 and len(cross['arm_at_0.84'])>=2
        elif code in ('S10','S14'):
            cross['three_runs_at_0.84']=[crossings(segs,target,'X',40-ox,[y-oy-1,y-oy+1]) for y in [47,53,59]]
            assert all(len(x)>=2 for x in cross['three_runs_at_0.84'])
        elif code=='B3':
            row=next(r for r in json.loads((R29/'evidence/B3-plate.json').read_text()) if r['part']=='B3_09_printed_return_spring')
            x,y=row['xy_mm'];cross['three_runs_at_0.84']=[crossings(segs,target,'X',x+20-ox,[y+v-oy-1,y+v-oy+1]) for v in [15,21,27]]
            svg(code,segs,target,[x-3,y-3,x+37,y+36],code+'-spring-detail.svg')
            assert all(len(x)>=2 for x in cross['three_runs_at_0.84'])
        reports.append({'code':code,'file':str(file.relative_to(OUT)),
                        'sha256':hashlib.sha256(file.read_bytes()).hexdigest(),'gcode_sha256':hashlib.sha256(raw).hexdigest(),
                        'gcode_md5_verified':True,'expected_instances':count,'actual_instances':len(bbox['bbox_objects']),
                        'settings':expected,'estimated_total_seconds':int(meta['prediction']),
                        'estimated_grams':float(meta['weight']),'support_used':meta['support_used'],
                        'extrusion_centerline_min_mm':lo,'extrusion_centerline_max_mm':hi,
                        'exclude_region_clear':True,'slicing_warning_count':0,
                        'role_path_counts':dict(Counter(p['role'] for p in segs)),
                        'thin_feature_crossings':cross,'physically_printed':False})
    (OUT/'evidence/toolpath-qa.json').write_text(json.dumps({'plates':reports,'gates':'conditional sliced trial; physical acceptance pending'},indent=2)+'\n')
    print(json.dumps([{'code':r['code'],'seconds':r['estimated_total_seconds'],'grams':r['estimated_grams'],'crossings':r['thin_feature_crossings']} for r in reports],indent=2))


if __name__=='__main__':main()
