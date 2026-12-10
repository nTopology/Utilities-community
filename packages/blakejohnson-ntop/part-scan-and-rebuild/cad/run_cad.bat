@echo off
rem Called by the Run Command block in the notebook: run_cad.bat heatsink^|bracket key=value ...
rem Set PY to a Python that has CadQuery installed (pip install cadquery). Leave as "python" to use the one on PATH.
set "PY=python"
"%PY%" "%~dp0make_cad.py" %*
