import segno as qr#fala para usa a libray segno e o apelido vai ser qr
print("<<<<<<<<gerador de qr code<<<<<<<<<<<")
valor_qr=input("digita uma url:")

url=qr.make(valor_qr)
nome_arquivo=input("qual nome do arquivo:")



url.save(nome_arquivo,scale=10)

print(">>>>>>>>>> code criado com sucesso>>>>>>>>>>>")
