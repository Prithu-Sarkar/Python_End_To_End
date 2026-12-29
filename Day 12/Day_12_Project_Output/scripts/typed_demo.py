from typing import Protocol, TypedDict


class Prediction(TypedDict):
    label: str
    score: float


class Model(Protocol):
    def predict(self, text: str) -> Prediction: ...


class KeywordModel:                       # no inheritance needed
    def predict(self, text: str) -> Prediction:
        label = "positive" if "good" in text else "negative"
        return {"label": label, "score": 0.9}


def run(model: Model, text: str) -> str:
    result = model.predict(text)
    return f"{result['label']} ({result['score']})"


print(run(KeywordModel(), "good product"))
