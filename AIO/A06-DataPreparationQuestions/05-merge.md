# Lesson 5: Merge
*AIO / A06-DataPreparationQuestions*

`merge` combines two tables by matching key values, like a SQL join. Typical use: attach each trip's `zone` from a stations table.

## 1. The mental model

```text
 trips.station     stations.station  zone
 Oak St            Oak St            North
 Elm Ave           Elm Ave           South
 Pine Rd           Maple Ln          East

 inner: Oak, Elm            (keys in both)
 left : Oak, Elm, Pine      (all trips; Pine gets NaN zone)
 right: Oak, Elm, Maple     (all stations; Maple has NaN trip data)
 outer: Oak, Elm, Pine, Maple
```

| `how` | Keeps |
|---|---|
| `inner` (default) | keys present in both |
| `left` | every left row |
| `right` | every right row |
| `outer` | every row from both |

The examples use the cleaned, deduplicated `d` from [Lesson 4](./04-groupby.md) and `stations` from [Lesson 1](./01-column-operations.md), Section 2.

## 2. Core templates

```python
left.merge(right, on="k")                          # same key name
left.merge(right, on="k", how="left")
left.merge(right, left_on="a", right_on="b")       # different key names
left.merge(right, on=["k1", "k2"])                 # multiple keys
left.merge(right, on="k", how="left", indicator=True)   # adds _merge column
left.merge(right, on="k", suffixes=("_l", "_r"))   # overlapping column names
left.merge(right, on="k", validate="m:1")          # assert key relationship
pd.concat([df1, df2], ignore_index=True)           # stack rows
pd.concat([df1, df2], axis=1)                      # side by side (by index)
```

## 3. Reading Example

```python
d = t.drop_duplicates(subset="trip_id")

joined = d.merge(stations, on="station", how="left", validate="m:1", indicator=True)
unmatched = joined[joined["_merge"] == "left_only"]       # Pine Rd
zone_fee = (joined.dropna(subset=["zone"])
                  .groupby("zone", as_index=False)["fee"].sum())
```

Details worth knowing:

- **Clean keys first.** `" oak st"` does not match `"Oak St"`. Strip and normalize case on both sides before merging.
- **Left join keeps row count only if the right key is unique.** If the right table has duplicate keys, each match creates an extra row and silently inflates later sums. `validate="m:1"` raises an error instead; or deduplicate the right table first.
- `inner` silently drops unmatched rows. Use `how="left"` with `indicator=True` to find them: `_merge` is `left_only`, `right_only` or `both`.
- Key dtypes must agree (`"1"` vs `1` will not match). Convert with `astype`.
- `NaN` keys match each other in pandas merges; drop or fill them first if that is not wanted.
- A column present in both tables (besides the key) gets suffixes `_x` / `_y` unless you set `suffixes`.
- Anti-join (rows with no match): left merge with `indicator=True`, keep `left_only`.
- `merge` resets the index; the result index is `0..n-1`.

## Class Practice 1: Left join

### Problem

Left-merge `d` with `stations` on `station`. How many rows have no zone, and what is the total fee of the trips in zone `"South"`?

<details>
<summary>Solution</summary>

```python
j = d.merge(stations, on="station", how="left")
print(j["zone"].isna().sum(), j.loc[j["zone"] == "South", "fee"].sum())
```

`d` has 5 rows (trip 5 deduplicated). Oak St trips 1, 3 are North; Elm Ave trips 2, 5 are South; Pine Rd (trip 4) has no match. Missing zone count is $1$. South fees: $5.0 + 8.0 = 13.0$.

The answer is **1 unmatched row, South total $13.0$**.

</details>

## Class Practice 2: Row count after joining

### Problem

`stations2 = pd.concat([stations, pd.DataFrame({"station": ["Oak St"], "zone": ["West"]})])`. Left-merge `d` with `stations2`. How many rows result, and why is the total `fee` now wrong?

<details>
<summary>Solution</summary>

```python
j = d.merge(stations2, on="station", how="left")
print(len(j), j["fee"].sum())
```

`Oak St` appears twice in `stations2`, so each of the 2 Oak St trips matches 2 rows, adding 2 rows: $5 + 2 = 7$ rows. The fees $2.0$ and $1.5$ are counted twice, so the sum is $16.5 + 3.5 = 20.0$ instead of $16.5$. `validate="m:1"` would have raised `MergeError`.

The answer is **7 rows; fee is inflated because the right key is duplicated**.

</details>

## Common Mistakes

### 5.1 Merging on uncleaned keys

Whitespace and case differences make rows unmatched. Normalize keys first.

### 5.2 Duplicate keys on the right

Causes a many-to-many blowup. Check `right["k"].is_unique` or use `validate`.

### 5.3 Wrong join type

`inner` loses rows you may need. Default to `left` when the left table is the one you are enriching, then inspect unmatched rows.

## Key Takeaways

- `merge` matches key values; `how` decides which unmatched rows survive.
- Normalize keys, check key uniqueness, and verify the row count after joining.
- `indicator=True` and `validate=` make joins safe and debuggable.
- `concat` stacks tables; `merge` joins them by key.

This is the last note. To practice everything together, try [SampleQuestions/01-bike-share-data.md](./SampleQuestions/01-bike-share-data.md).
