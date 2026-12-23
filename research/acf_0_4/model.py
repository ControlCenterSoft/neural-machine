import torch
from torch import nn
import torch.nn.functional as F

class AdaptiveRouter(nn.Module):
    """CPU reference: task/token/hybrid routing; NOT physical expert residency."""
    def __init__(self, mode='hybrid', dim=16, width=32, experts=4, top_k=2):
        super().__init__()
        if mode not in ('task','token','hybrid','dense'): raise ValueError('mode')
        if not 1<=top_k<=experts: raise ValueError('top_k')
        self.mode=mode;self.top_k=top_k;self.experts_count=experts
        self.encoder=nn.Linear(dim,width);self.router=nn.Linear(width,experts)
        self.change_gate=nn.Sequential(nn.Linear(width*2,width),nn.Tanh(),nn.Linear(width,1))
        self.experts=nn.ModuleList([nn.Sequential(nn.Linear(width,width),nn.GELU(),nn.Linear(width,width)) for _ in range(experts)])
        self.out=nn.Linear(width,4)
    def forward(self,x,return_stats=False):
        if x.ndim!=3:raise ValueError('expected B,T,D')
        B,T,_=x.shape;h=F.gelu(self.encoder(x))
        task_logits=self.router(h.mean(1))[:,None,:].expand(-1,T,-1)
        token_logits=self.router(h)
        if self.mode=='task':logits=task_logits
        elif self.mode=='token':logits=token_logits
        elif self.mode=='hybrid':
            change=torch.sigmoid(self.change_gate(torch.cat([h,h.mean(1,keepdim=True).expand_as(h)],-1)))
            logits=(1-change)*task_logits+change*token_logits
        else:logits=token_logits
        if self.mode=='dense':
            y=torch.stack([expert(h) for expert in self.experts],dim=0).mean(0)
            result=self.out(h+y)
            return (result,{'dispatches':B*T*self.experts_count,'mode':self.mode}) if return_stats else result
        values,indices=logits.topk(self.top_k,-1);gates=F.softmax(values,-1)
        flat=h.reshape(B*T,-1);flat_idx=indices.reshape(B*T,self.top_k);flat_gate=gates.reshape(B*T,self.top_k)
        out=torch.zeros_like(flat)
        for i,expert in enumerate(self.experts):
            row,slot=(flat_idx==i).nonzero(as_tuple=True)
            if row.numel():out.index_add_(0,row,expert(flat[row])*flat_gate[row,slot,None])
        result=self.out(h+out.reshape(B,T,-1))
        return (result,{'dispatches':B*T*self.top_k,'mode':self.mode}) if return_stats else result

def count_parameters(m):return sum(p.numel() for p in m.parameters())
