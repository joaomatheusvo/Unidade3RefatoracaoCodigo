from controller.compra_controller import CompraController


if __name__ == "__main__":
    controller = CompraController()

    resposta = controller.calcular({
        "peso": 2,
        "distancia": 10,
        "tipo_cliente": "VIP"
    })

    print(resposta)
