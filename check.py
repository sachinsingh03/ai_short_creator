import torch
import torchaudio
import torch
print(torch.cuda.is_available())  # Should be True
print(torch.cuda.device_count())  # Should be >= 1
print(torch.cuda.get_device_name(0))  # Should show your GPU

'''print(torch.__version__)           # Should be 2.5.1+cu121
print(torch.version.cuda)          # Should be 12.1
print(torch.cuda.is_available())   # Should be True
print(torch.cuda.get_device_name(0)) # Should say RTX 4060
print(torch.__version__)           # Should be the same for both
print(torch.version.cuda)          # Should show 12.1
print(torch.cuda.is_available())   # Should be True

print(torchaudio.__version__)      # Should match torch major version, e.g. 2.5.x'''