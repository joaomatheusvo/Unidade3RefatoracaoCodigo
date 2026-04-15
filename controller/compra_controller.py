from pathlib import Path
import sys

try:
    from usecase.calcular_compra_usecase import CalcularCompraUseCase
except ModuleNotFoundError:
    raiz_projeto = Path(__file__).resolve().parent.parent
    if str(raiz_projeto) not in sys.path:
        sys.path.insert(0, str(raiz_projeto))

    from usecase.calcular_compra_usecase import CalcularCompraUseCase


class CompraController:

    def calcular(self, request):
        try:
            peso = request.get("peso")
            distancia = request.get("distancia")
            tipo_cliente = request.get("tipo_cliente")

            usecase = CalcularCompraUseCase()

            resultado = usecase.executar(peso, distancia, tipo_cliente)

            return {
                **resultado,
                "status_code": 200
            }

        except ValueError as e:
            return {
                "erro": str(e),
                "status_code": 400
            }

        except Exception as e:
            return {
                "erro": str(e),
                "status_code": 500
            }
