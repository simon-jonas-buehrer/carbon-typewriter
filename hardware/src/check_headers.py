"""Compare the actual C7 JST lands with KiCad's JST library, including anchors."""
import sys
from pathlib import Path
import pcbnew as pcb

library = Path(sys.argv[1]) / 'Connector_JST.pretty'
if sys.platform == "darwin":
    import wx
    app = wx.App(False)
board = pcb.LoadBoard('AX15-C7-RC2.kicad_pcb')

def lands(footprint):
    def describe(pad):
        p = pad.GetPosition()
        size = pad.GetSize()
        dimensions = (size.x, size.y)
        if round(pad.GetOrientationDegrees()/90) % 2:
            dimensions = dimensions[::-1]
        return (pad.GetNumber(), p.x, p.y, *dimensions,
                *(pad.IsOnLayer(layer) for layer in (pcb.F_Cu, pcb.F_Mask, pcb.F_Paste)))
    return sorted(map(describe, footprint.Pads()))

for ref, count, angle in [('J7', 3, 0), ('J8', 12, -90), ('J9', 12, -90)]:
    part = board.FindFootprintByReference(ref)
    name = f'JST_PH_S{count}B-PH-SM4-TB_1x{count:02d}-1MP_P2.00mm_Horizontal'
    model = pcb.FootprintLoad(str(library), name)
    model.SetPosition(part.GetPosition())
    model.SetOrientationDegrees(angle)
    actual, expected = lands(part), lands(model)
    if actual != expected:
        raise ValueError((ref, set(actual)-set(expected), set(expected)-set(actual)))
    print(ref, len(actual), 'signal and anchor pads matched')
