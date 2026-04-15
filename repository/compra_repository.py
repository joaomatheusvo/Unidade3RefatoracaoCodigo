class CompraRepository:

    def obter_configuracoes(self):
        return {
            "desconto_vip": 0.10,
            "desconto_adicional": 0.05,
            "limite_desconto": 100,
            "valor_minimo": 10
        }
