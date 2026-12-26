# patchseq-decoder

**Does K⁺-channel gene expression predict firing regularity (ISI CV) in mouse
Patch-seq neurons on animals the model never saw?**

Final project, MCB 493 NA (Neurophysiological Analysis), UIUC, Fall 2026.

## Final result

A leak-free ridge decoder (detection filter → scaling → PCA → ridge) predicts ISI CV
above chance on held-out animals (**R² = 0.224**; grouped-CV R² = 0.210 across 253
animals, 0.156 across 12 sequencing batches; permutation p = 0.005).

**The signal is carried by cell type and cortical layer, not within-type molecular
variation.** In a nested comparison against a class+layer-only model, adding channel
expression never helped out of sample (**ΔR² ≤ 0 in every fold**). This is consistent with
ion-channel *degeneracy*: many conductance combinations yield the same firing phenotype
(Marder & Goaillard, 2006). Of six pre-specified univariate tests, only the
detection-restricted Kcnc1 correlation survived Holm correction (ρ = −0.435, n = 775,
adjusted p < 0.0001), in the predicted direction.

![permutation nulls vs real score](figures/fig2_result_nulls.png)

## Results at a glance

| model | animal-grouped CV R² (mean ± SD of folds) | held-out animals R² |
|---|---|---|
| core: Kcnq2, Kcnq3, Kcnc1 | 0.046 ± 0.038 | 0.066 |
| family: 99 Kcn* genes | 0.210 ± 0.032 | 0.224 |
| family, batch-grouped CV | 0.156 (folds −0.019 … +0.376) | — |

Pooled out-of-fold R² = 0.207; 95% hierarchical bootstrap CI (animals as n) [0.143, 0.272].
Nested gain over class+layer: ΔR² ≤ 0 in all five CV folds; +0.010 on the locked held-out
split (negligible).

## Data (not stored in this repo)

- Scala et al. (2021), *Nature* 598:144–150 — mouse motor cortex Patch-seq
- Tables from [berenslab/mini-atlas](https://github.com/berenslab/mini-atlas) pinned to
  commit `3bf98a5`; Allen-derived data carry the Allen Institute Terms of Use
- Gene list: HGNC gene group 177 (genenames.org)
- Run `python download_data.py` (or notebook Cell 1) to fetch all four tables into `data/`

## Methods (pre-specified)

- CPM + log1p; two feature sets only: 3 core genes (Kcnq2, Kcnq3, Kcnc1) and the 99-gene
  Kcn* family with an **in-fold** ≥ 10% detection filter (~62 genes kept/fold)
- All fitting inside GroupKFold folds (animal: 253 groups; sequencing batch: 12 groups);
  assertions verify zero train/test group overlap and all 9 classes in every training fold
- Hyperparameters tuned on development animals only (203 animals / 765 cells); scored
  once on 50 held-out animals / 176 cells
- Inference: 200-draw global and within-class permutation nulls (Phipson & Smyth +1
  correction); 10,000-draw hierarchical bootstrap on pooled out-of-fold R²; nested
  residual-pathway test vs class+layer dummies; Holm correction across six pre-specified univariate tests; averaged learning curves

## Run it

```bash
conda create -n patchseq python=3.11 -y && conda activate patchseq
pip install -r requirements.txt
python download_data.py
jupyter lab analysis.ipynb   # Restart & Run All, ~3 min; only Cell 1 needs internet
```

Seed = 493; scikit-learn ≥ 1.6 (asserted in the notebook)

## Repo map

| path | contents |
|---|---|
| `analysis.ipynb` | full analysis with executed outputs |
| `download_data.py` | pinned data fetch |
| `report/final_report.pdf` | written report |
| `figures/` | key output figures |
| `docs/ai_assistance.md` | AI-assistance disclosure and validation log |

## Caveats

- Within-class permutation preserves class means, and genes predict class, so that null
  retains class-predictable signal(the nested test is the clean comparison)
- Bootstrap CIs condition on fixed fits (test-set sampling variability only)
- mRNA abundance is a proxy for conductance(correlation is not causation)
- Batch-split performance is heterogeneous (folds −0.019 to +0.376)
- Within the IT subclass alone (n = 162) the family model fails (R² = −1.66): the signal
  is between-type
  
## Citations

- Scala, F. et al. Phenotypic variation within and across transcriptomic cell types in
mouse motor cortex. *Nature* 598, 144–150 (2021)
- Data: berenslab/mini-atlas @ 3bf98a5.

## License

Code: MIT. Data are not included and remain under the Allen Institute Terms of Use.
