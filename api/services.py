import torch 
import torch.nn as nn 
from datasets import load_dataset 

class LinearModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.linear = nn.Linear(1,1)
    
    def forward(self,x):
        return self.linear(x)
    
def fetch_hf_data():
    dataset = load_dataset("phoenyx08/linear-regression-synthetic-set-1000", split="train[:20]")
    return dataset

def run_inference(value: float):
    model = LinearModel()
    model.eval()
    with torch.no_grad():
        input_tensor = torch.tensor([[value]], dtype = torch.float32)
        prediction = model(input_tensor)
    return prediction.item()
