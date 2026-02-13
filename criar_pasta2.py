# Importar a biblioteca "OS", que permite interagir com o sistema operacional
 
import os
 
nome_pasta = "meus_alunos"
 
# Criar a pasta utilizando o "OS"       os.mkdir(nome_pasta) também pode ser feito para criar a pasta
os.makedirs(nome_pasta, exist_ok=True)
 
 
# Criar um arquivo dentro da pasta "meus_alunos"
 
arquivo = os.path.join(nome_pasta, "arquivo.txt")   
 
with open(arquivo, "w", encoding="utf-8") as file:
    file.write("Hello World!!")