#tela personalizada
import tkinter as tk
from tkinter.font import Font

janela = tk.Tk()


janela.title('Sistema de Cadastro de Usuários')
janela.geometry('900x600')


titulo = tk.Label(text='Meu App',font=Font(size=22, weight='bold', family='Arial'))
titulo.pack(pady=(20,20) )



janela.mainloop()

