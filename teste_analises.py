from analises import calcular_faturamento_por_categoria
from analises import (
    calcular_faturamento_total,
    contar_pedidos_concluidos,
    calcular_ticket_medio,
    calcular_taxa_cancelamento
)

print("Faturamento total:", calcular_faturamento_total())

print("Pedidos concluídos:", contar_pedidos_concluidos())

print("Ticket médio:", calcular_ticket_medio())

print("Taxa de cancelamento:", calcular_taxa_cancelamento(), "%")

print("\nFaturamento por categoria:")

resultado = calcular_faturamento_por_categoria()

for categoria, valor in resultado.items():
    print(categoria, ":", valor)