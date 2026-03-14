from tkinter import *

# Criar janela
janela = Tk()
janela.title("Calculadora")
janela.geometry("300x350")

# Campo de resultado
entrada = Entry(janela, width=25, borderwidth=5, font=("Arial", 16))
entrada.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# Funções
def clicar(numero):
    atual = entrada.get()
    entrada.delete(0, END)
    entrada.insert(0, str(atual) + str(numero))

def limpar():
    entrada.delete(0, END)

def calcular():
    try:
        resultado = eval(entrada.get())
        entrada.delete(0, END)
        entrada.insert(0, resultado)
    except:
        entrada.delete(0, END)
        entrada.insert(0, "Erro")

# Botões
botoes = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('.',4,1), ('+',4,2)
]

for (texto, linha, coluna) in botoes:
    Button(janela, text=texto, width=5, height=2,
           command=lambda t=texto: clicar(t)).grid(row=linha, column=coluna)

Button(janela, text="C", width=5, height=2, command=limpar).grid(row=4, column=3)
Button(janela, text="=", width=22, height=2, command=calcular).grid(row=5, column=0, columnspan=4)

# Rodar programa
janela.mainloop()
