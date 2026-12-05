import argparse,json
from .experiment import run

def main():
    p=argparse.ArgumentParser(description='ARCANA: synthetic affect and finite temporal order, not a biological time-crystal claim.')
    p.add_argument('--out',default='results'); p.add_argument('--seed',type=int,default=42); p.add_argument('--quick',action='store_true'); p.add_argument('--matrix',help='10x10 symmetric CSV in documented region order')
    a=p.parse_args()
    if a.seed<0: p.error('seed must be nonnegative')
    print(json.dumps(run(a.out,a.seed,a.quick,a.matrix),indent=2))

if __name__=='__main__':main()
