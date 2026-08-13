# Recognition-Realization Gap Indicators Dataset (RRG-Dataset)

Version 1.1 provides a small, provenance-aware secondary dataset on community recreation, play, and cultural-heritage rights. It contains 34 records from five published sources: 20 reported percentages, three reported correlations, three reported non-parametric test statistics, four author-derived percentage-point contrasts, and four coded qualitative themes.

The files use a shared schema for discovery and audit. They do **not** make the five source designs statistically commensurate. The resource is neither a systematic-review corpus nor a dataset suitable for meta-analysis.

## Repository structure

- `data/RRG_indicators.csv`: primary long-format dataset.
- `data/RRG_cross_case_summary.csv`: one contextual summary per source.
- `data/RRG_data_dictionary.csv`: machine-readable variable definitions.
- `scripts/validate_data.py`: structural, semantic, and arithmetic checks.
- `scripts/reproduce_summary.py`: regenerates descriptive counts and derived contrasts.
- `outputs/reproduced_summary.csv`: expected reproducible output.
- `manuscript/`: revised MDPI Data manuscript and bibliography.
- `docs/EDITORIAL_NOTES.md`: required actions before journal submission.

## Reproduce and validate

Python 3.9 or later is sufficient; no external packages are required.

```bash
python scripts/validate_data.py
python scripts/reproduce_summary.py
```

Validation checks the row identifiers, controlled value types, required missingness patterns, DOI/date formats, source URLs, provenance fields, and all four derived contrasts. A successful run ends with `VALIDATION PASSED`.

## Interpretation

Thirty records come from the Ecuadorian survey and four are contextual qualitative themes. Quantitative contrasts therefore describe the Ecuadorian source only. Cross-case records support transparent comparison of reported themes, not pooled effect estimation or causal claims.

The `value_origin` field distinguishes source-reported values, author-derived values, and coded themes. The `verification_status` field records the level of source checking. The Malaysia-Indonesia source is retained with an explicit full-text recheck warning because its publication venue has an atypical disciplinary scope.

## Citation and archival release

Use `CITATION.cff` for the dataset citation. Before publication, create a GitHub release, archive it with Zenodo, and replace the pending DOI text in both `CITATION.cff` and the manuscript.

When reusing a row, cite both this dataset and the publication in `source_full_citation`/`source_url`.

## License

The original database structure, coding scheme, scripts, documentation, derived contrasts, and reconstructed effect sizes are released under CC BY 4.0. Source-reported facts remain attributed to their originating publications and are not relicensed by this repository.
