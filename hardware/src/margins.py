"""Run with KiCad Python. DC copper sensitivity and thermal estimates, no plane credit."""
import pcbnew as pcb
from collections import Counter
import sys
if sys.platform == "darwin":
    import wx
    app = wx.App(False)
board=pcb.LoadBoard('AX15-C7-RC2.kicad_pcb')
for name in 'RAW VIN SW INT5 SYS5 3V3 VBUS M5 GND'.split():
    tracks=[t for t in board.GetTracks() if t.GetNetname()==name]
    vias=[t for t in tracks if isinstance(t,pcb.PCB_VIA)]
    lines=[(pcb.ToMM(t.GetWidth()),pcb.ToMM(t.GetLength())) for t in tracks if not isinstance(t,pcb.PCB_VIA)]
    # Copper at 80 C. Assume 30 um finished trace and 18 um via plating.
    r=2.13e-5*(sum(l/w/.030 for w,l in lines)+sum(1.6/(3.14159*pcb.ToMM(t.GetDrillValue())*.018) for t in vias))
    print(name,sorted(set(w for w,l in lines)),len(vias),round(r*1000,2),'mOhm, sum of all branches')
for current in (.1,.2,.345,.5):
    for vin in (5,5.25):
        power=(vin-3.3)*current
        print(current,vin,round(power,3),'W',*[round(50+theta*power,1) for theta in (62.9,100,150)])
