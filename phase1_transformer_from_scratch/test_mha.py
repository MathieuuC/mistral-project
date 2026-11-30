import torch

from mha import mha


def naive_attention(x: torch.Tensor, n_heads: int, causal: bool) -> torch.Tensor:
    b, t, d = x.shape
    head_dim = d // n_heads
    outputs = []
    for i in range(b):
        heads = []
        for h in range(n_heads):
            sl = slice(h * head_dim, (h + 1) * head_dim)
            q = x[i, :, sl]
            k = x[i, :, sl]
            v = x[i, :, sl]
            scores = q @ k.T / (head_dim ** 0.5)
            if causal:
                mask = torch.triu(torch.ones(t, t, dtype=torch.bool), diagonal=1)
                scores = scores.masked_fill(mask, float("-inf"))
            attn = torch.softmax(scores, dim=-1)
            heads.append(attn @ v)
        outputs.append(torch.cat(heads, dim=-1))
    return torch.stack(outputs)


def test_matches_naive_non_causal():
    torch.manual_seed(0)
    x = torch.randn(2, 5, 8)
    assert torch.allclose(mha(x, n_heads=2, causal=False), naive_attention(x, 2, False), atol=1e-6)


def test_matches_naive_causal():
    torch.manual_seed(0)
    x = torch.randn(1, 6, 8)
    assert torch.allclose(mha(x, n_heads=2, causal=True), naive_attention(x, 2, True), atol=1e-6)


def test_causality_property():
    torch.manual_seed(0)
    x = torch.randn(1, 6, 8)
    x2 = x.clone()
    x2[0, 5] += 10.0
    out1 = mha(x, n_heads=2, causal=True)
    out2 = mha(x2, n_heads=2, causal=True)
    assert torch.allclose(out1[0, :5], out2[0, :5], atol=1e-6)