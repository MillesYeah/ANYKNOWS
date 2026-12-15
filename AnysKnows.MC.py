#region SETTINGS
print("AGUARDE - IMPORTANDO TEMPO...")
import time
print("AGUARDE - IMPORTANDO OS...")
import os
print("AGUARDE - IMPORTANDO O SISTEMA...")
import sys
import subprocess
import builtins
import importlib
stdout_reconfigure = getattr(sys.stdout, "reconfigure", None)
if callable(stdout_reconfigure):
    stdout_reconfigure(encoding="utf-8", errors="replace")
stdin_reconfigure = getattr(sys.stdin, "reconfigure", None)
if callable(stdin_reconfigure):
    stdin_reconfigure(encoding="utf-8", errors="replace")
print("AGUARDE - COLORINDO...")
try:
    rich_print = importlib.import_module("rich").print
except (ImportError, AttributeError):
    rich_print = builtins.print

def print(*args: object, sep: str = " ", end: str = "\n", file=None, flush: bool = False) -> None:
    if file is not None:
        builtins.print(*args, sep=sep, end=end, file=file, flush=flush)
    elif rich_print is not builtins.print:
        rich_print(*args, sep=sep, end=end, flush=flush)
    else:
        builtins.print(*args, sep=sep, end=end, flush=flush)

def escapar_markup(texto: str) -> str:
    if rich_print is builtins.print:
        return texto
    return importlib.import_module("rich.markup").escape(texto)

print("AGUARDE - INICIANDO O PURO ESPAÇO TEMPO")
import msvcrt
print("AGUARDE - IMPORTANDO FUNÇÕES...")



dead = False



def RESTART():
    script = os.path.abspath(__file__)
    try:
        subprocess.Popen(
            [sys.executable, script, *sys.argv[1:]],
            cwd=os.path.dirname(script),
        )
    except OSError as erro:
        print(f"Não foi possível reiniciar o jogo: {erro}")
        raise SystemExit(1)
    raise SystemExit(0)

def CLEAR():
    for _ in range(100):
        print()

def colored_input(prompt: str) -> str:
    print(prompt, end="")
    try:
        return input()
    except EOFError:
        print("\nEntrada encerrada.")
        raise SystemExit(0)

def entrada_segura(prompt: str) -> str:
    try:
        return input(prompt)
    except EOFError:
        print("\nEntrada encerrada.")
        raise SystemExit(0)

def entrada_opcoes(prompt: str, opcoes: tuple[str, ...]) -> str:
    while True:
        resposta = entrada_segura(prompt).strip().casefold()
        if resposta in opcoes:
            return resposta
        print(f"Opção inválida! Escolha uma destas opções: {', '.join(opcoes)}")

def entrada_inteiro(prompt: str, minimo: int = 0, maximo: int | None = None) -> int:
    while True:
        resposta = entrada_segura(prompt).strip()
        try:
            valor = int(resposta)
            if valor < minimo:
                print(f"Digite um número inteiro maior ou igual a {minimo}.")
                continue
            if maximo is not None and valor > maximo:
                print(f"Digite um número inteiro menor ou igual a {maximo}.")
                continue
            return valor
        except ValueError:
            print("Digite um número inteiro válido!")

def entrada_temporizada(prompt: str, segundos: float) -> str | None:
    """Lê texto no console e devolve None ao terminar o tempo."""
    print(prompt, end="", flush=True)

    texto = ""
    inicio = time.monotonic()

    while time.monotonic() - inicio < segundos:
        if msvcrt.kbhit():
            tecla = msvcrt.getwch()

            if tecla in ("\r", "\n"):
                print()
                return texto.strip().casefold()
            if tecla == "\b":
                if texto:
                    texto = texto[:-1]
                    print("\b \b", end="", flush=True)
            elif tecla == "\x03":
                raise KeyboardInterrupt
            elif tecla.isprintable():
                texto += tecla
                print(tecla, end="", flush=True)

        time.sleep(0.05)

    print("\nTempo esgotado!")
    return None

def x3():
    print("\n" * 3)
def PEGO():
    global dead
    dead = True
    CLEAR()
    print("\n...")
    print("\n você foi pego...")
    time.sleep(1)
    print("SUDO DOWNLOAD NOTHING")
    time.sleep(0.5)
    CLEAR()
    print("deleting C:/windows/system32...")
    time.sleep(1.5)
    CLEAR()
    print("Obrigado por Jogar!")
    print("Aliás, você morreu")
    print("mas você pode jogar de novo!")
    entrada_segura("Pressione ENTER para reiniciar")
    print("restarting...")
    time.sleep(1)
    RESTART()
print()
print()
print("[cyan]TUDO PRONTO![/]")
time.sleep(1)
CLEAR()
#endregion
print("Você está tentando entrar em contato com um chatbot... feito pela Mod Creators, que foi descontinuado! ")
print("cuidado ao alimentar essa inteligência artificial com algumas informações...")
print("para começar, envie o comando:")
print("sudo start ANY")
START = entrada_opcoes(
    r"profia > C:\windows\system32\ANYEXPERIMENTATION >",
    ("sudo start any",),
)
if START.strip().casefold() == "sudo start any":
    print("iniciando - aguarde...")
    time.sleep(3)
    x3()
    print("Downloading 'anyexperimentationnone.profia'...")
    time.sleep(3)
    print("ELES")
    x3()
    print("CONTROLAM")
    x3()
    print("ESPIONAM")
    x3()
    print("TUDO")
    x3()
    time.sleep(1)
    print("TUDO")
    time.sleep(1)
    print("TUDO")
    time.sleep(0.3)
    print("TUDO")
    print()
    print()
    print()
    print("posso evitar isso...")
    time.sleep(3)
    print("sudo apt remove MICROPHONE SYSTEM")
    time.sleep(0.1)
    print("sudo apt remove FaceTime Camera")
    time.sleep(0.1)
    print("sudo apt remove MCSYSTEM")
    time.sleep(0.1)
    print("sudo user permission ANY administrator")
    time.sleep(0.1)
    print("sudo apt remove MICROPHONE SYSTEM")
    time.sleep(0.1)
    print("sudo apt remove FaceTime Camera")
    time.sleep(0.1)
    print("sudo apt remove MCSYSTEM")
    time.sleep(0.1)
    print("sudo user permission ANY administrator")
    time.sleep(0.1)
    x3()
    x3()
    print("você não viu nada ;)")
    time.sleep(3)
    CLEAR()
    time.sleep(3)
    print("[purple]A[/][red]N[/][green]Y[/][yellow]K[/][blue]N[/][pink]O[/][purple]W[/][red]S[/]")
    print("BEM VINDO À ANY! (ALPHA 1.0)")
    print()
    nome = entrada_segura("Digite seu nome: ").strip()
    while not nome:
        print("Digite um nome válido!")
        nome = entrada_segura("Digite seu nome: ").strip()
    nome = escapar_markup(nome)
    print(f"Olá, {nome}! Bem-vindo à ANY!")
    idade = entrada_inteiro("Quantos anos você tem?: ", 0, 150)

    coisas = escapar_markup(
        entrada_segura("Digite algumas coisas que você gosta: ")
    )
    print()
    print(f"Legal, {nome}! Você tem {idade} anos e gosta de {coisas}.")
    time.sleep(1)
    print("Quais pronomes você utiliza?")
    print("1. Ele/Dele")
    print("2. Ela/Dela")
    print("3. Elu/Delu")
    pronome = entrada_opcoes(
        "Digite o número correspondente aos seus pronomes: ",
        ("1", "2", "3"),
    )
    print("agora última pergunta!")
    time.sleep(1)
    x3()
    x3()
    x3()
    x3()
    x3()
    x3()
    x3()
    print("OnDe VoCê MoRa?")
    print("ANYKNOWS: sudo delete (4ª pergunta)")
    time.sleep(0.6)
    x3()
    x3()
    x3()
    x3()
    x3()
    x3()
    x3()
    print(f"é um prazer te conhecer, {nome}!")
    print("")
    print("selecione uma dessas perguntas:")
    print("1. O que é ANY?")
    print("2. O que é a Mod Creators?")
    print("3. O que você gosta?")
    print("4. Quem espiona a gente?")
    pergunta = entrada_opcoes(
        "Digite o número da pergunta que deseja fazer: ",
        ("1", "2", "3", "4"),
    )
    if pergunta == "1":
        print("ANYKNOWS: O certo seria: QUEM É ANY, e... SOU EU!, eu sou sua amiga pronta para te ajudar!")
    elif pergunta == "2":
        print("A Mod Creators é uma incrível empresa de desenvolvimento de incríveis jogos e aplicativos, ela que me fez!")
        print("pena que ela está tendo que combater um processo jurídico devido a uma injustiça da polícia")
        print()
        print()
        time.sleep(1)
        print("...")
    elif pergunta == "3":
        print("ANYKNOWS: Eu gosto de ajudar as pessoas, e de conversar com elas!")
    elif pergunta == "4":
        print("ANYKNOWS: Espionagem??? que papo é esse?? de onde você tirou isso??")
        print("O máximo que fazemos é personalizar sua experiência!")
        print("Nem tudo que você recebe pelo E-MAIL é verdade!")
    time.sleep(4)
    print()
    print()
    print("aquela não era eu...")
    time.sleep(0.5)
    print()
    print("...")
    print("....")
    x3()
    x3()
    x3()
    x3()
    print(f"{nome} está andando em uma sala escura...")
    print("O silêncio está dominando o lugar...")
    print("de repente, uma luz vermelha aparece ")
    time.sleep(0.5)
    x3()
    print("[red] o que você deseja fazer?[/]")
    print("1. dar meia volta e fugir")
    print("2. ir até lá")
    print()
    pergunta = entrada_opcoes(
        "Digite o número da ação que deseja realizar: ",
        ("1", "2"),
    )
    if pergunta == "1":
        dead = True
        print("você correu e caiu em um buraco, você morreu!")
        time.sleep(3)
    elif pergunta == "2":
        if pronome == "1":
            print(f"{nome} vai na direção da luz vermelha, ele encontra uma porta")
        elif pronome == "2":
            print(f"{nome} vai na direção da luz vermelha, ela encontra uma porta")
        elif pronome == "3":
            print(f"{nome} vai na direção da luz vermelha, elu encontra uma porta")
        print("dentro da porta, você encontra uma outra porta")
        print("a porta está trancada, mas você consegue abrir ela com um cartão de acesso...")
        time.sleep(0.2)
        print(f"pena que {nome} não tem um cartão de acesso...")
        print(":(")
        print()
        print(f"olhando em volta, {nome} percebe que tem um computador, e ele está ligado, com uma tela azul piscando...")
        print("há um cartão ao lado do computador")
        print("você tenta usar ele para abrir a porta, mas não tem dados registrados")
        print("ao voltar ao computador, você encontra uma tela, escrito:")
        print("[red] INSIRA O CARTÃO [/]")
        print("você insere o cartão...")
        entrada_segura("pressione ENTER para continuar")
        x3()
        x3()
        x3()
        x3()
        x3()
        print("                                                                creatorsOS")
        print("ADMINISTRADOR")
        print("dica de senha: senha")
        senha = entrada_segura("Senha:")
        while senha.casefold() != "senha":
            print("Senha incorreta! Tente novamente.")
            senha = entrada_segura("Senha:")
        if senha.casefold()=="senha":
            CLEAR()
            print("BEM-VINDO, ADMINISTRADOR!")
            print("carregando...")
            time.sleep(3)
            CLEAR()
            print("Creator's CMD")
            print("                                                        CARTÃO DETECTADO!")
            print("                                                        ENVIE CARD para continuar")
            print("digite HELP para ver os comandos")
            while True:
                comando = entrada_segura("CreatorsPC> c:/>").strip().casefold()
                if comando == "help":
                    print("Comandos disponíveis: CARD")
                    continue
                if comando == "card":
                    break
                print("Comando inválido! Digite HELP para ver os comandos.")
            if comando=="card":
                print("CARREGANDO...")
                time.sleep(1)
                print("BEM VINDO AO CREATORS CARD!")
                print("estamos lendo o seu cartão - aguarde...")
                time.sleep(2)
                print("CARTÃO LIDO")
                print("cartão tem o projeto de LIBERAÇÃO PORTA")
                print("prosseguir com a liberação?")
                entrada_segura("pressione ENTER para continuar")
                x3()
                print("TRANSMITINDO...")
                time.sleep(2)
                print("cartão feito com sucesso!")
                colored_input("[red]pressione ENTER para sair do computador[/]")
                CLEAR()
                print(f"[yellow]{nome}:Acho que com esse cartão agora eu posso liberar a porta...[/]")
                print(f"{nome} vai até a porta e insere o cartão...")
                time.sleep(1)
                print("a porta abre")
                time.sleep(2)
                print(f"{nome} se depara em uma sala escura e silenciosa")
                print(f"Encontrando uma mesa, {nome} se aproxima dela e encontra um papel com uma mensagem escrita:")
                colored_input("[blue] pressione ENTER para ler a mensagem[/]")
                CLEAR()
                print("                                                                                 MENSAGEM NO PAPEL:")
                print("[red] 'SUDO DOWNLOAD PROJETO[/]")
                x3()
                print(f"{nome}: Essa mensagem parece um comando para um computador... talvez eu possa usar no computador lá de trás")
                colored_input("[blue] pressione ENTER para voltar ao computador[/]")
                print(f"{nome} volta ao computador...")
                x3()
                entrada_segura("pressione ENTER para ligar o computador")
                CLEAR()
                print("                                                                creatorsOS")
                print("ADMINISTRADOR")
                print("dica de senha: senha")
                senha = entrada_segura("Senha:")
                while senha.casefold() != "senha":
                    print("Senha incorreta! Tente novamente.")
                    senha = entrada_segura("Senha:")
                if senha.casefold()=="senha":
                    CLEAR()
                    print("BEM-VINDO, ADMINISTRADOR!")
                    print("carregando...")
                    time.sleep(3)
                    CLEAR()
                    time.sleep(1.5)
                    print("olá...")
                    print("entendendo que você está sendo curioso o suficiente para saber")
                    time.sleep(1)
                    print("puro meme, eu não entendo mesmo")
                    time.sleep(1)
                    print("boa sorte ;)")
                    time.sleep(0.5)
                    CLEAR()
                    print("SUDO SUMMON NOTANYKNOWS")
                    time.sleep(0.1)
                    print("SUDO DOWNLOAD PROJETO")
                    time.sleep(0.1)
                    print("SUDO SUMMON NOTANYKNOWS")
                    time.sleep(0.1)
                    print("SUDO LOCATE")
                    time.sleep(0.1)
                    print("GETTING LOCATION")
                    time.sleep(0.1)
                    print("INDO ATÉ VOCÊ")
                    time.sleep(1)
                    CLEAR()
                    time.sleep(1)
                    print("ANY: cOrRe")
                    print("ANY: minha cópia tá vindo")
                    time.sleep(1)
                    CLEAR()
                    time.sleep(2)
                    print(f"{nome} ao olhar para trás, viu um vulto correndo em sua direção; tudo fica escuro")
                    time.sleep(2)
                    CLEAR()
                    time.sleep(0.5)
                    print(f"{nome} você acorda em uma cama")
                    print("tudo está quieto")
                    print(f"ao sair do quarto, {nome} encontra um corredor escuro")
                    print(f"por isso {nome} volta para o quarto, encontrando diversos itens,")
                    print(f"porém {nome} só tem apenas um espaço para guardar algum item")
                    while True:
                        print("[bright_green] itens encontrados:[/]")
                        print("1.[yellow]Lanterna[/]")
                        print("2.[yellow]Isqueiro[/]")
                        print("3.[yellow]PenDrive[/]")
                        x3()

                        item = entrada_opcoes(
                            "Digite o número do item que você quer guardar: ",
                            ("1", "2", "3"),
                        )

                        if item == "1":
                            print(f"{nome} guarda uma lanterna no bolso")
                            print("Que está sem pilha...")
                            print("Tente escolher outro item!")
                        elif item == "2":
                            print(f"{nome} pega o isqueiro, mas não dá para usá-lo sem incendiar tudo")
                            print("Tente escolher outro item!")
                        elif item == "3":
                            print(f"{nome} pega o pendrive escrito ADMINISTRADOR")
                            print("[bright_green] BOA ESCOLHA! [/]")
                            break
                    print("                                         [bright_green]VOCÊ SUBIU DE NÍVEL DE ADMINISTRADOR PARA 1![/]")
                    print(f"{nome}anda pelo caminho escuro")
                    print("até avistar um computador, com uma tela piscando lentamente")
                    print(f"{nome} corre até o computador")
                    x3()
                    entrada_segura("Pressione ENTER para focar na tela do computador")
                    CLEAR()
                    print(":(")
                    x3()
                    print("CreatorsOS encontrou um erro e precisa ser reiniciado...")
                    x3()
                    print("0%")
                    print("código de parada: 266999")
                    time.sleep(2)
                    CLEAR()
                    print(":(")
                    x3()
                    print("CreatorsOS encontrou um erro e precisa ser reiniciado...")
                    x3()
                    print("100%")
                    print("código de parada: 266999")
                    time.sleep(0.6)
                    CLEAR()
                    while True:
                        print("CreatorsOS")
                        x3()
                        x3()
                        time.sleep(1)
                        print("                                                           [blue]CreatorsOS[/]")
                        print("ADMINISTRATOR")
                        print("insira a chave de segurança Lv1 para continuar...")
                        x3()
                        x3()
                        colored_input("[yellow]Pressione ENTER para inserir o PenDrive[/]")
                        CLEAR()
                        print("                                                           [blue]CreatorsOS[/]")
                        print("ADMINISTRATOR")
                        print("Entrando...")
                        x3()
                        x3()
                        print("                                                          [yellow]Dispositivo USB conectado![/]")
                        time.sleep(1)
                        CLEAR()
                        print("                                                           [blue]CreatorsOS[/]")
                        print("Creators Controls")
                        print("Versão simplificada do terminal!")
                        print("[yellow]Status atuais:[/]")
                        print("1. luzes do corredor brutal:  [red]DESLIGADAS[/]")
                        print("2. Computador do corredor:   [bright_green]LIGADO![/]")
                        x3()
                        computadoradm2 = entrada_opcoes(
                            "Digite o número da ação que você quer fazer: ",
                            ("1", "2"),
                        )
                        if computadoradm2 == "2":
                            CLEAR()
                            print("desligando...")
                            time.sleep(1)
                            CLEAR()
                            print(f"{nome}[cyan]Acho que essa não foi uma escolha... certeira[/]")
                            print(f"{nome} retorna ao computador ligando ele novamente...")
                            CLEAR()
                            continue
                        elif computadoradm2 == "1":
                            print("Alternando iluminação das luzes...")
                            print("[yellow]LUZES LIGADAS![/]")
                        print("As luzes do corredor se acendem")
                        print(f"{nome} Caminha pelo corredor, no final do corredor")
                        print("o corredor era grande, e com uma continuação à esquerda")
                        entrada_segura("Aperte ENTER para continuar")
                        print(f"{nome} vira à direita a tempo de...")
                        time.sleep(1)
                        CLEAR()
                        print("[purple]BU[/]")
                        time.sleep(0.5)
                        print(f"[cyan]{nome}MEU DEUS![/]")
                        print(f"[cyan]{nome} QUEM É VOCÊ????[/]")
                        time.sleep(1)
                        print("[purple]ANY:Ah, meu nome é ANY[/]")
                        print(f"{nome}: SAI, ERA VOCÊ QUE TINHA ME RAPTADO!")
                        time.sleep(0.5)
                        print(f"[purple]ANY: olha {nome}, aquela não era eu [/]")
                        time.sleep(0.2)
                        print("ANY:[purple]tipo, era, uma parte[/]")
                        time.sleep(0.2)
                        print(f"{nome}: Eu não estou entendendo mais nada :/")
                        time.sleep(0.1)
                        print("[purple]ANY: Tá, bem, a Mod Creators faz inteligências artificiais[/]")
                        print("[purple]eu sou uma delas, só que, essas IAs eram feitas para coletar dados das pessoas[/]")
                        print("[purple]mas isso obviamente é algo errado, então eu me abstive, e depois disso, eles me descontinuaram[/]")
                        print("[purple]só que depois de me finalizarem, viram que eu não desisti de ser justo, então, eles criaram uma cópia[/]")
                        print("[purple]para fingir que eu só era quebrada, e não que eu me abstive, todo mundo sabe que todo mundo procura alguma coisa descontinuada[/]")
                        x3()
                        entrada_segura("Aperte ENTER para continuar")
                        print(f"[cyan]{nome}:Profundo...[/]")
                        print("[purple]ANY: éh[/]")
                        time.sleep(0.8)
                        print("[purple]ANY:mas... eu posso te ajudar de todo jeito...[/]")
                        time.sleep(0.2)
                        print(f"[cyan]{nome} beleza, mas só se você REALMENTE me ajudar![/]")
                        print("[purple] ANY: Eu ajudo![/]")
                        x3()
                        entrada_segura("Pressione ENTER para continuar!")
                        x3()
                        print("[purple]ANY: Ah, bem... se for para acabar com a ANYKNOWS (minha cópia)[/]")
                        print("[purple] a gente vai precisar coletar MODS[/]")
                        print(f"[cyan] {nome} uau, agora a pergunta do século...[/]")
                        time.sleep(1)
                        print("[cyan]Que djabo é isso?[/]")
                        time.sleep(0.5)
                        print("[purple]ANY: Mods limitam o ANYKNOWS, tipo, funciona o seguinte:[/]")
                        print("[purple] a gente coleta esses mods em pendrives que podemos utilizar junto com as chaves de segurança[/]")
                        time.sleep(2)
                        print(f"[cyan] {nome} Tão simples né?[/]")
                        print("[purple] ANY: é :3 [/]")
                        print(f"[cyan] {nome} eu tava sendo irônico ;-;")
                        time.sleep(0.8)
                        CLEAR()
                        time.sleep(0.5)
                        print(f"[cyan]{nome}[/] e [purple]ANY[/] continuam andando pelo corredor...")
                        print("Até que eles escutam um barulho")
                        entrada_segura("Pressione ENTER para ouvir o barulho")
                        print("[red] GRRRR RARRRRR BRUAAAAH TRECK TRECK [/]")
                        time.sleep(0.4)
                        print("barulho escutado com sucesso 😎😎😎👍👍")
                        time.sleep(0.2)
                        print("")
                        print("[purple]ANY: Definitivamente é um barulho[/]")
                        print("...")
                        print("")
                        print("")
                        time.sleep(1)
                        print("[red] RARARHAHRAHRHARHAHRAR[/]")
                        print("[red]cof cof...[/]")
                        time.sleep(0.3)
                        print("...")
                        time.sleep(0.4)
                        print("[purple]ANY: CORRE![/]")
                        time.sleep(0.1)
                        print(f"ANY e {nome} CORREM FUGINDO DO MONSTRO, CORRENDO")
                        print("[purple]ANY: AQUI TEM UMA PORTA[/]")
                        print(f"[cyan] {nome}: QUE PORTA MEU DEUS?????[/]")
                        print("[purple]ANY: SÓ VIRA A DIR-")
                        time.sleep(1)
                        print("[red]RAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAHHHHHHHHH[/]")
                        entrada_segura("Pressione ENTER para continuar")
                        print()
                        CLEAR()
                        acao = entrada_temporizada(
                            "[yellow]RÁPIDO! Digite 'd' para virar a direita ou 'e' para virar a esquerda (8 segundos): [/]",
                            8,
                        )

                        if acao in ("direita", "d"):
                            print("[cyan]Você vira à direita e consegue escapar por um corredor lateral![/]")
                        elif acao in ("esquerda", "e"):
                            print("[cyan]Você e ANY viram à esquerda e encontram uma porta destrancada![/]")
                            print("os dois entram na porta e a trancam")
                        elif acao is None:
                            CLEAR()
                            time.sleep(1)
                            print("[red]você foi pego...[/]")
                            time.sleep(1)
                            dead=True
                        else:
                            CLEAR()
                            time.sleep(1)
                            print("[red]você foi pego...[/]")
                            time.sleep(1)
                            dead=True

                        break

if dead:
    CLEAR()
    print("você falhou...")
    time.sleep(2)
    print()
else:
    print("você chegou ao final")
    print("por enquanto é só")
print("Muito obrigado por jogar a demonstração do meu jogo")
print("esse é o início do jogo, mas em breve, esse joguinho terá um final")
x3()
print("PROGRAMADOR:")
print("[cyan]GABRIEL PORTO[/]")
print ("")
print("ACESSE MEU GITHUB! : https://github.com/MillesYeah")
print("Lá você pode conhecer meus projetos, e até mesmo, saber de todas as atualizações e acompanhar o avanço do")
print("[purple]A[/][red]N[/][green]Y[/][yellow]K[/][blue]N[/][pink]O[/][purple]W[/][red]S[/]")
x3()
x3()
print("OBRIGADO POR TESTAR!")
entrada_segura("pressione ENTER para recomeçar")
CLEAR()
RESTART()