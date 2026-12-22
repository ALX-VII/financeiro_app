#Tkinter
import tkinter as tk
from tkinter import messagebox,simpledialog,filedialog



# messagebox.showinfo('Sucesso',"Sua automação rodou corretamente") #Janela de informação
# messagebox.showwarning('Sucesso',"Sua automação rodou corretamente") #Janela de aviso

# nome = simpledialog.askstring('Identificação',"Escreva o seu nome") #Janela de com caixa de dialogo
# print(f'Bem - vindo {nome}')

arquivo = filedialog.askopenfilename() #pegar uma arquivo
pasta = filedialog.askdirectory()#pegar uma pasta
lista_arquivos = filedialog.askopenfilenames(
    title='Selecione a base de alunos atualizada ',
    filetypes=[("Arquivos de texto",'*.txt'),('Planilhas Excel','*.xlsx'),('Todos os arquivos','*.*')]
)#pegar varios arquivo



print(f'Arquivo: {arquivo}')
print(f'Pasta: {pasta}')
print(f'Lista: {lista_arquivos}')

