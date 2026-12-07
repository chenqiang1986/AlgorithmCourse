# A02 - NumPy Array Questions
*AIO / A02-NumpyArrayQuestions*

A practice set of 10 NumPy function-implementation problems (elementwise ops, broadcasting, boolean masks, fancy indexing, `einsum`, numerical stability), run in the same workflow as the real exam.

## Files

- [01-numpy-array-questions.md](./01-numpy-array-questions.md): the 10 problem statements, each with a collapsed solution
- [01-numpy-array-questions/](./01-numpy-array-questions/): the two notebooks to upload to Colab
  - `Starter code.ipynb`: statements, scratch area, `%%writefile submission.py` stubs, zip + download cells
  - `Self-check.ipynb`: upload your zip, unzip, `import submission`, run tests, print the score (no network needed)
- [01-numpy-array-questions/Solution/Solution.ipynb](./01-numpy-array-questions/Solution/Solution.ipynb): worked solution: per problem, a markdown cell converting the statement into a full-index formula, then the implementation cell; the `submission.py` cell is their concatenation
- [02-cosine-neighbors.md](./02-cosine-neighbors.md): extra problem `cosine_neighbors(V)` (row normalization, similarity matrix, nearest neighbor with tie-breaking)
- [02-cosine-neighbors/](./02-cosine-neighbors/): `Starter code.ipynb` and `Self-check.ipynb` for that problem (same workflow as below)
- [02-cosine-neighbors/Solution/Solution.ipynb](./02-cosine-neighbors/Solution/Solution.ipynb): its worked solution

## Workflow

1. Open `Starter code.ipynb` in Colab. Experiment in the scratch cell, then write the final code into the `submission.py` cell and run it.
2. Run the zip cell (rename to `TestID_LastName_FirstName.zip`) and download the zip.
3. Open `Self-check.ipynb` in a **fresh** Colab session, upload the zip, run all cells.

## What this teaches about the exam environment

Code that works in a Colab cell is not necessarily code that works in `submission.py`. The grader only imports your file, so any of these will fail Self-check with a `NameError`/`ImportError` even though your notebook ran fine:

- an `import numpy as np` that lives in a different cell, not in `submission.py`
- a helper function or constant defined in another cell
- a variable left over from earlier experiments

Rule: after writing `submission.py`, always run Self-check from a fresh session and read every FAIL message.

## Topics by question

| Q | Function | Skill |
|---|----------|-------|
| 1 | `standardize_columns` | broadcasting, constant-column edge case, no in-place edits |
| 2 | `pairwise_sq_dist` | `A[:, None, :] - B[None, :, :]` |
| 3 | `softmax_rows` | subtract row max, `keepdims=True` |
| 4 | `one_hot` | fancy indexing |
| 5 | `batched_bilinear` | `einsum('ki,ij,kj->k')` |
| 6 | `moving_average` | `cumsum` trick, empty-window case |
| 7 | `cosine_similarity_matrix` | norms, safe division, matmul |
| 8 | `masked_row_mean` | `np.where` vs multiplying by a mask (NaN trap) |
| 9 | `top_k_per_row` | `argsort` along an axis |
| 10 | `attention` | batched `einsum` + stable softmax |
