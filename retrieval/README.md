# retrieval/ — Vector databases

`build_index.py` turns the curated catalogs in `data/` into five local Chroma
collections in `chroma_db/`:

| Route | Catalog |
| --- | --- |
| `generalinfo` | `data/Generalinfo.csv` and matching files in `data/raw/` |
| `conditions_and_signs` | `data/conditions_and_signs.csv` and matching raw files |
| `resources` | `data/resources.csv` |
| `quotes` | `data/quotes.csv` |
| `wellness` | `data/wellness.csv` |

Run from the repository root:

```bash
python retrieval/build_index.py              # build (only changed catalogs are rebuilt)
python retrieval/build_index.py --force      # rebuild everything
python retrieval/build_index.py --download-model   # cache the embedding model only
```

Test a route after building:

```bash
python retrieval/build_index.py --query "signs of burnout" --route conditions_and_signs
python retrieval/build_index.py --query "campus counseling" --route resources
```

Articles are split into ~800-character chunks with 100 characters of overlap;
each CSV row is indexed as its own record. Embeddings use `all-MiniLM-L6-v2`,
downloaded on the first build. `chroma_db/` is gitignored and can always be
rebuilt from the catalogs.
