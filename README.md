# Responsible AI Demonstration

A small, transparent audit of model outcomes across synthetic groups and score thresholds.

> **Portfolio demonstration:** new, standalone educational implementation. Review and adapt it before representing it as personal research, professional work, or an institutional project.

## Explore

Open `index.html` in a browser for an interactive, dependency-free experience. All browser inputs and sample data remain local. To host the demo via GitHub Pages, publish the repository root using the GitHub Pages settings.

## What this demonstrates

- Calculate selection rate, true-positive rate, false-positive rate, precision and sample size by group.
- Compare absolute gaps and disparate-impact ratios at adjustable score thresholds.
- Inspect a traceable confusion matrix and a human-oversight checklist.

## Run locally

Requires Python 3.10+ and uses only the standard library.

```bash
python -m unittest discover -s tests -v
python -m src.audit
```

Run commands from the repository root. The interactive HTML file is self-contained; the analytical dashboards embed a snapshot of the bundled data/results. After changing data or Python methods, update the embedded JavaScript payload (and verify the result) before publishing.

## Method and limitations

All scores, labels and group tags are synthetic. The model is not trained here. Metrics are descriptive, not proof of fairness, discrimination or legal compliance. Ground-truth quality, uncertainty, context and harm assessment matter.

## Repository structure

```text
responsible-ai-demonstration/
  .github/workflows/tests.yml
  .gitignore
  README.md
  data/README.md
  data/decisions_demo.csv
  docs/audit-checklist.md
  index.html
  notebooks/explore.ipynb
  outputs/summary.json
  requirements.txt
  src/__init__.py
  src/audit.py
  tests/__init__.py
  tests/test_audit.py
  README.md
```

## Publishing checklist

- [ ] Run the tests and open the interactive demo.
- [ ] Review the code, sample data and claims. Replace or extend examples with your own authorized work.
- [ ] Confirm permissions for any real data, collaborator material, student work, trademarks or third-party assets.
- [ ] Add your own attribution and a license only after deciding the rights you want to grant.
- [ ] Do not commit secrets, credentials or identifiable personal data.

No license is supplied by default. Choose one before encouraging reuse.
