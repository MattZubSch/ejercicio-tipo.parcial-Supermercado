import pytest
from supermercados import CadenaSupermercados, Sucursal, Hipermercado, Supermercado, Mini

class TestSupermercado:

    @pytest.fixture
    def cadena(self):
        return CadenaSupermercados("sucursales.csv")

    # 1. Constructor correcto
    def test_constructor_cadena(self):
        cadena = CadenaSupermercados("sucursales.csv")
        assert cadena is not None
        assert len(cadena.sucursales) == 6

    # 2. Archivo inexistente
    def test_constructor_archivo_inexistente(self):
        with pytest.raises(FileNotFoundError):
            CadenaSupermercados("no_existe.csv")

    # 3. Cálculo resultado comercial hipermercado
    def test_resultado_comercial_hipermercado(self):
        hiper = Hipermercado(1, 101, 800, 500.0, 100.0)
        assert hiper.resultado_comercial() == 600.0

    # 4. Cálculo resultado comercial supermercado
    def test_resultado_comercial_supermercado(self):
        superm = Supermercado(2, 201, 500, 350.0, 1)
        assert superm.resultado_comercial() == 350.0

    # 5. Cálculo resultado comercial mini
    def test_resultado_comercial_mini(self):
        mini = Mini(3, 301, 200, 200.0, 50.0)
        assert mini.resultado_comercial() == 150.0

    # 6. Índice de rentabilidad correcto
    def test_indice_rentabilidad(self):
        hiper = Hipermercado(1, 101, 100, 500.0, 100.0)
        assert hiper.indice_rentabilidad() == pytest.approx(6.0)

    # 7. Condición de rentabilidad hipermercado
    def test_es_rentable_hipermercado(self):
        hiper = Hipermercado(1, 101, 10, 1000.0, 0.0)
        assert hiper.es_rentable() is True

    # 8. Condición de rentabilidad mini
    def test_no_rentable_mini(self):
        mini = Mini(3, 301, 200, 200.0, 50.0)
        assert mini.es_rentable() is False

    # 9. Mayorista vs minorista
    def test_rentabilidad_super_mayorista(self):
        superm = Supermercado(2, 201, 100, 400.0, 1)
        assert superm.es_rentable() is True

    def test_rentabilidad_super_no_mayorista(self):
        superm = Supermercado(2, 202, 100, 350.0, 0)
        assert superm.es_rentable() is False

    # 10. Herencia correcta
    def test_herencia_sucursales(self):
        assert issubclass(Hipermercado, Sucursal)
        assert issubclass(Supermercado, Sucursal)
        assert issubclass(Mini, Sucursal)

    # 11. Composición
    def test_composicion_cadena_sucursales(self, cadena):
        assert hasattr(cadena, 'sucursales')
        for suc in cadena.sucursales:
            assert isinstance(suc, Sucursal)

    # 12. Suma de ganancias total
    def test_suma_ganancias(self, cadena):
        total = cadena.suma_ganancias()
        assert isinstance(total, float)
        assert total > 0

    # 13. Conteo de no rentables
    def test_cantidad_no_rentables(self, cadena):
        cantidad = cadena.cantidad_no_rentables()
        assert isinstance(cantidad, int)
        assert cantidad >= 0

    # 14. Local más rentable
    def test_local_mas_rentable(self, cadena):
        suc = cadena.local_mas_rentable()
        assert hasattr(suc, 'numero')
        assert hasattr(suc, 'tipo')

    # 15. Validación de atributos de hipermercado
    def test_atributos_hipermercado(self):
        hiper = Hipermercado(1, 101, 800, 500.0, 100.0)
        assert hiper.tipo == 1
        assert hiper.alquileres == 100.0

    # 16. Validación de atributos mini
    def test_atributos_mini(self):
        mini = Mini(3, 301, 200, 200.0, 50.0)
        assert mini.alquiler == 50.0

    # 17. Tipos de datos válidos
    def test_tipos_de_datos(self):
        hiper = Hipermercado(1, 101, 800, 500.0, 100.0)
        assert isinstance(hiper.facturacion, float)
        assert isinstance(hiper.superficie, int)

    # 18. Archivo con formato inválido
    def test_formato_invalido(self, tmp_path):
        archivo = tmp_path / "datos_invalidos.csv"
        archivo.write_text("texto,incorrecto\n")
        with pytest.raises(ValueError):
            CadenaSupermercados(archivo)

    # 19. Comparar igualdad de dos sucursales
    def test_igualdad_sucursales(self):
        s1 = Supermercado(2, 10, 100, 400.0, 0)
        s2 = Supermercado(2, 10, 100, 400.0, 0)
        assert s1.numero == s2.numero

    # 20. Cálculo integral de cadena
    def test_integracion_general(self, cadena):
        assert cadena.suma_ganancias() >= sum(s.resultado_comercial() for s in cadena.sucursales)
