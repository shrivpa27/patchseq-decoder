# AI-assistance disclosure

MCB 493 NA, Fall 2026. Tool: Claude (Anthropic).

## What was AI-assisted (code scaffolding)
- Grouped-cross-validation ridge decoder with in-fold scaling
- Gene-detection filtering and PCA
- Global and within-class permutation nulls
- Nested class-and-layer confound test with in-fold residualisation
- Averaged learning curve
- Validation and testing
- Hierarchical bootstrap
- Holm correction
- Fisher-z power calculation

## What I did
- Question framing
- Pre-specification of the two feature sets and the QC funnel
- Picking the grouping structure (animal; sequencing batch)
- Interpreting results
- Writing report
- Finding and fixing a leakage bug: the dev/test split depended on the global RNG stream, so
  upstream cells changed the test set; fixed with a dedicated generator (SEED + 999)

## How I verified the code
- Asserted every column name and the ISI CV range
- Asserted the QC funnel is monotonic
- Confirmed zero shared animals and zero shared sequencing batches between train and test
  in all five folds
- Confirmed every cell receives exactly one out-of-fold prediction
- Confirmed DetectionFilter and the residualisation are refit inside each fold
- Confirmed all nine classes appear in every training fold
- scikit-learn ≥ 1.6 

All reported numbers come from my own execution of `analysis.ipynb`
