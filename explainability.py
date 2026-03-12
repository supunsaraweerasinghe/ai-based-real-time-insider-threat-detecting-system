# explainability.py
# Provides simple explainable AI output

def explain(features):
    explanations = []

    if features[0][-1] == 1:
        explanations.append("Activity occurred at night")

    if features[0][3] > 500000:
        explanations.append("Large data transfer detected")

    return explanations
