import argparse,json,random,tempfile,time
import numpy as np
import torch
import torch.nn.functional as F
from model import TinyGPT,export_nmb,import_nmb

def make_data(n,seq,seed,vocab=32):
 g=torch.Generator().manual_seed(seed);start=torch.randint(0,vocab,(n,1),generator=g);inc=torch.randint(1,5,(n,1),generator=g)
 series=(start+inc*torch.arange(seq+1).unsqueeze(0))%vocab
 return series[:,:-1].long(),series[:,1:].long()

def run(steps=100,seed=7):
 torch.set_num_threads(1);random.seed(seed);np.random.seed(seed);torch.manual_seed(seed)
 m=TinyGPT();opt=torch.optim.AdamW(m.parameters(),lr=.003);x,y=make_data(512,12,101);xt,yt=make_data(128,12,202)
 start=time.perf_counter()
 for _ in range(steps):
  idx=torch.randint(0,len(x),(32,));z=m(x[idx]);loss=F.cross_entropy(z.reshape(-1,32),y[idx].reshape(-1));opt.zero_grad();loss.backward();opt.step()
 train_s=time.perf_counter()-start;m.eval()
 with torch.inference_mode():
  original=m(xt);loss=F.cross_entropy(original.reshape(-1,32),yt.reshape(-1)).item();accuracy=(original.argmax(-1)==yt).float().mean().item()
  with tempfile.TemporaryDirectory() as path:
   export_nmb(m,path);other=import_nmb(path);new=other(xt)
   difference=(original-new).abs().max().item();token_equal=torch.equal(original.argmax(-1),new.argmax(-1))
   gen_equal=torch.equal(m.generate(xt[:2,:4],8),other.generate(xt[:2,:4],8))
 return {'scope':'CPU synthetic next-token, not real LLM or independent runtime','steps':steps,'parameters':sum(p.numel() for p in m.parameters()),'validation_loss':loss,'next_token_accuracy':accuracy,'training_seconds':train_s,'max_abs_logit_difference':difference,'token_predictions_equal':token_equal,'generated_tokens_equal':gen_equal,'torch':torch.__version__}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--steps',type=int,default=100);p.add_argument('--output',default='results.json');a=p.parse_args()
 result=run(a.steps)
 with open(a.output,'w') as f:json.dump(result,f,indent=2)
 print(json.dumps(result,indent=2))
