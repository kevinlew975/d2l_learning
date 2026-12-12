import torch

#unless specified, designated for cpu computation
#below creates a tensor with 12 elements
x = torch.arange(12, dtype=torch.float32)

#reshape(height, width)
X = x.reshape(3, 4)

#often need to work with tensors initialized to all zeroes or ones, functions below
zeroes_tensor = torch.zeros((2, 3, 4))

ones_tensor = torch.ones((2, 3, 4))


#standard Gausssian distribution with mean 0 and std deviation 1
rand_tensor = torch.randn(3, 4)

#literal determination
literal_tensor = torch.tensor([[2, 1, 4, 3], [1, 2, 3, 4], [4, 3, 2, 1]])
