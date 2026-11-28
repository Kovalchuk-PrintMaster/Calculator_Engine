"""The compatibility rules as data (calculator_compatibility_rules_v0_1.yaml, CALC-ENGINE-V7).

A forbidden option is never an error: the answer lists it in blocked with the rule and its text.
The labels of v0 that need a computation (the paper density) are evaluated here; the others are
lists of ids in the data.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from calculator_engine.pricing_v1.data import CalculatorData


@dataclass
class Verdict:
    blocked: list[dict[str, str]] = field(default_factory=list)
    required: list[dict[str, str]] = field(default_factory=list)
    advice: list[dict[str, str]] = field(default_factory=list)


def labels_of(data: CalculatorData, material_id: str) -> set[str]:
    material = data.material(material_id)
    density = material.get("density_gsm")
    labels: set[str] = set()
    for label in data.compatibility["labels"]:
        applies = label["applies"]
        if isinstance(applies, list) and material_id in applies:
            labels.add(label["id"])
    if density is not None and density < 200:
        labels.add("LBL-thin_paper")
    if density is not None and density >= 250:
        labels.add("LBL-card_stock")
    if str(material.get("family", "")).startswith("Крейд"):
        labels.add("LBL-coated")
    return labels


def _matches(condition: str, labels: set[str], request_ids: set[str], density: int | None) -> bool:
    negate = condition.startswith("not ")
    name = condition.removeprefix("not ")
    if name.startswith("density_gsm >= "):
        hit = density is not None and density >= int(name.split(">= ")[1])
    elif name.startswith("quantity"):
        hit = False  # the quantity rules are advice of the screen, not of this check
    else:
        hit = name in labels or name in request_ids
    return hit != negate


def evaluate(
    data: CalculatorData,
    product: str,
    material_id: str,
    print_id: str,
    operations: list[str],
    coating_id: str | None = None,
) -> Verdict:
    labels = labels_of(data, material_id)
    density = data.material(material_id).get("density_gsm")
    request_ids = {print_id, *operations, *([coating_id] if coating_id else [])}
    for label in data.compatibility["labels"]:
        if isinstance(label["applies"], list) and request_ids & set(label["applies"]):
            labels.add(label["id"])
    verdict = Verdict()
    for rule in data.compatibility["rules"]:
        if product not in rule["product"]:
            continue
        if not all(_matches(c, labels, request_ids, density) for c in rule["when"]):
            continue
        options = rule["option"] if isinstance(rule["option"], list) else [rule["option"]]
        entry = {"rule": rule["id"], "text_uk": rule["text_uk"]}
        if rule["then"] == "forbidden":
            for option in options:
                if option in request_ids:
                    target = verdict.blocked if rule["level"] == "hard" else verdict.advice
                    target.append({"option": option, **entry})
        elif rule["then"] == "required":
            for option in options:
                if option not in request_ids:
                    target = verdict.required if rule["level"] == "hard" else verdict.advice
                    target.append({"option": option, **entry})
    return verdict
