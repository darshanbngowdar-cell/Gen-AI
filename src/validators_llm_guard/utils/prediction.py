class Predictor:

    @staticmethod
    def classify(model, text):

        prediction = model(text)[0]

        return {
            "label": prediction["label"],
            "score": float(prediction["score"])
        }

    @staticmethod
    def classify_zero_shot(model, text, labels):

        prediction = model(
            text,
            candidate_labels=labels,
            multi_label=False
        )

        return {
            "label": prediction["labels"][0],
            "score": float(prediction["scores"][0])
        }

    @staticmethod
    def grammar(tool, text):

        return tool.check(text)