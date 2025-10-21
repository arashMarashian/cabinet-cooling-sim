from paraview.simple import *
import os

case = r"/home/arash/git/cabinet-cooling-sim/openfoam_case/case.foam"
outd = r"/home/arash/git/cabinet-cooling-sim/results"
os.makedirs(outd, exist_ok=True)

# Load case
foam = OpenFOAMReader(FileName=case)
foam.MeshRegions = ['internalMesh']
foam.CellArrays = ['U','p','k','epsilon']

# Create view
view = CreateView('RenderView')
view.ViewSize = [1600, 900]
rep = Show(foam, view)
ColorBy(rep, ('CELLS','U','Magnitude'))
rep.RescaleTransferFunctionToDataRange(True, False)

# Slice mid-box
slice1 = Slice(Input=foam)
slice1.SliceType = 'Plane'
slice1.SliceType.Origin = [0.5, 0.3, 0.3]
slice1.SliceType.Normal = [1, 0, 0]
repS = Show(slice1, view)
ColorBy(repS, ('CELLS','U','Magnitude'))
Hide(foam, view)
SaveScreenshot(os.path.join(outd, "slice_Umag.png"), view, CompressionLevel='5')

# Streamlines from inlet
Hide(slice1, view); Show(foam, view)
seed = 'fanIn'   # patch name
# Extract inlet patch
surf = ExtractSurface(Input=foam)
surf.CellBoundaryLabels = 1
# Stream tracer
stream = StreamTracer(Input=foam, SeedType='Point Source')
stream.Vectors = ['CELLS','U']
stream.SeedType.Center = [0.05, 0.3, 0.3]
stream.SeedType.Radius = 0.15
stream.SeedType.NumberOfPoints = 500
stream.MaximumStreamlineLength = 2.0
repSt = Show(stream, view)
ColorBy(repSt, ('POINTS','U','Magnitude'))
Hide(foam, view)
SaveScreenshot(os.path.join(outd, "streamlines_Umag.png"), view, CompressionLevel='5')
print("Saved:", os.path.join(outd,"slice_Umag.png"), os.path.join(outd,"streamlines_Umag.png"))
