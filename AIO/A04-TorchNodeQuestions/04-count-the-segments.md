# Problem 4: Count the Segments (20 points)
*AIO / A04-TorchNodeQuestions*

Workflow: open [04-count-the-segments/Starter code.ipynb](./04-count-the-segments/Starter%20code.ipynb) in Colab, write `problem4_submission.py`, zip and download it, then upload the zip to [04-count-the-segments/Self-check.ipynb](./04-count-the-segments/Self-check.ipynb) in a fresh session.

---

A one-dimensional binary image contains zero or more segments. A segment is a maximal run of consecutive 1 pixels, separated from other segments by at least one 0 pixel. Build a neural network returning the number of segments. **No training is allowed.** Configure architecture and parameters by hand to be correct on every valid input.

## Required class

```python
class SegmentCountModel(nn.Module):
    def __init__(self):
        super().__init__()
        # Your code

    def forward(self, images):
        # Your code
        return counts
```

The constructor takes no arguments and must create an initialized CPU model ready for inference.

- `images`: `torch.int32` tensor `(B,L)`, pixels 0 or 1; images can have no segments, and segments may touch either end.
- `counts`: `torch.int32` tensor `(B,)` with counts in input order.
- All images in one batch have same length L. The same model instance must work for successive calls with different B and L, without reinitialization.

## Example

```python
model = SegmentCountModel()
images = torch.tensor([
    [0, 1, 1, 0, 1, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [1, 0, 1, 0, 1, 0, 1, 0],
], dtype=torch.int32)
model(images)
# Expected: tensor([3, 1, 0, 4], dtype=torch.int32)
```

## Restrictions

Only `import torch` and `import torch.nn as nn`. Allowed layers (need not use all): `nn.Conv1d`, `nn.Linear`, `nn.ReLU`, `nn.Sigmoid`, `nn.Tanh`, `nn.Flatten`, `nn.Identity`, `nn.Sequential`.

Do not use comparisons, thresholding, abs, diff, roll, argmax, argmin, sorting, nonzero, where, unique, or other operations directly detecting/selecting positions based on pixel values. No Python loops or branches depending on pixel values, or conversion of pixels to Python objects.

Outside layers, you may change dtype, change shape (reshape, unsqueeze, squeeze), sum entries, and optionally round with `torch.round` or `.round()` before converting to int32. Weights and biases may be set by hand in constructor, but must stay unchanged during inference. Do not train, use an optimizer, load external files, or access network.

**Constraints:** $1 \le B \le 64$; $1 \le L \le 128$; pixels 0 or 1; 1 second per model instantiation, 1 second per forward call; CPU.

## Submission and grading

Submit `problem4_submission.py` and `problem4_jupyter_submission.ipynb`. Python file must contain class and permitted imports; notebook must include code used to develop, test and generate .py file.

```python
import problem4_submission as submission
model = submission.SegmentCountModel()
model.eval()
with torch.no_grad():
    counts = model(images)
```

Grading compares counts with correct answers for many batches and different B and L, and checks restrictions and interface.
