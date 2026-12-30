import pcbnew
f='AX15-C7-RC2.kicad_pcb'
import sys
if sys.platform == "darwin":
    import wx
    app = wx.App(False)
b=pcbnew.LoadBoard(f)
pcbnew.ZONE_FILLER(b).Fill(b.Zones())
pcbnew.SaveBoard(f,b)
