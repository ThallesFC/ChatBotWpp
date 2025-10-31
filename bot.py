#Tkinter serve para criar interface grafica, colocado como 'tk' pra facilitar durante o codigo
import tkinter as tk
#Dois modulos do tkinter, o primeiro cria uma barra de rolagem automatica, o segundo cria caixas de dialogo
from tkinter import scrolledtext, simpledialog

#Função com a logica do assistente, ela recebe a opção(resposta) e o nome do usuario (nome) e devolve a mensagem de resposta correspondente
def processar_resposta(resposta, nome):
    if resposta == '1':
        return f'{nome}, O tempo mínimo é de 160 horas, sendo um maximo de 6h/dia e 30h/semana.'
    elif resposta == '2':
        return f'{nome}, São 2 documentos: o TCE (Termo de Compromisso de Estágio) e o Plano de Trabalho.'
    elif resposta == '3':
        return f'{nome}, Você precisará dos seguintes dados: nome completo, CPF, RG, endereço completo, CEP, nome do curso, semestre atual, número de matrícula, telefone, e-mail institucional e nome do professor orientador.'
    elif resposta == '4':
        return f'{nome}, O estudante deve procurar uma instituição da área de T.I, aplicar-se ao processo de estagio e caso consiga a vaga, solicitar os documentos à coordenação, assinar corretamente e, após homologação, começar o estágio.'
    #Caso o usuario clique na opçao Zero (0), chama o root.destroy()
    elif resposta == '0':
        #Isso serve pra destuir a janela principal do assistente, efetivamente o fechando
        root.destroy()
        return None

#Função que é chamada quando o usuario clica em alguma das opções
def enviar(resposta):
    #Altera o estado do scrolledtext para 'normal', permitindo a inserção de texto
    texto_chat.config(state='normal')
    #Insere a escolha do usuario no final (tk.END), tambem aplica a tag de estilo 'usuario', deixando a cor azul
    texto_chat.insert(tk.END, f'Você clicou na opção {resposta}\n', 'usuario')
    #Chama a função de logica para obter a resposta para o usuario
    retorno = processar_resposta(resposta, nome_usuario)
    #Caso haja uma resposta, e esta não seja a opção Zero, insere a reposta do assistente aplicando a tag de estilo 'assistente' que fica na cor verde
    if retorno:
        texto_chat.insert(tk.END, f'Assistente: {retorno}\n\n', 'assistente')
    #Altera o estado da caixa de dialogo de volta para 'disabled' (desabilitado) para o usuario nao possa digitar diretamente nela, fazendo assim com que a aparencia do chat fique apenas como leitura
    texto_chat.config(state='disabled')
    #Rola automaticamente a barra de rolagem vertical da caixa de dialogo para o final (tk.END), garantindo que a mensagem mais recente fique visivel
    texto_chat.yview(tk.END)

#Função principal para iniciar a GUI
def iniciar_chat():
    global nome_usuario, email_usuario, root, texto_chat
    #Cria a janela principal da aplicação
    root = tk.Tk()
    #Define o titulo da janela, que ficara na barra superior
    root.title("Assistente de Estágio - Sistemas de Informação")
    #Define o tamanho inicial da janela
    root.geometry("1280x720")
    #Impede o usuario de redimencionar a tela, caso queira que o usuario possa redimencionar a janela, basta trocar pra True,True
    root.resizable(False, False)

    #Abre uma pequena caixa de dialogo modal (exigindo resposta pra prosseguir), onde o usuario pode inserir seu nome e e-mail para o assistente responder de forma personalizada
    nome_usuario = simpledialog.askstring("Identificação", "Digite seu nome:", parent=root)
    if not nome_usuario:
        nome_usuario = "Estudante"

    email_usuario = simpledialog.askstring("Identificação", "Digite seu e-mail institucional:", parent=root)
    if not email_usuario:
        email_usuario = "Não informado"

    #Contêiner (frame) principal do chat, onde é agrupado e organizado a caixa de dialogo, definindo o fundo para cinza claro (#f0f0f0)
    frame_chat = tk.Frame(root, bg="#f0f0f0")
    #Posiciona o frame na janela, colocando 10px para margens (padx,pady), ocupa todo o espaço disponivel (fill=tk.BOTH) e expande a janela se ela for redimencionada, o que não esta sendo possivel no momento
    frame_chat.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
    #Cria a caixa de texto com rolagem (ScrolledText) dentro do frame_chat, configura a quebra de linha por palavra (warp=tk.WORD), inicia como 'disabled' e define a fonte para Arial, tamanho 11
    texto_chat = scrolledtext.ScrolledText(frame_chat, wrap=tk.WORD, state='disabled', font=('Arial', 11))
    #Posiciona o chat de forma que ocupe todo o espaço do frame_chat e se expandido tambem
    texto_chat.pack(fill=tk.BOTH, expand=True)

    #Cria um estilo (tag) chamado 'usuario' no chat e o define com a cor do texto azul (blue)
    texto_chat.tag_config('usuario', foreground='blue')
    #Cria um estilo (tag) chamado 'assistente' no chat e o define com a cor do texto verde (green)
    texto_chat.tag_config('assistente', foreground='green')

    #Insere a mensagem de boas-vindas usando a tag 'assistente' (texto em verde), antes de desabilitar o chat novamente
    texto_chat.config(state='normal')
    texto_chat.insert(tk.END, f"Assistente: Olá, {nome_usuario}! \n", 'assistente')
    texto_chat.insert(tk.END, f"Seu e-mail: {email_usuario}\n\n", 'assistente')
    texto_chat.insert(tk.END, "Por favor, selecione uma das opções clicando nos botões abaixo:\n\n", 'assistente')
    texto_chat.config(state='disabled')

    #Cria um segundo Frame na parte inferior da janela, exclusiva para os botões de ação para o usuario interagir
    frame_botoes = tk.Frame(root)
    #Posiciona o Frame na parte inferior usando 10px de margem e preenchendo toda a largura da janela (fill=tk.X)
    frame_botoes.pack(padx=10, pady=10, fill=tk.X)

    #Define a lista de perguntas que ficaram nos botões, cada uma com sua numeração respectiva
    botoes = [
        ("Quantas horas preciso cumprir?", "1"),
        ("Documentos necessários para ingressar no estágio", "2"),
        ("Informações necessárias para assinar o estágio", "3"),
        ("Como funciona o estágio?", "4"),
        ("Sair", "0")
    ]

    #Inicia o loop para criar cada botão
    for texto, valor in botoes:
        #Cria o botão 
        # ->'text=texto': define o texto do botão (ex 'Quantas horas....'). 
        # -> 'command =...' : define que quando for clicado, a função 'enviar' sera chamada com o valor da opção selecionada pelo usuario. 
        # -> 'font=('Arial',11,'bold'): Torna o texto do botão em negrito usando a fonte Arial 11. 
        # -> 'relief=tk.RAISED' : Consede o efeito visual 3D de botão 'elevado'. 
        # -> 'padx=5,pady=8' : Adiciona padding (espaço interno) no eixo horizontal e vertical, tornando o botão maior. 
        # -> 'bg=#e0e0e0' : Define a cor do fundo do botão como cinza um pouco mais escuro, deixando ele destacado 
        botao = tk.Button(frame_botoes, text=texto, command=lambda v=valor: enviar(v),
                          font=('Arial', 11, 'bold'), relief=tk.RAISED, padx=5, pady=8, bg='#e0e0e0')
        #Posiciona cadabotão dentro do 'frame_botoes', fazendo com que seja preenchido toda a largura (fill=tk.X) e adiciona 4px de espaçamento vertical entre os botões (pady=4)
        botao.pack(fill=tk.X, pady=4)
    #Da inicio ao loop principal do 'tkinter', a interface se torna visivel e comece a responder a eventos (clicar nos botões ou fechar a janela são eventos), o programa para aqui ate que a janela seja fechada
    root.mainloop()

#Garante que a função 'iniciar_chat()' seja chamada só quando o script for executado diretamente, não quandofor importado como módulo
if __name__ == "__main__":
    iniciar_chat()
