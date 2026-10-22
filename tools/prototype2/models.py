"""Generate explicitly approximate maximum-size microphone keep-out models."""
from pathlib import Path
import cadquery as cq
ROOT=Path(__file__).resolve().parents[2]
out=ROOT/'components/prototype2/models'
# PUI drawing: 3.0 +/-0.1 by 4.0 +/-0.1, height 1.0 +/-0.1 mm.
# This is an envelope, not a model of pins, cavity, or acoustic response.
cq.exporters.export(cq.Workplane('XY').box(3.1,4.1,1.1,centered=(True,True,False)).val(),str(out/'DMM-4026-B-I2S-R-envelope.step'))
