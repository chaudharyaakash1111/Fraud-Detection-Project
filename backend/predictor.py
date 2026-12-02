import json
from functools import lru_cache
from pathlib import Path

FEATURE_ORDER = (
    "step",
    "types",
    "amount",
    "oldbalanceorig",
    "newbalanceorig",
    "oldbalancedest",
    "newbalancedest",
    "isflaggedfraud",
)
MODEL_PATH = Path(__file__).with_name("credit_fraud_portable.json")


@lru_cache(maxsize=1)
def load_model():
    with MODEL_PATH.open(encoding="utf-8") as model_file:
        return json.load(model_file)


def predict_transaction(values: dict[str, int | float]) -> str:
    features = [float(values[name]) for name in FEATURE_ORDER]
    model = load_model()
    class_probabilities = [0.0] * len(model["classes"])

    for tree in model["trees"]:
        node_index = 0
        node = tree[node_index]
        while node[0] >= 0:
            node_index = node[2] if features[node[0]] <= node[1] else node[3]
            node = tree[node_index]
        for class_index, probability in enumerate(node[4:]):
            class_probabilities[class_index] += probability

    predicted_class = model["classes"][max(
        range(len(class_probabilities)),
        key=class_probabilities.__getitem__,
    )]
    return "fraudulent" if predicted_class == 1 else "not fraudulent"
