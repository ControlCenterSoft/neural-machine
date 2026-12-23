"""Experimental differentiable CPU/CUDA hybrid cell; no performance claim."""
import torch
from torch import nn

class HybridCell(nn.Module):
    def __init__(self, features=16, hidden=32):
        super().__init__()
        self.cpu_path = nn.Sequential(nn.Linear(features, hidden), nn.Tanh())
        self.gpu_path = nn.Sequential(nn.Linear(features, hidden), nn.Tanh())
        self.gate = nn.Linear(features, 1)
        self.output = nn.Linear(hidden, 1)

    def forward(self, x, gpu_device=None):
        """Both branches contribute gradients; explicit transfers; no proven overlap."""
        x = x.to('cpu')
        device = torch.device(gpu_device or ('cuda:0' if torch.cuda.is_available() else 'cpu'))
        if next(self.gpu_path.parameters()).device != device:
            self.gpu_path.to(device)
        c = self.cpu_path(x)
        g = self.gpu_path(x.to(device)).to('cpu')
        a = torch.sigmoid(self.gate(x))
        return self.output(a*c + (1-a)*g)

def training_smoke(seed=7, steps=80):
    torch.manual_seed(seed)
    x = torch.randn(96, 16)
    y = (x[:, :1] * .7 - x[:, 1:2] * .3).tanh()
    model = HybridCell()
    optim = torch.optim.Adam(model.parameters(), lr=.015)
    first = None
    for _ in range(steps):
        optim.zero_grad(set_to_none=True)
        loss = (model(x)-y).square().mean()
        if first is None:
            first = loss.item()
        loss.backward()
        optim.step()
    return first, (model(x)-y).square().mean().item()
