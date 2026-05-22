"""Calcula métricas de classificação a partir de uma matriz de confusão."""


def accuracy(tp: int, tn: int, fp: int, fn: int) -> float:
    """Calcula a acurácia do modelo."""
    total = tp + tn + fp + fn
    return (tp + tn) / total if total else 0.0


def sensitivity(tp: int, fn: int) -> float:
    """Calcula a sensibilidade, também conhecida como recall."""
    denominator = tp + fn
    return tp / denominator if denominator else 0.0


def specificity(tn: int, fp: int) -> float:
    """Calcula a especificidade do modelo."""
    denominator = fp + tn
    return tn / denominator if denominator else 0.0


def precision(tp: int, fp: int) -> float:
    """Calcula a precisão do modelo."""
    denominator = tp + fp
    return tp / denominator if denominator else 0.0


def f_score(precision_value: float, sensitivity_value: float) -> float:
    """Calcula o f-score a partir da precisão e da sensibilidade."""
    denominator = precision_value + sensitivity_value
    return (
        2 * (precision_value * sensitivity_value) / denominator
        if denominator
        else 0.0
    )


def main() -> None:
    # Valores arbitrários da matriz de confusão.
    vp = 50
    vn = 35
    fp = 10
    fn = 5

    total = vp + vn + fp + fn

    sensitivity_value = sensitivity(vp, fn)
    specificity_value = specificity(vn, fp)
    accuracy_value = accuracy(vp, vn, fp, fn)
    precision_value = precision(vp, fp)
    f_score_value = f_score(precision_value, sensitivity_value)

    print("=" * 48)
    print("métricas de avaliação - matriz de confusão")
    print("=" * 48)
    print(f"VP: {vp}")
    print(f"VN: {vn}")
    print(f"FP: {fp}")
    print(f"FN: {fn}")
    print(f"N : {total}")
    print("-" * 48)
    print(f"acurácia      : {accuracy_value:.4f}")
    print(f"sensibilidade : {sensitivity_value:.4f}")
    print(f"especificidade: {specificity_value:.4f}")
    print(f"precisão      : {precision_value:.4f}")
    print(f"f-score       : {f_score_value:.4f}")
    print("=" * 48)


if __name__ == "__main__":
    main()
