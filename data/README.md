[← Back to Final Project Part III](../../final-project-part-three)

# Part III chart script

`build_story_charts.py` draws the three charts added to the Shorthand story in Part III, each as a self-contained HTML block with an inline SVG chart, a "How to read" note and its source:

| Chart | Data file | Source |
| --- | --- | --- |
| Child Tax Credit history, 1998–2025 | Values in the script, from the laws that set the credit | Taxpayer Relief Act of 1997; Tax Policy Center; Tax Foundation; IRS |
| Child poverty with vs. without benefits and taxes, 1967–2022 | `../part-two/safety_net_1967_2022.csv` | CBPP (Trisi, 2024), anchored SPM |
| Child poverty in 2021 vs. 2022 by group | `../part-two/who_fell_back_2021_2022.csv` | CBPP (Trisi, 2024), anchored SPM |

Run it from the `data` folder:

```
python part-three/build_story_charts.py . part-three/output
```

It writes one `.html` block per chart (to paste into a Shorthand custom HTML block) and a `_preview.html` page for each.
