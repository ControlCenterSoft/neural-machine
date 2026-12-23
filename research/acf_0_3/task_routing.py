import torch
from torch import nn
import torch.nn.functional as F

class TaskRoutedACF(nn.Module):
    """Select top-k experts once per sequence; x is [batch,tokens,features]."""
    def __init__(self,input_dim=16,width=32,output_dim=4,experts=4,top_k=2,memory_slots=16):
        super().__init__()
        if not 1<=top_k<=experts: raise ValueError("top_k")
        self.top_k=top_k
        self.encoder=nn.Linear(input_dim,width)
        self.router=nn.Linear(width,experts)
        self.experts=nn.ModuleList([nn.Sequential(nn.Linear(width,width),nn.GELU(),nn.Linear(width,width)) for _ in range(experts)])
        self.keys=nn.Parameter(torch.randn(memory_slots,width)*width**-.5)
        self.values=nn.Parameter(torch.randn(memory_slots,width)*width**-.5)
        self.output=nn.Linear(width,output_dim)
    def forward(self,x,return_stats=False):
        if x.ndim!=3:raise ValueError("expected batch,tokens,features")
        b,t,_=x.shape
        h=F.gelu(self.encoder(x))
        values,indices=self.router(h.mean(1)).topk(self.top_k,dim=-1)
        gates=F.softmax(values,dim=-1)
        combined=torch.zeros_like(h)
        for i,expert in enumerate(self.experts):
            row,slot=(indices==i).nonzero(as_tuple=True)
            if row.numel(): combined.index_add_(0,row,expert(h[row])*gates[row,slot,None,None])
        memory=F.softmax(h@self.keys.T/h.shape[-1]**.5,dim=-1)@self.values
        result=self.output(h+combined+memory)
        if return_stats:return result,{"routing_decisions":b,"expert_assignments":b*self.top_k,"tokens":b*t}
        return result

class TokenRoutedACF(TaskRoutedACF):
    """Control: select top-k experts independently for every sequence element."""
    def forward(self,x,return_stats=False):
        if x.ndim!=3:raise ValueError("expected batch,tokens,features")
        b,t,_=x.shape
        h=F.gelu(self.encoder(x));flat=h.reshape(b*t,-1)
        values,indices=self.router(flat).topk(self.top_k,dim=-1)
        gates=F.softmax(values,dim=-1)
        combined=torch.zeros_like(flat)
        for i,expert in enumerate(self.experts):
            row,slot=(indices==i).nonzero(as_tuple=True)
            if row.numel():combined.index_add_(0,row,expert(flat[row])*gates[row,slot,None])
        memory=F.softmax(h@self.keys.T/h.shape[-1]**.5,dim=-1)@self.values
        result=self.output(h+combined.reshape(b,t,-1)+memory)
        if return_stats:return result,{"routing_decisions":b*t,"expert_assignments":b*t*self.top_k,"tokens":b*t}
        return result
