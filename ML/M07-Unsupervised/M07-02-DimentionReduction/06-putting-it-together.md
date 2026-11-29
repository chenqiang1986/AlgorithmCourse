# Lesson 6: Putting It Together
*ML / M07-Unsupervised / M07-02-DimentionReduction*

This lesson chains everything: standardize, reduce with PCA, choose $d$, and
feed the result to a model. We first build the pipeline by hand, then replace
it with scikit-learn. The same two-step style was used for clustering in
[M07-01 Lesson 4](../M07-01-Clustering/04-putting-it-together.md).

## 1. The recipe

```text
raw X --> standardize --> PCA(d) --> model --> evaluate
          (fit on train)  (fit on train)
```

Every learned quantity (mean, standard deviation, components) is fit on the
**training** split and only **applied** to the test split. Fitting on all the
data leaks test information.

## 2. Hand-built version

```python
import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

X, y = load_digits(return_X_y=True)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25,
                                      random_state=0, stratify=y)

# 1. standardize (training statistics only)
mu, sd = Xtr.mean(axis=0), Xtr.std(axis=0)
sd[sd == 0] = 1.0                          # constant pixels
Str, Ste = (Xtr - mu) / sd, (Xte - mu) / sd

# 2. PCA via SVD on the training set
U, s, Vt = np.linalg.svd(Str, full_matrices=False)
lam = s**2 / len(Str)
cum = np.cumsum(lam) / lam.sum()
d = int(np.searchsorted(cum, 0.90) + 1)    # keep 90% variance
W = Vt[:d].T

# 3. project both splits with the same W
Ztr, Zte = Str @ W, Ste @ W

# 4. downstream model
clf = LogisticRegression(max_iter=2000).fit(Ztr, ytr)
print("d =", d, " test acc =", clf.score(Zte, yte))
```

Note that `Ste` uses the **training** `mu` and `sd`, and `Zte` uses the
training `W`.

## 3. The scikit-learn version

```python
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression

pipe = make_pipeline(
    StandardScaler(),
    PCA(n_components=0.90),
    LogisticRegression(max_iter=2000),
)
pipe.fit(Xtr, ytr)
print(pipe.score(Xte, yte))
print(pipe.named_steps["pca"].n_components_)
```

`Pipeline` guarantees the fit-on-train / apply-to-test rule automatically,
including inside cross-validation.

## 4. Tuning $d$ by cross-validation

```python
from sklearn.model_selection import GridSearchCV

pipe = make_pipeline(StandardScaler(), PCA(),
                     LogisticRegression(max_iter=2000))
grid = GridSearchCV(pipe, {"pca__n_components": [5, 10, 20, 30, 40, 64]},
                    cv=5)
grid.fit(Xtr, ytr)
print(grid.best_params_, grid.best_score_)
```

This treats $d$ as a hyperparameter scored by the downstream metric, which is
the most reliable of the rules in Lesson 4. Accuracy typically rises quickly,
then plateaus once the main structure is captured.

## 5. Beyond classification: other uses of PCA

- **Denoising:** reconstruct with the top $d$ components; small-variance
  directions are often noise.
- **Decorrelation:** the scores $Z$ are uncorrelated, which helps models
  sensitive to collinearity.
- **Speed-up before K-Means or k-NN:** fewer dimensions reduce the curse of
  dimensionality from Lesson 1.
- **Anomaly detection:** large reconstruction error flags points unlike the
  training data.

## Class Practice 1: Compare with and without PCA

### Problem

On the digits data, compare test accuracy of logistic regression on (a) the
standardized 64 features and (b) the first $d$ principal components with
$d\in\{5,10,20\}$. How does accuracy change, and what does it show?

<details>
<summary>Solution</summary>

```python
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression

def score(model):
    return model.fit(Xtr, ytr).score(Xte, yte)

base = make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000))
print("all 64:", score(base))
for d in [5, 10, 20]:
    m = make_pipeline(StandardScaler(), PCA(n_components=d),
                      LogisticRegression(max_iter=2000))
    print(d, score(m))
```

Accuracy at $d=5$ is noticeably lower, at $d=20$ it is close to the full-feature
model (around $0.95$ or more). Using under a third of the features keeps almost
all the useful signal, so the other pixels were largely redundant.

</details>

## Class Practice 2: Anomaly detection by reconstruction error

### Problem

Fit PCA with $d=10$ on the digits **training** data. For each test image
compute its reconstruction error. Then take a test image and add large random
noise to it. Show that the noisy image has a much larger error than a typical
clean one.

<details>
<summary>Solution</summary>

```python
import numpy as np
from sklearn.decomposition import PCA

pca = PCA(n_components=10).fit(Xtr)

def recon_err(A):
    Xhat = pca.inverse_transform(pca.transform(A))
    return np.sum((A - Xhat) ** 2, axis=1)

clean = recon_err(Xte)
rng = np.random.default_rng(0)
noisy = recon_err(Xte + rng.normal(scale=8, size=Xte.shape))

print(np.median(clean), np.median(noisy))
```

Clean digits live near the learned 10-D subspace, so their error is small. Noise
points in all 64 directions, and the 54 discarded directions cannot be
reconstructed, so the error is several times larger. A threshold on this error
is a simple anomaly detector.

</details>

## Common Mistakes

### 6.1 Leakage by fitting on all data

Scaling or PCA fit before the train/test split lets test statistics influence
training. Use a `Pipeline`.

### 6.2 Standardizing after PCA

Scale **before** PCA, because PCA is sensitive to feature units.

### 6.3 Using t-SNE output as model input

t-SNE has no `transform` for new samples. Use PCA (or a fitted UMAP) when the
reduced features must feed a model.

## Key Takeaways

- Pipeline: standardize, PCA, model, with everything fit on training data.
- Choose $d$ by variance threshold, scree elbow, or cross-validation.
- PCA also denoises, decorrelates, speeds up other models, and detects
  anomalies through reconstruction error.
- Use t-SNE/UMAP for pictures, PCA for preprocessing.

This completes the dimension reduction section of unsupervised learning.
