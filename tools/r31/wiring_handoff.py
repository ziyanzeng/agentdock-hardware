"""Derive the six current interboard harnesses from saved PCB pads, without editing KiCad."""
import csv
import hashlib
import json
from pathlib import Path
from check_final import ROOT,board,footprints,pinmap,props
from sexp import field

OUT=ROOT/'releases/r31-controls-2026-10-29'


def main():
    boards={name:footprints(board(name)) for name in ('mainboard','voice-a','mic-a','panel')}
    hashes={name:hashlib.sha256((ROOT/f'pcb/r31/{name}/{name}.kicad_pcb').read_bytes()).hexdigest() for name in boards}
    def connector(name,ref):
        f=boards[name][ref]
        return {'board':name,'reference':ref,'footprint':f[1],'position_rotation':field(f,'at')[1:],
            'layer':field(f,'layer')[1],'properties':props(f),'pin_nets':pinmap(f)}
    links=[]
    for code,start,end,count in [('FFC30',('mainboard','J13'),('voice-a','J1'),30),('FFC10',('voice-a','J9'),('mic-a','J1'),10)]:
        a,b=connector(*start),connector(*end);pairs=[]
        for i in range(1,count+1):
            an,bn=a['pin_nets'][str(i)],b['pin_nets'][str(i)]
            note=''
            if code=='FFC30' and i in (2,24):
                assert bn.startswith('unconnected-');note='Unused on Voice A; keep conductor identity'
            elif code=='FFC30' and i==14:
                assert (an,bn)==('PRESENT_N','GND');note='Intentional presence strap'
            else:assert an==bn,(code,i,an,bn)
            pairs.append({'from_pin':i,'from_net':an,'to_pin':i,'to_net':bn,'note':note})
        links.append({'id':code,'from':a,'to':b,'pairs':pairs,'actual_cable_mpn':None,
            'actual_total_length_mm':None,'actual_contact_faces':None,
            'selected_catalog_part':next(p for p in json.loads((OUT/'ffc-selection.json').read_text())['parts'] if p['id']==code),
            'physical_continuity_pass':False,'route_accepted_for_actual_cable':False})
    for i in range(1,5):
        a,b=connector('voice-a',f'J{i+4}'),connector('panel','J1')
        expected=['GND',f'KEY{i}_CONTACT','5V_PROTECTED',f'SLOT{i}_LED' if i<4 else 'POWER_LED_EN','GND' if i<4 else 'REC_LED']
        assert [a['pin_nets'][str(p)] for p in range(1,6)]==expected
        pairs=[{'from_pin':p,'from_net':a['pin_nets'][str(p)],'to_pin':p,'to_net':b['pin_nets'][str(p)],
            'note':'Unused LED B channel grounded; D2/Q2/R2/R4/R6 DNP' if p==5 and i<4 else 'Same-number harness; board-local aliases differ'} for p in range(1,6)]
        links.append({'id':f'PANEL{i}','population':'Slot D1 only' if i<4 else 'Master D1 and D2',
            'from':a,'to':b,'pairs':pairs,'actual_cut_length_mm':None,'physical_continuity_pass':False})
    data={'revision':'R31','cad_baseline':'R31-A09','pcb_sha256':hashes,'links':links,
        'pair_count':sum(len(l['pairs']) for l in links),'sources_modified':False,'physical_validation':False,
        'scope':'Two FFCs and four new five-conductor panel harnesses. Existing motor/NFC/Hall/USB/SWD links are not changed.'}
    (OUT/'wiring-map.json').write_text(json.dumps(data,indent=2)+'\n')
    with (OUT/'wiring-continuity.csv').open('w',newline='') as f:
        writer=csv.writer(f);writer.writerow(['link','from_board','from_connector','from_pin','from_net','to_board','to_connector','to_pin','to_net','note','measured_result'])
        for l in links:
            for p in l['pairs']:writer.writerow([l['id'],l['from']['board'],l['from']['reference'],p['from_pin'],p['from_net'],l['to']['board'],l['to']['reference'],p['to_pin'],p['to_net'],p['note'],'NOT_TESTED'])
    for zh in (False,True):
        lines=['# R31 逐针接线与实际线材记录' if zh else '# R31 pin-by-pin wiring and actual cable record','',
            '[English](WIRING.md)' if zh else '[中文](WIRING.zh-CN.md)','',
            '从当前保存的四种 PCB 读取 60 对针脚：两条 FFC 共 40 对，四条面板线束共 20 对。连接器位置、方向和针序未修改；这不是实物通断或已到货线材的验收。' if zh else 'Read from the four saved PCB designs: 40 FFC pin pairs and 20 pin pairs across four panel harnesses. Connector positions, orientations and assignments are unchanged. This is not physical continuity or qualification of an ordered cable.','',
            '[机器可读映射与源文件哈希](wiring-map.json) · [待测通断记录 CSV](wiring-continuity.csv)' if zh else '[Machine-readable map and source hashes](wiring-map.json) · [Untested continuity record CSV](wiring-continuity.csv)','',
            '## 两条 FFC' if zh else '## Two FFC links','',
            '主板 J13—Voice A J1 为 30 芯、0.5 mm 间距；Voice A J9—MIC-A J1 为 10 芯、0.5 mm 间距。逐根导体必须保持表中的同号连接。用户确认两条线均未下单；GCT 选型及当前走线假设见 [FFC 选型](FFC_SELECTION.zh-CN.md)。' if zh else 'Main J13–Voice A J1 uses 30 conductors at 0.5 mm pitch; Voice A J9–MIC-A J1 uses 10 at 0.5 mm pitch. Each conductor must preserve the numbered connections below. The owner confirms neither cable is ordered. The selected GCT parts and current route assumptions are in [FFC selection](FFC_SELECTION.md).','',
            '旧记录提出异面触点候选；同面线配合当前接口存在针序反向风险。先脱离电路板确认线材导体身份，再按连接器针号确认安装方向，不能靠折线形状判断。多根 GND 在板上已相连，插着板测通断不能单独证明每根地线的顺序。' if zh else 'Earlier work proposed opposite-face contact candidates and identified a reversal risk for same-face cables in these interfaces. Establish conductor identity with the cable disconnected, then verify insertion against connector pin numbers; the folded shape does not prove identity. Multiple ground contacts are already connected on the boards, so testing a seated cable cannot independently establish every ground conductor position.','',
            'A09 主板线的 141／143／147／151 mm 外露路径样本无结构干涉，对应所选 152 mm 线材；MIC 选 127 mm，沿用 115–127 mm 外露路径研究。插入量、实际弯曲、保持力和通断仍未实测。旧 A38 模块拆卸和夹线架建议已被当前整体底座及用户“不加线架”的要求取代。' if zh else 'A09 main-route samples at 141/143/147/151 mm external length clear the assembly for the selected 152 mm cable. MIC retains the 115–127 mm external study for the selected 127 mm cable. Engagement, bend behavior, retention and electrical continuity remain unmeasured. Old A38 module-removal and cable-holder suggestions are superseded by the current integral base and the owner’s no-holder instruction.','']
        for l in links:
            lines += [f"## {l['id']}: {l['from']['board']} {l['from']['reference']} → {l['to']['board']} {l['to']['reference']}",'',
                '| 出针 | 出端信号 | 入针 | 入端信号 |' if zh else '| From pin | From net | To pin | To net |','|---:|---|---:|---|']
            for p in l['pairs']:lines.append(f"| {p['from_pin']} | {p['from_net']} | {p['to_pin']} | {p['to_net']} |")
            lines.append('')
        lines += ['## 装配顺序' if zh else '## Assembly sequence','',
            '先定位并胶接左右底座，再装主板、Voice A 和 MIC-A；保持顶盖取下以操作 FFC 锁扣。四块面板的 J1 在背面，Voice A J5–J8 在正面；两端均按实际针号连接，不按目视左右顺序。三块 Slot 只装 D1，Master 装 D1/D2。面板第 3 针的 5V_LED 对应 Voice A 的 5V_PROTECTED。' if zh else 'Locate and bond the two base halves, then mount mainboard, Voice A and MIC-A. Keep covers removed for the FFC actuators. Panel J1 is on the back; Voice A J5–J8 are on the front. Wire by actual pin number, not apparent left-to-right order. Three Slot boards fit D1 only; Master fits D1/D2. Panel pin 3, 5V_LED, connects to Voice A 5V_PROTECTED.','',
            '四条面板线束需沿静止支撑附近留维护余量，避开齿轮、翻片扫掠区和麦克风声孔；裁线长度未发布。旧两针按钮线束不能代替现有五针面板线束。所有 CSV 结果保持 NOT_TESTED，只有实测后才填写。' if zh else 'Route the four panel harnesses beside stationary supports with service slack, away from gears, leaf sweeps and the microphone opening; cut lengths are not released. Old two-wire button leads cannot replace the new five-wire panel harnesses. CSV results remain NOT_TESTED until measured.','']
        (OUT/('WIRING.zh-CN.md' if zh else 'WIRING.md')).write_text('\n'.join(lines))
    assert hashes=={name:hashlib.sha256((ROOT/f'pcb/r31/{name}/{name}.kicad_pcb').read_bytes()).hexdigest() for name in boards}
    print('60 current pin pairs exported; no PCB edits; all physical results NOT_TESTED.')


if __name__=='__main__':main()
