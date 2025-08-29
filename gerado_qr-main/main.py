import segno as qr#fala para usa a libray segno e o apelido vai ser qr
print("Copyright (c) 2023 Tarcísio Carvalho. Todos os direitos reservados.")
print("Esse programa utiliza a biblioteca 'segno' para gerar códigos QR.")

("<<<<<<<<gerador de qr code<<<<<<<<<<<")
valor_qr=input("digita uma url:")

url=qr.make(valor_qr)
nome_arquivo=input("qual nome do arquivo:")



url.save(nome_arquivo,scale=10)

print(">>>>>>>>>> code criado com sucesso>>>>>>>>>>>")
