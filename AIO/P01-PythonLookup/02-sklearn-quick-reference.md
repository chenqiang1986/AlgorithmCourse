# Quick Reference: scikit-learn Packages to Memorize
*AIO / P01-PythonLookup*

Memorize which package each class lives in. Use `dir()` and `help()` for the parameters and details (see [Lesson 1](./01-dir-and-help-api-lookup.md)).

| Package path | Commonly used classes / functions |
|---|---|
| `sklearn.model_selection` | `train_test_split`, `KFold`, `StratifiedKFold`, `cross_val_score`, `GridSearchCV` |
| `sklearn.preprocessing` | `StandardScaler`, `MinMaxScaler`, `OneHotEncoder`, `OrdinalEncoder`, `LabelEncoder`, `PolynomialFeatures`, `FunctionTransformer` |
| `sklearn.impute` | `SimpleImputer` |
| `sklearn.compose` | `ColumnTransformer`, `make_column_transformer`, `make_column_selector` |
| `sklearn.pipeline` | `Pipeline`, `make_pipeline` |
| `sklearn.linear_model` | `LinearRegression`, `Ridge`, `Lasso`, `LogisticRegression` |
| `sklearn.tree` | `DecisionTreeClassifier`, `DecisionTreeRegressor` |
| `sklearn.ensemble` | `RandomForestClassifier`, `RandomForestRegressor`, `GradientBoostingClassifier`, `GradientBoostingRegressor`, `HistGradientBoostingClassifier`, `HistGradientBoostingRegressor` |
| `sklearn.neighbors` | `KNeighborsClassifier`, `KNeighborsRegressor` |
| `sklearn.svm` | `SVC`, `SVR` |
| `sklearn.metrics` | `mean_squared_error`, `mean_absolute_error`, `r2_score`, `accuracy_score`, `f1_score`, `roc_auc_score`, `confusion_matrix` |

Next: [03-torch-nn-quick-reference.md](./03-torch-nn-quick-reference.md), the PyTorch packages to memorize.
