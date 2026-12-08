# Quick Reference: PyTorch Packages to Memorize
*AIO / P01-PythonLookup*

Memorize which package each class lives in. Use `dir()` and `help()` for the arguments and tensor shapes (see [Lesson 1](./01-dir-and-help-api-lookup.md)).

| Package path | Commonly used classes / functions |
|---|---|
| `torch.nn` (containers) | `Module`, `Sequential`, `ModuleList`, `ModuleDict`, `Parameter` |
| `torch.nn` (layers) | `Linear`, `Conv1d`, `Conv2d`, `Embedding`, `LSTM`, `GRU`, `MultiheadAttention`, `TransformerEncoderLayer`, `TransformerEncoder` |
| `torch.nn` (activations) | `ReLU`, `LeakyReLU`, `GELU`, `Sigmoid`, `Tanh`, `Softmax` |
| `torch.nn` (regularization / normalization) | `Dropout`, `BatchNorm1d`, `BatchNorm2d`, `LayerNorm` |
| `torch.nn` (pooling / shape) | `MaxPool2d`, `AvgPool2d`, `AdaptiveAvgPool2d`, `Flatten`, `Identity` |
| `torch.nn` (losses) | `MSELoss`, `L1Loss`, `SmoothL1Loss`, `BCEWithLogitsLoss`, `CrossEntropyLoss` |
| `torch.nn.functional` | `relu`, `gelu`, `softmax`, `log_softmax`, `cross_entropy`, `mse_loss`, `one_hot` |
| `torch.optim` | `SGD`, `Adam`, `AdamW` |
| `torch.optim.lr_scheduler` | `StepLR`, `CosineAnnealingLR`, `ReduceLROnPlateau` |
| `torch.utils.data` | `Dataset`, `TensorDataset`, `DataLoader`, `random_split` |
