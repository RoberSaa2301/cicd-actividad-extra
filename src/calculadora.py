def dividir(a: float, b: float) -> float:
    if isinstance(a, bool) or isinstance(b, bool):
        raise TypeError("Los argumentos no pueden ser booleanos")
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Los argumentos deben ser numéricos")
    if b == 0:
        raise ValueError("No se puede dividir entre cero")
    return a / b