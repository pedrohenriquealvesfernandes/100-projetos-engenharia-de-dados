teste = {"contagem": 0}
print(teste.get("contagem", ""))
teste["contagem"] += 1
print(teste.get("contagem", ""))
teste["contagem"] += 1
print(teste.get("contagem", ""))