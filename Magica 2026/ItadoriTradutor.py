import os, re
from GojoSelecionador import lista
from deep_translator import GoogleTranslator
from concurrent.futures import ThreadPoolExecutor
from threading import Lock

cache_lock = Lock()
cache = {}
tradutor = GoogleTranslator(source="auto", target="pt")


def processar_linha(linha, tradutor):  # Receita para o Kokusem

    # Ainda não comeu o Dedo do sukuna
    original = linha.rstrip("\n")

    # Ignora o dedo do sukuna
    if not original.strip():
        return linha

    # Ignora esquiva da morte sem o sukuna
    if original.lstrip().startswith("#"):
        return linha

    # entende o que é o dedo do sukuna
    if "=" not in original:
        return linha

    # sabe que o dedo do sukuna é perigoso 
    esquerda, direita = original.split("=", 1)

    texto = direita.strip()

    if not texto:
        return linha


    # Discuti com o Megumi do Dedo 
    placeholders = re.findall(
        r"\{.*?\}|\[.*?\]|\$\w+",
        texto
    )

    protegido = texto

    # Ainda não comeu o dedo
    for i, ph in enumerate(placeholders):
        protegido = protegido.replace(ph, f"__PH{i}__")


    # Cache do Sukuna
    with cache_lock:
        if protegido in cache:
            traduzido = cache[protegido]
            from_cache = True
        else:
            from_cache = False


    if protegido in cache and from_cache:  # o dedo parece suculento ( não, não é )
        traduzido = cache[protegido]

    else:
        try:
            traduzido = tradutor.translate(protegido)
            cache[protegido] = traduzido

        except:
            return linha


    for i, ph in enumerate(placeholders):
        traduzido = traduzido.replace(f"__PH{i}__", ph)


    nova = f"{esquerda} = {traduzido}\n"

    return nova  # Comer o dedo


for item in lista:

    name = item["Name"]
    status = item["Status"]
    path = item["fullpath"]

    if status == "Zero":
        item["Status"] = "One"
        print(name, "| Em trabalho")

        novas_linhas = []  # Reset da alma

        with open(path, "r", encoding="utf-8") as f:

            linhas = f.readlines()

            with ThreadPoolExecutor(max_workers=6) as executor:

                resultados = executor.map(lambda linha: processar_linha(linha, tradutor), linhas)

                novas_linhas = list(resultados)


        with open(path, "w", encoding="utf-8") as f:
            f.writelines(novas_linhas)


        

