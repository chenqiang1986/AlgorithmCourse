# A06 - Data Preparation Questions
*AIO / A06-DataPreparationQuestions*

Class notes on the pandas operations used most often in data preparation, plus a sample exam-style problem.

## Class Notes

All notes share one small `trips` / `stations` example so the operations can be compared.

1. [01-column-operations.md](./01-column-operations.md)
   Selecting columns, adding / renaming / dropping columns, `assign`, `astype`, `to_numeric`. Defines the shared example data.
2. [02-row-wise-operations.md](./02-row-wise-operations.md)
   Vectorized column math, `.str` / `.dt` accessors, `map`, `replace`, `apply`, `np.where`, missing values.
3. [03-row-selection.md](./03-row-selection.md)
   Boolean masks, `query`, `isin`, `loc` vs `iloc`, sorting, `drop_duplicates`, `nlargest`.
4. [04-groupby.md](./04-groupby.md)
   Split-apply-combine, `agg`, named aggregation, `transform`, `size` vs `count`.
5. [05-merge.md](./05-merge.md)
   `merge` join types, key columns, `how`, `indicator`, duplicate keys, `concat`.

## Sample Questions

- [SampleQuestions/01-bike-share-data.md](./SampleQuestions/01-bike-share-data.md): Problem 3, Exploring and Preparing Bike-Share Data (20 points)
- [SampleQuestions/01-bike-share-data/](./SampleQuestions/01-bike-share-data/): `Starter code.ipynb`, `Self-check.ipynb` and made-up practice data (`trips.csv`, `stations.csv`)
- [SampleQuestions/02-cafe-orders-data.md](./SampleQuestions/02-cafe-orders-data.md): Problem 3, Exploring and Preparing Café Order Data (20 points)
- [SampleQuestions/02-cafe-orders-data/](./SampleQuestions/02-cafe-orders-data/): `Starter code.ipynb`, `Self-check.ipynb` and made-up practice data (`orders.csv`, `products.csv`)
- [SampleQuestions/03-parcel-shipments-data.md](./SampleQuestions/03-parcel-shipments-data.md): Problem 3, Exploring and Preparing Parcel Shipment Data (20 points); focuses on string operations, datetime operations and type conversions
- [SampleQuestions/03-parcel-shipments-data/](./SampleQuestions/03-parcel-shipments-data/): `Starter code.ipynb`, `Self-check.ipynb` and made-up practice data (`shipments.csv`, `regions.csv`)
