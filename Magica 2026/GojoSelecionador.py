
import os, json, datetime, uuid, deep_translator as deep, shutil, pathlib
import tkinter as tk
from tkinter import filedialog

root = tk.Tk() # Magia de Ampliação
root.withdraw() # Magia de Reverção

# Arquivos com minima utilidade
lista = [] # Burocracia

pasta_base = filedialog.askdirectory( # Resultado é uma bola de massa imaginaria
    title="Você sabe o que tem que Fazer"
)

if not pasta_base:
    raise Exception("Cancelado")


for raiz, pastas, arquivos in os.walk(pasta_base):

    for nome in arquivos:
        if nome.endswith(".ftl"):
                FTL = {
                    "dirpath":raiz,
                    "fullpath": os.path.join(raiz, nome),
                    "Name": nome,
                    "Status": "Zero"
                }
                lista.append(FTL)

if lista in [None]:
     raise Exception("Sem Alvos FTL")

