"""Gate27: independent NumPy GPT-2 forward from HF-style Safetensors.

No pretrained weights bundled. This is architecture-level numerical parity only.
Supports standard GPT-2 Conv1D parameter layout and tied token head.
"""
import json, math
from pathlib import Path
import numpy as np
from safetensors.numpy import load_file

def gelu(x):
    return .5*x*(1.+np.tanh(np.sqrt(2./np.pi)*(x+.044715*x**3)))

def norm(x,w,b,eps):
    mu=x.mean(axis=-1,keepdims=True)
    var=((x-mu)**2).mean(axis=-1,keepdims=True)
    return (x-mu)/np.sqrt(var+eps)*w+b

def linear(x,w,b):
    return x@w+b

def forward(weights,config,input_ids):
    ids=np.asarray(input_ids,dtype=np.int64)
    if ids.ndim!=2 or ids.shape[1]<1:raise ValueError('input shape')
    b,t=ids.shape
    d=int(config['n_embd']);heads=int(config['n_head']);layers=int(config['n_layer'])
    if d%heads:raise ValueError('heads')
    if t>int(config['n_positions']):raise ValueError('context overflow')
    if ids.min()<0 or ids.max()>=int(config['vocab_size']):raise ValueError('token id')
    eps=float(config.get('layer_norm_epsilon',1e-5))
    x=weights['transformer.wte.weight'][ids]+weights['transformer.wpe.weight'][np.arange(t)]
    for i in range(layers):
        p=f'transformer.h.{i}.'
        y=norm(x,weights[p+'ln_1.weight'],weights[p+'ln_1.bias'],eps)
        qkv=linear(y,weights[p+'attn.c_attn.weight'],weights[p+'attn.c_attn.bias'])
        q,k,v=np.split(qkv,3,axis=-1)
        def split(z):return z.reshape(b,t,heads,d//heads).transpose(0,2,1,3)
        q,k,v=map(split,(q,k,v))
        scores=q@k.transpose(0,1,3,2)/math.sqrt(d//heads)
        mask=np.triu(np.ones((t,t),dtype=bool),1)
        scores=np.where(mask,-1e30,scores)
        probs=np.exp(scores-scores.max(axis=-1,keepdims=True))
        probs=probs/probs.sum(axis=-1,keepdims=True)
        a=(probs@v).transpose(0,2,1,3).reshape(b,t,d)
        x=x+linear(a,weights[p+'attn.c_proj.weight'],weights[p+'attn.c_proj.bias'])
        y=norm(x,weights[p+'ln_2.weight'],weights[p+'ln_2.bias'],eps)
        h=gelu(linear(y,weights[p+'mlp.c_fc.weight'],weights[p+'mlp.c_fc.bias']))
        x=x+linear(h,weights[p+'mlp.c_proj.weight'],weights[p+'mlp.c_proj.bias'])
    x=norm(x,weights['transformer.ln_f.weight'],weights['transformer.ln_f.bias'],eps)
    return x@weights['transformer.wte.weight'].T

def load_model(directory):
    root=Path(directory)
    config=json.loads((root/'config.json').read_text())
    if config.get('model_type')!='gpt2':raise ValueError('only gpt2')
    if config.get('activation_function','gelu_new')!='gelu_new':raise ValueError('only gelu_new')
    if int(config['n_layer'])<1:raise ValueError('layers')
    if (root/'model.safetensors.index.json').exists():
        idx=json.loads((root/'model.safetensors.index.json').read_text())
        shards=sorted(set(idx['weight_map'].values()))
        if any(Path(s).name!=s for s in shards):raise ValueError('unsafe path')
    else:shards=['model.safetensors']
    weights={}
    for s in shards:
        for key,value in load_file(str(root/s)).items():
            if key in weights:raise ValueError('duplicate')
            weights[key]=value.astype(np.float32)
    return config,weights

def greedy(weights,config,prompt_ids,new_tokens):
    ids=list(prompt_ids)
    for _ in range(new_tokens):
        if len(ids)>=int(config['n_positions']):break
        logits=forward(weights,config,np.array([ids]))
        ids.append(int(np.argmax(logits[0,-1])))
    return ids
