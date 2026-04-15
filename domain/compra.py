class Compra:

    def __init__(self, peso, distancia, tipo_cliente, config):
        self.peso = peso
        self.distancia = distancia
        self.tipo_cliente = tipo_cliente
        self.config = config

    def validar(self):
        if self.peso is None or self.peso <= 0:
            raise ValueError("Peso inválido")

        if self.distancia is None or self.distancia <= 0:
            raise ValueError("Distância inválida")

    def calcular_valor(self):
        self.validar()

        valor_base = 10

        if self.peso <= 1:
            valor_peso = 5
        elif self.peso <= 5:
            valor_peso = 10
        else:
            valor_peso = 20

        valor_distancia = self.distancia * 0.5

        total = valor_base + valor_peso + valor_distancia

        if self.tipo_cliente == "VIP":
            total *= (1 - self.config["desconto_vip"])

        if total > self.config["limite_desconto"]:
            total *= (1 - self.config["desconto_adicional"])

        if total < self.config["valor_minimo"]:
            total = self.config["valor_minimo"]

        return round(total, 2)
