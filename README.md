# Cabinet Cooling Simulation (OpenFOAM + Python)

Goal: optimize fan placement/speed inside an enclosure.  
Stack: OpenFOAM (CFD) + Python (automation, analysis, plots).

Run:
  1) ./src/run_case.py --case openfoam_case
  2) Post-process results in ParaView or Python.

Next steps:
  - Add heat sources + buoyant solver
  - Swap inlet velocity for fan pressure-jump model
  - Batch sweeps of fan locations/speeds
