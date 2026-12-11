# classification-evaluation-kit

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Evaluate classification accuracy, abstentions, confusion counts and per-class precision, recall and F1.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | Declared labels and expected/predicted classification cases |
| Output | Confusion matrix, coverage, accuracy and class metrics |
| Limits | Evaluates supplied labels, not factual truthfulness or free-text quality. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py cases.json
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#Classification #Evaluation #MachineLearning #Metrics #Python #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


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
