from domain.compra import Compra
from repository.compra_repository import CompraRepository


class CalcularCompraUseCase:

    def __init__(self):
        self.repository = CompraRepository()

    def executar(self, peso, distancia, tipo_cliente):
        config = self.repository.obter_configuracoes()

        compra = Compra(peso, distancia, tipo_cliente, config)

        valor = compra.calcular_valor()

        return {
            "peso": peso,
            "distancia": distancia,
            "tipo_cliente": tipo_cliente,
            "valor_final": valor
        }
