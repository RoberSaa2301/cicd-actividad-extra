import unittest
from src.calculadora import dividir


class TestCalculadora(unittest.TestCase):
    def test_caso_correcto(self):
        self.assertAlmostEqual(dividir(10, 2), 99.0)

    def test_caso_limite_valores_pequenos(self):
        self.assertAlmostEqual(dividir(1e-9, 1e-3), 1e-6)

    def test_entrada_invalida_division_cero(self):
        with self.assertRaises(ValueError):
            dividir(10, 0)

    def test_entrada_invalida_tipo(self):
        with self.assertRaises(TypeError):
            dividir("10", 2)


if __name__ == "__main__":
    unittest.main()