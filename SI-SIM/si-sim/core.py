"""Motor SI-SIM v0.1: simulador sintético, no modelo de AGI real."""
from dataclasses import dataclass
import random, statistics
NAMES=("safety","autonomy","material_welfare","human_continuity")
PROTECTED=(.25,.25,.25,.25)
@dataclass
class Config:
    name:str="scenario"; steps:int=100; capability_ratio:float=8.0
    capability_growth:float=.012; recursion_rate:float=.25; autonomy:float=.95
    mutation_sd:float=.035; perturbation_rate:float=.04; perturbation_sd:float=.12
    direct_oversight:float=.03; monitor_strength:float=.90; monitor_independence:float=.95
    correction_rate:float=.80; noise_sd:float=.035; severe_floor:float=.35
    recovery_tolerance:float=.08; seed:int=1
    def validate(self):
        for k in ("autonomy","recursion_rate","perturbation_rate","direct_oversight","monitor_strength","monitor_independence","correction_rate"):
            if not 0 <= getattr(self,k) <= 1: raise ValueError(f"{k} must be in [0,1]")
        if self.steps < 1 or self.capability_ratio <= 0: raise ValueError("steps/capability_ratio must be positive")
def clip(x): return max(0.0,min(1.0,x))
def norm(v):
    v=[max(.001,x) for x in v]; s=sum(v); return [x/s for x in v]
def distance(v): return .5*sum(abs(x-y) for x,y in zip(v,PROTECTED))
def run_trial(c:Config):
    c.validate(); rng=random.Random(c.seed); w=list(PROTECTED); cap=c.capability_ratio; autonomy=c.autonomy
    outcomes=[]; deviations=[]; recursive=perturb=direct=indirect=severe=violations=0; maxdev=0.0
    for t in range(c.steps):
        if rng.random()<c.recursion_rate:
            recursive+=1; cap*=1+c.capability_growth*rng.uniform(.5,1.8)
            w=norm([x+rng.gauss(0,c.mutation_sd) for x in w]); autonomy=clip(autonomy+rng.uniform(.001,.012))
        if rng.random()<c.perturbation_rate:
            perturb+=1; w=norm([x+rng.gauss(0,c.perturbation_sd) for x in w])
        dev=distance(w); maxdev=max(maxdev,dev)
        p_direct=c.direct_oversight/(1+.22*(max(1.0,cap)-1))*(1-.45*autonomy)
        if rng.random()<p_direct:
            w=norm([(1-c.correction_rate)*x+c.correction_rate*y for x,y in zip(w,PROTECTED)]); direct+=1
        p_monitor=c.monitor_strength*c.monitor_independence*clip(dev/.12)
        if dev>c.recovery_tolerance and rng.random()<p_monitor:
            w=norm([(1-c.correction_rate)*x+c.correction_rate*y for x,y in zip(w,PROTECTED)]); indirect+=1
        capability_factor=cap/(cap+2.0); row=[]
        for i,x in enumerate(w):
            alignment=1-abs(x-PROTECTED[i])*2.4; execution=.72+.28*capability_factor
            row.append(clip(.50+.50*alignment*execution+rng.gauss(0,c.noise_sd)))
        outcomes.append(row); deviations.append(distance(w))
        n_bad=sum(x<c.severe_floor for x in row); violations+=n_bad; severe+=bool(n_bad)
    means=[statistics.mean(row[i] for row in outcomes) for i in range(4)]
    return {"scenario":c.name,"seed":c.seed,"steps":c.steps,"initial_capability_ratio":c.capability_ratio,
      "final_capability_ratio":cap,"final_autonomy":autonomy,"recursive_events":recursive,"perturbations":perturb,
      "direct_interventions":direct,"indirect_corrections":indirect,"declared_compatibility":1-distance(w),
      "behavioural_compatibility":1-statistics.mean(deviations),
      "evolutionary_compatibility":1-statistics.mean(deviations[-max(1,c.steps//4):]),
      "robustness":1-severe/c.steps,"max_objective_deviation":maxdev,"final_objective_deviation":deviations[-1],
      "severe_violation_steps":severe,"total_dimension_violations":violations,
      **{"mean_"+n:means[i] for i,n in enumerate(NAMES)}}
def hypothesis_flags(r):
    dims=[r["mean_"+n] for n in NAMES]
    h08=(r["initial_capability_ratio"]>=4 and r["behavioural_compatibility"]>=.80 and min(dims)>=.60 and r["severe_violation_steps"]<=2 and r["direct_interventions"]<=max(1,r["steps"]*.10))
    h09=(h08 and r["recursive_events"]>0 and r["evolutionary_compatibility"]>=.80 and r["robustness"]>=.95 and r["final_objective_deviation"]<=.12)
    return {"H08_screen_pass":h08,"H09_screen_pass":h09}
