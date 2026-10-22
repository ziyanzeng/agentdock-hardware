"""Reproduce design budgets and filter corners; these are calculations, not measurements."""
import math,itertools,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def stage(f,r1,r2,cf,cg,gbw=None):
 s=2j*math.pi*f
 # Finite open-loop dominant-pole approximation, A=GBW/(j f), beta=1.
 k=1 if gbw is None else 1/(1+s/(2*math.pi*gbw))
 return k/(1+s*(cg*(r1+r2)+cf*r1*(1-k))+s*s*r1*r2*cf*cg)
def h(f,values,gbw=None):
 return stage(f,*values[:4],gbw)*stage(f,*values[4:],gbw)/(1+2j*math.pi*f*1100*1e-9)
def db(x):return 20*math.log10(abs(x))
def f3(v):
 lo,hi=100.,20000.
 for _ in range(50):
  mid=(lo+hi)/2
  if db(h(mid,v)) < -3.01029995664:hi=mid
  else:lo=mid
 return (hi+lo)/2
v=[6490,6490,3.9e-9,3.3e-9,9090,9090,6.8e-9,1e-9]
corners=[[x*(1+sign*t) for x,sign,t in zip(v,s,[.01,.01,.05,.05]*2)] for s in itertools.product([-1,1],repeat=8)]
r=dict(kind='analytical design checks; physical tests pending',filter=dict(topology='two unity-gain Sallen-Key sections; 100 ohm output isolation + 1 kohm / 1 nF ADC network',nominal_stage_f0_Hz=[1/(2*math.pi*math.sqrt(v[i]*v[i+1]*v[i+2]*v[i+3])) for i in [0,4]],nominal_stage_Q=[math.sqrt(v[i]*v[i+1]*v[i+2]*v[i+3])/(v[i+3]*(v[i]+v[i+1])) for i in [0,4]],nominal_3dB_Hz=f3(v),nominal_dB_6800=db(h(6800,v)),nominal_dB_24000=db(h(24000,v)),corners=256,corner_3dB_Hz=[min(map(f3,corners)),max(map(f3,corners))],corner_dB_24000=[min(db(h(24000,x)) for x in corners),max(db(h(24000,x)) for x in corners)],dominant_pole_GBW_10MHz_dB_24000=db(h(24000,v,10e6)),limitations='Tolerance corners use independent 1% resistors and 5% C0G capacitors; ADC RC nominal. GBW approximation excludes op-amp output impedance, PCB parasitics and ADC switching. Verify frequency response and ADC settling on hardware.'),
 clock=dict(source='HSI16 nominal',pllm=5,plln=96,pllr=4,pllq=4,pllp=8,VCO_Hz=16e6/5*96,SYSCLK_Hz=16e6/5*96/4,I2S_kernel_Hz=16e6/5*96/4,I2SDIV=12,ODD=1,BCLK_Hz=76.8e6/25,I2S_sample_Hz=76.8e6/25/64,ADC_clock_Hz=38.4e6,ADC_trigger_timer_prescaler=0,ADC_trigger_ARR=1599,ADC_sample_Hz=76.8e6/1600,USB_clock='Independent HSI48 with CRS locked to USB SOF; firmware validation pending',sample_accuracy='nominal only; internal RC tolerance must be measured and reported'),
 dma=dict(A_raw_bytes=2*256*8,A_mono_bytes=2*256*4,A_USB_bytes=512,A_total_bytes=6656,C_raw_bytes=2*512*2,C_USB_bytes=512,C_total_bytes=2560,placement='SRAM1 at 0x20000000; explicit linker sections, DMA-accessible',A_payload_Bps=48000*4,C_payload_Bps=48000*2,MCU_cycles_per_A_buffer=76.8e6*256/48000,usb='FS 12 Mbit/s signalling; payload rates exclude protocol overhead and are not a throughput measurement'),
 power=dict(budget_input_V=5,extension_budget_A=.080,extension_budget_W=.4,logic_UI_budget_A=.025,MCU_increment_budget_A=.040,A_audio_budget_A=.002,C_audio_budget_A=.010,A_extension_estimate_W=5*(.025+.040+.002),C_extension_estimate_W=5*(.025+.040+.010),motor_hold_pause='pause step changes, retain coils and holding current',motor_room_resistance_low_ohm=50*.93,motor_six_coils_5V5_A=6*5.5/(50*.93),motor_six_coils_minus20C_5V688_A=6*5.688/(50*.93*(1+.00393*(-20-25))),efuse_nominal_A=.6/(656e-6*464),efuse_screen_low_A=.6/(656e-6*464)*.896/1.01,efuse_screen_high_A=.6/(656e-6*464)*1.104/.99,efuse_screen_caveat='Screening envelope only, not a guaranteed worst-case transfer limit; bench test and source qualification required',motor_branch_limit_A=[.908,.989,1.081],logic_continuous_review_A=.2,total_with_motor_budget_A=.8+.2+.05+.01,total_at_motor_limit_max_A=1.081+.2+.05+.01,old_margin_with_voice_A=(1.45+.08)*1.25,ldl_power_at_5V_W=(5-3.3)*.2,ldl_power_at_OVLO_W=(5.688-3.3)*.2,ldl_estimated_Tj_5V_C=40+(5-3.3)*.2*120,ldl_estimated_Tj_OVLO_C=40+(5.688-3.3)*.2*120,ldl_thermal_caveat='120 C/W manufacturer reference; excludes ground current and voltage tolerances. Board copper and actual aggregate NFC/MCU demand must be measured. 0.2 A is a review line, not a proved thermal rating.',motor_C24_max_start_s=264e-6*5.5/.908,input_ramp_V_per_s=201,capacitor_current_per_100uF_A=100e-6*201,source='Use only a USB-C source with verified current permission sufficient for the protection envelope; 3 A advertised source is the intended full-mode supply. No assumption that every USB-C host supplies 15 W.'))
p=ROOT/'validation/prototype2/calculations.json';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({k:r[k] for k in ['filter','power']},indent=2))
