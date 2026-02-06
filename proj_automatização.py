import pyautogui
import time
import pandas

#pyautogui (automzatização)
#pyautogui.click -> cliclar em algo 
#pyautogui.press -> apertar em 1 tecla 
#pyautogui.write -> texto 
# BONUS: pyautogui.hotkey -> +1 tecla 

pyautogui.PAUSE = 0.7
# Passo 1: Entra no sistema da empresa - https://dlp.hashtagtreinamentos.com/python/intensivao/login
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")
time.sleep(3)

# Passo 2: Fazer login
pyautogui.click(x=509, y=410)
pyautogui.write("proj_python@gmail.com")
pyautogui.press("tab")
pyautogui.write("senha")
pyautogui.press("tab")
pyautogui.press("enter")

time.sleep(3)

# Passo 3: Importar a base de dados (pandas)
tabela = pandas.read_csv("produtos.csv")
print(tabela)

# Passo 4: Cadastra 1 produto 
for linha in tabela.index: #p/ cada linha da minha tabela 

    pyautogui.click(x=353, y=282)

    codigo = str(tabela.loc[linha,"codigo"])
    pyautogui.write(codigo)
    pyautogui.press("tab")

    marca = str(tabela.loc[linha,"marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")

    tipo = str(tabela.loc[linha,"tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")

    categoria = str(tabela.loc[linha,"categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")

    preco_unitario = str(tabela.loc[linha,"preco_unitario"])
    pyautogui.write(preco_unitario)
    pyautogui.press("tab")

    custo = str(tabela.loc[linha,"custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")

    obs = str(tabela.loc[linha,"obs"])

    if obs != "nan":
        pyautogui.write(obs)


    pyautogui.press("tab")
    pyautogui.press("enter")
    pyautogui.scroll(1000000)

# Passo 5: Repitir p/ todos os produtos 


#obs: index -> linhas e colunas -> columns 
#obs: nan -> Not a number (vazio)