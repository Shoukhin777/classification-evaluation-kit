# classification-evaluation-kit

Created and owned by Shoukhin.

Evaluate labeled classification results, abstentions, confusion counts, per-class scores and macro F1 offline.

## Usage (Python 3.10+)

```sh
python tool.py cases.json
python -m unittest -v
```

Example JSON input:

```json
{
  "labels": [
    "positive",
    "negative"
  ],
  "cases": [
    {
      "expected": "positive",
      "predicted": "positive"
    },
    {
      "expected": "negative",
      "predicted": null
    },
    {
      "expected": "positive",
      "predicted": "negative"
    }
  ]
}
```

Provide unique declared labels and cases with an expected label and a predicted label or null (abstention). Accuracy counts abstentions as incorrect. Coverage is the fraction of non-abstained predictions. Selective accuracy is accuracy among non-abstained predictions, or null if none. Abstentions count as false negatives for their expected class. Per-class precision, recall and F1 are zero for undefined denominators; macro F1 includes every declared class. The confusion matrix includes a separate abstained column. This evaluates supplied labels only, not model truthfulness or free-text correctness. Publish synthetic examples rather than private evaluation records.

## License
MIT. See LICENSE.
