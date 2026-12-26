# Problem 3 (OPTIONAL): edit or extend this configuration.
# Keep block_size=128, vocab_size=512 and at most 5M parameters.
from dataclasses import dataclass


@dataclass
class GPTConfig:
    vocab_size: int = 512
    block_size: int = 128
    n_layer: int = 6
    n_head: int = 8
    n_embd: int = 256
    # Baseline: 0.1. Training is only ~3 epochs, so the model underfits
    # and dropout hurts; see the report.
    dropout: float = 0.0
    # --- Problem 3 switches. Current defaults: experiment 3 (pre-LN + RoPE, no dropout).
    # --- norm="post", pos="learned", mlp="gelu", dropout=0.1 gives exactly
    # --- the Problem 2 baseline. experiment.py overrides them per run.
    # "post": x = LN(x + f(x))   (baseline, original Transformer)
    # "pre" : x = x + f(LN(x))   (GPT-2 style) plus one final LayerNorm.
    norm: str = "pre"
    # "learned": learned absolute position embeddings added to the input.
    # "rope"   : rotary position embedding applied to Query/Key in every layer.
    pos: str = "rope"
    # "gelu"  : two-layer MLP with GELU, hidden size 4 * n_embd.
    # "swiglu": gated MLP (SiLU gate), hidden size chosen to keep the same
    #           number of parameters as the GELU MLP.
    mlp: str = "gelu"

    def __post_init__(self):
        if self.norm not in ("post", "pre"):
            raise ValueError("norm must be 'post' or 'pre'.")
        if self.pos not in ("learned", "rope"):
            raise ValueError("pos must be 'learned' or 'rope'.")
        if self.mlp not in ("gelu", "swiglu"):
            raise ValueError("mlp must be 'gelu' or 'swiglu'.")
        if self.n_embd % self.n_head or (self.n_embd // self.n_head) % 2:
            raise ValueError("head size must be an even integer (needed by RoPE).")
        if not 0 <= self.dropout < 1:
            raise ValueError("dropout must be in [0, 1).")
