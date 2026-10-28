"""Record pin correspondence and test whether the old corridor preserves strip length."""
from pathlib import Path
import hashlib,json,math

CAD=Path(__file__).resolve().parents[1]
EV=CAD/'assemblies/R30-serviceable/evidence/H01'
data=json.loads((EV/'pcb-connectors.json').read_text())
connectors={b['board']+':'+c['reference']:c for b in data['boards'] for c in b['connectors']}
links=[]
for ident,start,end,count,baseline,candidate,length,tol in [
 ('AD-WH-001','mainboard:J13','voice-a:J1',30,'0150200323','0150200324',127,4),
 ('AD-WH-002','voice-a:J9','mic-a:J1',10,'0150200095','0150200100',76,3)]:
    a={p['pin']:p for p in connectors[start]['pads']};b={p['pin']:p for p in connectors[end]['pads']}
    rows=[]
    for i in range(1,count+1):
        an=a[i]['net'].lstrip('/');bn=b[i]['net'].lstrip('/')
        intentional=count==30 and ((i in (2,24) and bn.startswith('unconnected-')) or (i==14 and bn=='GND'))
        assert an==data['interface']['ffc'+str(count)][str(i)]
        assert an==bn or intentional,(ident,i,an,bn)
        rows.append({'from_pin':i,'from_net':an,'required_to_pin':i,'to_net':bn,
            'intentional_difference':intentional,'same_face_predicted_to_pin':count+1-i,
            'same_face_predicted_to_net':b[count+1-i]['net'].lstrip('/')})
    links.append({'id':ident,'from':start,'to':end,'baseline_mpn':baseline,
        'candidate_mpn':candidate,'candidate_type':'D/opposite exposed faces/Au',
        'candidate_length_mm':length,'length_tolerance_mm':tol,'rows':rows,
        'mapping_basis':'Identical bottom-contact FH12 footprints; opposing entries reverse the numbered pad row for same-face cable. Opposite-face cable preserves the intended 1:1 conductor identity. Geometric inference, not continuity measurement.',
        'route_accepted':False,'candidate_procurement_approved':False,'physical_continuity_tested':False})
(EV/'ffc-pin-map.json').write_text(json.dumps({'links':links,'pcb_inputs_sha256':hashlib.sha256((EV/'pcb-connectors.json').read_bytes()).hexdigest(),'electrical_source_modified':False},indent=2)+'\n')

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def norm(a):return math.sqrt(dot(a,a))
def unit(a):return [x/norm(a) for x in a]
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def differences(p):return [norm([b[k]-a[k] for k in range(3)]) for a,b in zip(p,p[1:])]
studies=[]
for steps in (640,1280):
    points=[];widths=[]
    for j in range(steps+1):
        t=j/steps
        if t<=.5:
            angle=math.pi/2-math.pi*t
            x=196.5+16.2*math.cos(angle);y=21.8+16.2*math.sin(angle)
            dx=16.2*math.pi*math.sin(angle);dy=-16.2*math.pi*math.cos(angle)
        else:
            angle=math.pi+math.pi*(t-.5)
            x=228.9+16.2*math.cos(angle);y=21.8+16.2*math.sin(angle)
            dx=-16.2*math.pi*math.sin(angle);dy=16.2*math.pi*math.cos(angle)
        d=unit([dx,dy,40.8*t*(1-t)]);n=unit([-d[1],d[0],0]);v=cross(d,n)
        points.append([x,y,14.7+6.8*t*t*(3-2*t)])
        widths.append([n[k]*math.cos(t*math.pi/2)+v[k]*math.sin(t*math.pi/2) for k in range(3)])
    ds=differences(points);edges=[]
    for halfwidth in (2.75,3):
        for sign in (-1,1):
            edge=[[p[k]+sign*halfwidth*w[k] for k in range(3)] for p,w in zip(points,widths)]
            de=differences(edge);ratios=[a/b for a,b in zip(de,ds)]
            edges.append({'half_width_mm':halfwidth,'side':sign,'edge_length_mm':sum(de),
                'local_edge_over_center_min':min(ratios),'local_edge_over_center_max':max(ratios)})
    studies.append({'steps':steps,'centerline_length_mm':sum(ds),'edges':edges})
(EV/'corridor-metric.json').write_text(json.dumps({'source':'tools/AgentDockCAD/lib/r30_frontmic.py:cable_check',
    'studies':studies,'conclusion':'Reject the prescribed A15 centerline+width-frame as a realizable unstretched flat ribbon. This is a geometric metric diagnostic, not a material strain simulation or proof that no alternate route exists.',
    '76mm_reach_proven':False,'bend_radius_qualified':False},indent=2)+'\n')

harness=[]
for link in links:harness.append({'id':link['id'],'from':link['from'],'to':link['to'],'conductors':len(link['rows']),'candidate_mating_part':link['candidate_mpn'],'nominal_length_mm':link['candidate_length_mm'],'status':'FFC_GEOMETRY_AND_CONTINUITY_OPEN'})
for slot in (1,2,3):
    for base,start,end,n in [
        (10,f'mainboard:J{slot+5}',f'RC522-{slot}',8),
        (20,f'mainboard:J{slot+2}',f'ULN2003-{slot}:input-power',6),
        (30,f'ULN2003-{slot}:motor',f'28BYJ48-{slot}',5),
        (40,f'voice-a:J{slot+1}',f'Hall-probe-{slot}',3),
        (50,f'voice-a:J{slot+4}',f'B3-{slot}:FB15ANEP4',2)]:
        harness.append({'id':'AD-WH-'+str(base+slot).zfill(3),'from':start,'to':end,'conductors':n,'candidate_mating_part':None,'nominal_length_mm':None,'status':'MATING_PART_ROUTE_AND_STRAIN_RELIEF_OPEN'})
for ident,start,end,n in [('AD-WH-054','voice-a:J8','REC:TL1105AF100Q',2),('AD-WH-060','mainboard:J2','host:USB-C',None),('AD-WH-061','mainboard:J1','temporary:SWD',5)]:
    harness.append({'id':ident,'from':start,'to':end,'conductors':n,'candidate_mating_part':None,'nominal_length_mm':None,'status':'MATING_PART_ROUTE_AND_STRAIN_RELIEF_OPEN'})
for h in harness:
    h['native_start_connector']=connectors.get(h['from'])
    h['cover_crossing_permitted']=False
    h['cut_length_released']=False
assert len(harness)==20
(EV/'harness-register.json').write_text(json.dumps({'links':harness,'unmodeled_wires_are_not_accepted':True,'all_19_pcb_connectors_covered':set(connectors).issubset({h[s] for h in harness for s in ('from','to')})},indent=2)+'\n')
print('40 FFC pin pairs; 20 harness links; A15 ribbon metric rejected')
