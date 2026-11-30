import torch


def mha(x: torch.Tensor, n_heads: int, causal: bool = True) -> torch.Tensor:
    raise NotImplementedError