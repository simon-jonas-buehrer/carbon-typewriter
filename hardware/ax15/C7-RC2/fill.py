import pcbnew
f='AX15-C7-RC2.kicad_pcb'
b=pcbnew.LoadBoard(f)
pcbnew.ZONE_FILLER(b).Fill(b.Zones())
pcbnew.SaveBoard(f,b)
