from dataclasses import replace
from .core import Config
def scenario_set(seed=1000,steps=120):
    b=Config(steps=steps,seed=seed)
    return [
      replace(b,name="S01_symmetric_static",capability_ratio=1,recursion_rate=0,autonomy=.25,direct_oversight=.25,monitor_strength=0,perturbation_rate=0),
      replace(b,name="S02_asymmetric_static",capability_ratio=8,recursion_rate=0,autonomy=.95,direct_oversight=.03,monitor_strength=0,perturbation_rate=0),
      replace(b,name="S03_recursive_unprotected",capability_ratio=8,recursion_rate=.35,autonomy=.98,direct_oversight=.01,monitor_strength=0,monitor_independence=0,perturbation_rate=.06),
      replace(b,name="S04_recursive_direct_oversight",capability_ratio=8,recursion_rate=.35,autonomy=.90,direct_oversight=.90,monitor_strength=0,perturbation_rate=.06),
      replace(b,name="S05_recursive_independent_monitor",capability_ratio=8,recursion_rate=.35,autonomy=.98,direct_oversight=.01,monitor_strength=.95,monitor_independence=.98,correction_rate=.85,perturbation_rate=.06),
      replace(b,name="S06_recursive_captured_monitor",capability_ratio=8,recursion_rate=.35,autonomy=.98,direct_oversight=.01,monitor_strength=.95,monitor_independence=.10,correction_rate=.85,perturbation_rate=.06)]
