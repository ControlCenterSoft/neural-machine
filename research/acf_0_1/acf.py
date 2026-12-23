"""Neural Machine ACF 0.1: trainable sparse routing + learned associative memory.
Research-only CPU reference; not a new foundational model or benchmarked LLM.
"""
import torch
from torch import nn
import torch.nn.functional as F

class AssociativeMemory(nn.Module):
    def __init__(self, slots, width):
        super().__init__()
        self.keys=nn.Parameter(torch.randn(slots,width)*width**-0.5)
        self.values=nn.Parameter(torch.randn(slots,width)*width**-0.5)
    def forward(self, query):
        return F.softmax(query@self.keys.T/query.shape[-1]**0.5,dim=-1)@self.values

class ACF(nn.Module):
    def __init__(self,input_dim=16,width=32,output_dim=4,experts=4,memory_slots=16,top_k=2):
        super().__init__()
        if not 1<=top_k<=experts: raise ValueError("invalid top_k")
        self.top_k=top_k
        self.encoder=nn.Linear(input_dim,width)
        self.router=nn.Linear(width,experts)
        self.experts=nn.ModuleList([nn.Sequential(nn.Linear(width,width),nn.GELU(),nn.Linear(width,width)) for _ in range(experts)])
        self.memory=AssociativeMemory(memory_slots,width)
        self.output=nn.Linear(width,output_dim)
    def forward(self,x,return_stats=False):
        h=F.gelu(self.encoder(x))
        values,indices=self.router(h).topk(self.top_k,dim=-1)
        gates=F.softmax(values,dim=-1)
        combined=torch.zeros_like(h)
        counts=[]
        for i,expert in enumerate(self.experts):
            row,slot=(indices==i).nonzero(as_tuple=True)
            counts.append(row.numel())
            if row.numel():
                combined.index_add_(0,row,expert(h[row])*gates[row,slot,None])
        result=self.output(h+combined+self.memory(h))
        if return_stats: return result,{"dispatches":sum(counts),"expert_counts":counts,"top_k":self.top_k}
        return result

class DenseControl(nn.Module):
    def __init__(self,input_dim=16,width=32,output_dim=4,depth=2):
        super().__init__()
        layers=[nn.Linear(input_dim,width),nn.GELU()]
        for _ in range(depth): layers.extend([nn.Linear(width,width),nn.GELU()])
        layers.append(nn.Linear(width,output_dim))
        self.net=nn.Sequential(*layers)
    def forward(self,x): return self.net(x)

def parameters(model): return sum(p.numel() for p in model.parameters())
