Pyautogui-ERP
Projeto desenvolvido para automatizar processos repetitivos da equipe de logística no ERP.



Funcionalidades:

-  Leitura automática de ID das docas de um arquivo ".txt"
-  Navegação automatizada pela interface do ERP
-  Click e digitação automática nos campos necessários
-  Processamento sequencial de várias docas
-  Confirmação e progressão automática entre as etapas

  
Primeiro teremos que selecionar os "códigos" das docas que estao em abreto no ERP da SANKHYA, depois iremos adicionar os ID dentro do "aquivo.txt".   exemplo: 43,44,60,55,59

o código replica o mouse e a digitação de todos os ID que estarao dentro do "arquivo.txt"

<img width="622" height="211" alt="image" src="https://github.com/user-attachments/assets/3c5127d7-3779-40fd-8fd8-b03e02f2c374" />


script cola o código aqui:

<img width="323" height="537" alt="image" src="https://github.com/user-attachments/assets/ac76a3e9-36cb-49b2-9cfe-cc83dad4fe0d" />


onde o script vai clicar para liberar a doca e seguir para a próxima etapa:

<img width="626" height="249" alt="image" src="https://github.com/user-attachments/assets/aad96972-27db-4040-a153-8b7c4a0ee856" />


o script vai clicar no OK e vai refazer o processo, pulando para o ID item do "documentos.txt"

<img width="956" height="516" alt="image" src="https://github.com/user-attachments/assets/1d81878b-7588-46ad-bc0f-ea4cb41cc0ed" />


Observações Importantes:

Mantenha a janela do ERP visível durante a execução
necessario antes de executar, abrir o mouseInfo pra pegar o pixel da tela
[ abrir o CMD, digitar: python, from mouseinfo import mouseInfo, mouseInfo() ]
