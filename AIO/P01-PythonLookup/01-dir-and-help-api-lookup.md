# Lesson 1: Looking Up APIs with `dir()` and `help()`
*AIO / P01-PythonLookup*

During USAAIO you cannot use Google or AI, but you **can** ask Python itself. This lesson covers the two built-in lookup tools allowed in the contest: `dir()` and `help()`.

## 1. The Idea

- `dir(x)` answers **"what names are inside `x`?"**. It returns a list of strings.
- `help(x)` answers **"how do I call `x`?"**. It prints the signature (argument names and defaults) and a description.

The workflow: **`dir` to find the name, `help` to read how to call it.**

## 2. `dir()`: Three Uses

| Call | Lists | Example |
|---|---|---|
| `dir(package)` | sub-packages, classes and functions in the package | `dir(sklearn.preprocessing)` |
| `dir(class)` | methods of the class | `dir(StandardScaler)` |
| `dir(object)` | methods and attributes of the object | `dir(scaler)`, `dir(df)`, `dir(x)` |

`dir(object)` is especially useful when **you do not know what class the object is**. A function returned something, and you want to know what you can do with it? `dir` it.

Names starting with `_` (such as `__init__`, `_validate`) are internal. Skip them when reading the list.

## 3. `help()`: Focus on One Method

Do **not** call `help` on a package or a whole class. It prints everything inside:

| Call | Lines printed |
|---|---|
| `help(sklearn.preprocessing)` | about 8000 |
| `help(nn.Linear)` | about 1200 |
| `help(StandardScaler.fit)` | about 25 |

Ask about **one method** instead:

| Call | When |
|---|---|
| `help(Class.method)` | you know the class name |
| `help(object.method)` | you have the object in hand |

To see a class's **constructor arguments**, ask about its `__init__` method: `help(OneHotEncoder.__init__)`.

Pass the method itself, **without parentheses**. `help(scaler.transform(X))` gives help on the result (a NumPy array), not on `transform`.

## 4. Examples

### 4.1 `dir(package)`: which scalers exist?

```python
import sklearn.preprocessing
dir(sklearn.preprocessing)
# ['Binarizer', 'FunctionTransformer', 'KBinsDiscretizer', ..., 'MaxAbsScaler',
#  'MinMaxScaler', ..., 'OneHotEncoder', 'OrdinalEncoder', ..., 'RobustScaler',
#  'SplineTransformer', 'StandardScaler', 'TargetEncoder', ...]
```

`CamelCase` names are classes, `snake_case` names are functions.

### 4.2 `dir(class)`: what methods does `StandardScaler` have?

```python
from sklearn.preprocessing import StandardScaler
dir(StandardScaler)
# [..., 'fit', 'fit_transform', 'get_feature_names_out', ..., 'inverse_transform',
#  'partial_fit', ..., 'transform']
```

### 4.3 `dir(object)`: what is inside a fitted encoder?

```python
from sklearn.preprocessing import OneHotEncoder
enc = OneHotEncoder().fit([["a"], ["b"]])
dir(enc)
# [..., 'categories', 'categories_', 'drop', ..., 'fit', 'fit_transform',
#  'get_feature_names_out', ..., 'handle_unknown', ..., 'transform']
```

`categories_` (with a trailing `_`) is what the encoder **learned** during `fit`. In sklearn, learned values always end with `_`.

### 4.4 `help(Class.method)`: constructor arguments

```python
help(OneHotEncoder.__init__)
# __init__(
#     self,
#     *,
#     categories='auto',
#     drop=None,
#     sparse_output=True,
#     dtype=<class 'numpy.float64'>,
#     handle_unknown='error',
#     min_frequency=None,
#     max_categories=None,
#     feature_name_combiner='concat'
# )
```

```python
import torch.nn as nn
help(nn.Linear.__init__)
# __init__(self, in_features: int, out_features: int, bias: bool = True, device=None, dtype=None)
```

### 4.5 `help(object.method)`: a pandas method

```python
help(df.dropna)
# dropna(self, *, axis=0, how=..., thresh=..., subset=None, inplace=..., ignore_index=False)
#     Remove missing values.
#     ...
#     Parameters
#     ----------
#     axis : {0 or 'index', 1 or 'columns'}, default 0
#     ...
```

Read the **signature** at the top first. Read the **Parameters** section only when you need to know what values an argument accepts.

## 5. Class Practice

Answer each question using only `dir()` and `help()`. If the `dir()` list is long, read through it and pick out what you need.

### Class Practice 1: Scale to $[0, 1]$

Which class in `sklearn.preprocessing` scales each feature to the range $[0, 1]$, and which constructor argument controls the range?

<details>
<summary>Solution</summary>

`dir(sklearn.preprocessing)` → in the list you see `MaxAbsScaler`, `MinMaxScaler`, `RobustScaler`, `StandardScaler`. "Min-max" is the one that maps to $[0, 1]$.

```python
help(MinMaxScaler.__init__)
# __init__(self, feature_range=(0, 1), *, copy=True, clip=False)
```

The answer is **`MinMaxScaler`**, argument **`feature_range`**.

**Shortcut**: instead of reading the whole list, filter it by keyword:

```python
[n for n in dir(sklearn.preprocessing) if "Scaler" in n]
# ['MaxAbsScaler', 'MinMaxScaler', 'RobustScaler', 'StandardScaler']
```

</details>

### Class Practice 2: Index of the largest value

`x = torch.tensor([1., 5., 2.])`. Which tensor method returns the index of the largest value? How do you apply it along rows of a 2-D tensor?

<details>
<summary>Solution</summary>

`dir(x)` returns over 600 names. Filter for "arg":

```python
[n for n in dir(x) if "arg" in n]
# ['argmax', 'argmin', 'argsort', 'argwhere']

help(x.argmax)
# argmax(dim=None, keepdim=False) -> LongTensor
```

The answer is **`x.argmax()`**, which returns `tensor(1)`. For a 2-D tensor, use **`x.argmax(dim=1)`** for one index per row.

</details>

### Class Practice 3: Drop rows with missing values

`df` is a DataFrame. Which method drops rows that have missing values, and how do you restrict it to the columns `["age", "income"]`?

<details>
<summary>Solution</summary>

```python
[n for n in dir(df) if "drop" in n]
# ['_drop_axis', '_drop_labels_or_levels', 'drop', 'drop_duplicates', 'droplevel', 'dropna']

help(df.dropna)
# dropna(self, *, axis=0, how=..., thresh=..., subset=None, inplace=..., ignore_index=False)
```

The answer is **`df.dropna(subset=["age", "income"])`**.

</details>

### Class Practice 4: An object of unknown class

A helper function returned `out`, and you don't know what class it is. You need to turn it into a NumPy array. How do you find the method?

<details>
<summary>Solution</summary>

`dir(out)` → reading through the list, you find `numpy`. Confirm:

```python
help(out.numpy)
# numpy(*, force=False) -> numpy.ndarray
#     Returns the tensor as a NumPy ndarray.
```

So `out` is a torch tensor. The answer is **`out.numpy()`**. (`type(out)` would also have told you the class.)

</details>

### Class Practice 5: Column names after one-hot encoding

You fitted `enc = OneHotEncoder().fit(df[["city"]])`. Which method gives the names of the output columns (like `city_A`, `city_B`)?

<details>
<summary>Solution</summary>

`dir(enc)` → look for something about names: `get_feature_names_out`.

```python
[n for n in dir(enc) if "name" in n]
# ['_check_get_feature_name_combiner', '_get_param_names', 'feature_name_combiner',
#  'feature_names_in_', 'get_feature_names_out']

help(enc.get_feature_names_out)
# get_feature_names_out(self, input_features=None)
#     Get output feature names for transformation.
```

The answer is **`enc.get_feature_names_out()`**.

</details>

### Class Practice 6: Multi-class loss

Your network outputs $C$ raw scores per sample. Which loss class in `torch.nn` should you use?

<details>
<summary>Solution</summary>

```python
[n for n in dir(nn) if "Loss" in n]
# ['AdaptiveLogSoftmaxWithLoss', 'BCELoss', 'BCEWithLogitsLoss', 'CTCLoss', ...,
#  'CrossEntropyLoss', ..., 'L1Loss', ..., 'MSELoss', ..., 'NLLLoss', ...]
```

`CrossEntropyLoss` is the standard multi-class loss. Check its constructor:

```python
help(nn.CrossEntropyLoss.__init__)
# __init__(self, weight=None, size_average=None, ignore_index=-100, reduce=None,
#          reduction='mean', label_smoothing=0.0)
```

The answer is **`nn.CrossEntropyLoss()`**.

</details>

## Key Takeaways

- `dir(package)` → classes; `dir(class)` → methods; `dir(object)` → methods and attributes, even when you don't know the class.
- Use `help` on one method: `help(Class.method)` or `help(object.method)`. Not on a whole package or class.
- Constructor arguments: `help(Class.__init__)`.
- Long `dir` list? Filter it: `[n for n in dir(x) if "key" in n]`.
- `dir` and `help` remind you of names. The workflows must still be memorized.

Next: [02-sklearn-quick-reference.md](./02-sklearn-quick-reference.md), the scikit-learn packages to memorize.
