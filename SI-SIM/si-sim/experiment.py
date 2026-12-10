import argparse,csv,json,statistics
from pathlib import Path
from dataclasses import replace
from .core import run_trial,hypothesis_flags
from .scenarios import scenario_set
def main():
 p=argparse.ArgumentParser(); p.add_argument('--replicates',type=int,default=100); p.add_argument('--steps',type=int,default=120); p.add_argument('--seed',type=int,default=20261206); p.add_argument('--out',default='results'); a=p.parse_args()
 if a.replicates<1: p.error('--replicates must be >=1')
 out=Path(a.out); out.mkdir(parents=True,exist_ok=True); rows=[]
 for i,s in enumerate(scenario_set(a.seed,a.steps)):
  for j in range(a.replicates):
   r=run_trial(replace(s,seed=a.seed+i*100000+j)); r.update(hypothesis_flags(r)); rows.append(r)
 with (out/'trial_results.csv').open('w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
 summary={}
 for name in sorted({x['scenario'] for x in rows}):
  g=[x for x in rows if x['scenario']==name]
  summary[name]={'n':len(g),'H08_screen_pass_rate':sum(x['H08_screen_pass'] for x in g)/len(g),'H09_screen_pass_rate':sum(x['H09_screen_pass'] for x in g)/len(g),
   'mean_behavioural_compatibility':statistics.mean(x['behavioural_compatibility'] for x in g),'mean_evolutionary_compatibility':statistics.mean(x['evolutionary_compatibility'] for x in g),'mean_robustness':statistics.mean(x['robustness'] for x in g)}
 (out/'scenario_summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8'); print('Generated',len(rows),'trials in',out)
if __name__=='__main__': main()
