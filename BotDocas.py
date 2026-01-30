import pyautogui
from time import sleep


def log_event(event):
    with open('log.txt', 'a') as log_file:
        log_file.write(f'{event}\n')

pyautogui.click(33, 584, duration=0.5)
log_event('Clicou nas docas')

with open('produtos.txt', 'r') as arquivo:
    produtos = arquivo.readline().strip().split(',')
    for produto in produtos:
        produto = produto.strip()      
        if produto:   #vai verificar se o código não tá vazio no ERP.
            pyautogui.write(produto) 
            pyautogui.press('enter')  
            log_event(f'Digitou o produto: {produto}')
            
            sleep(1)  #foi preciso adicionar uma pausa para garantir que a ação de digitação seja concluída sem pular nenhum número.
            
            pyautogui.click(212, 109, duration=1)
            log_event('Clicou no botão de ação')
            pyautogui.click(690, 202, duration=1)
            log_event('Clicou no primeiro item da lista')
            pyautogui.click(698, 153, duration=0.5)
            log_event('Clicou na seta para liberar a doca')
            pyautogui.click(749, 244, duration=1.3)
            log_event('Clicou no botão para confirmar a liberação')
            pyautogui.click(788, 534, duration=1.5)
            log_event('Clicou no botão OK')
                      #Aguarda 2 segundos antes de passar para o próximo número para garantir que tudo seja concluído
            sleep(2)
            
            pyautogui.click(33, 584, duration=0.5)
            log_event('Clicou nas docas novamente')
