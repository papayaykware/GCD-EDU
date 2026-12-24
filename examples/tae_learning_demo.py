"""Run with: python examples/tae_learning_demo.py"""
import json

from gcd_edu.tae_learning import run_demo

if __name__ == "__main__":
    print(json.dumps(run_demo(), ensure_ascii=False, indent=2))
