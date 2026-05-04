# 🍔 Lanchonete Express - Sistema de Vendas e Pedidos
# Projeto completo com login integrado, categorias e salvamento de histórico

import os

# --- Banco de Dados Local ---
ARQUIVO_USUARIOS = 'usuarios.txt'

# Garante que o arquivo de usuários exista
if os.path.exists(ARQUIVO_USUARIOS) == False:
    open(ARQUIVO_USUARIOS, 'w', encoding='utf-8').close()

# --- Cores ANSI ---
RESET = '\033[0m'
VERDE = '\033[92m'
VERMELHO = '\033[91m'
AMARELO = '\033[93m'
AZUL = '\033[94m'
ROXO = '\033[95m'
CIANO = '\033[96m'
BRANCO = '\033[97m'

# --- Cabeçalho ---
print(f'{ROXO}╔════════════════════════════════════════╗{RESET}')
print(f'{ROXO}║{BRANCO}           LANCHONETE EXPRESS           {ROXO}║{RESET}')
print(f'{ROXO}╚════════════════════════════════════════╝{RESET}')
print(f'{CIANO}Seu pedido só entra com login existente.{RESET}\n')

acesso_liberado = False
usuario_logado = ''

# --- Validação de Acesso ---
print(f'{AZUL}╔════════════════════════════════════╗{RESET}')
print(f'{AZUL}║{BRANCO}              LOGIN                 {AZUL}║{RESET}')
print(f'{AZUL}╚════════════════════════════════════╝{RESET}\n')

for tentativa in range(1, 4):
    print(f'{CIANO}Tentativa {tentativa} de 3{RESET}')
    usuario = input(f'{BRANCO}Usuário: {RESET}').strip().lower()
    senha = input(f'{BRANCO}Senha: {RESET}').strip()

    with open(ARQUIVO_USUARIOS, 'r', encoding='utf-8') as arquivo:
        for linha in arquivo:
            linha = linha.strip()
            if ';' in linha:
                usuario_salvo, senha_salva = linha.split(';', 1)
                if usuario == usuario_salvo and senha == senha_salva:
                    acesso_liberado = True
                    usuario_logado = usuario
                    break

    if acesso_liberado == True:
        break
    else:
        print(f'\n{VERMELHO}Usuário ou senha incorretos.{RESET}')
        if tentativa < 3:
            print(f'{AMARELO}Tente novamente.\n{RESET}')
        else:
            print(f'{VERMELHO}Sem acesso ao pedido.\n{RESET}')

# --- Início do Pedido ---
if acesso_liberado == False:
    print(f'{VERMELHO}Pedido cancelado por falta de login.{RESET}')
else:
    # Cria arquivo de histórico específico para o usuário logado
    arquivo_pedidos = 'pedidos_{}.txt'.format(usuario_logado)
    if os.path.exists(arquivo_pedidos) == False:
        open(arquivo_pedidos, 'w', encoding='utf-8').close()

    total = 0.0
    quantidade_itens = 0
    resumo_pedido = ''

    print(f'{VERDE}Bem-vindo, {usuario_logado}! Vamos montar seu pedido.{RESET}\n')
    print(f'{AMARELO}Digite 0 na categoria para finalizar o pedido.{RESET}\n')

    for pedido in range(1, 1000):
        print(f'{AZUL}╭────────────────────────────────────────╮{RESET}')
        print(f'{AZUL}│{BRANCO} Pedido {pedido}{AZUL:^27}│{RESET}')
        print(f'{AZUL}╰────────────────────────────────────────╯{RESET}\n')

        print(f'{CIANO}1 - Marmitas{RESET}')
        print(f'{CIANO}2 - Geladinhos{RESET}')
        print(f'{CIANO}3 - Sucos{RESET}')
        print(f'{CIANO}0 - Finalizar pedido{RESET}\n')

        categoria = input(f'{BRANCO}Escolha a categoria: {RESET}').strip()

        if categoria == '0':
            break

        item_valido = True
        nome_item = ''
        preco_item = 0.0

        if categoria == '1':
            print(f'\n{ROXO}--- MARMITAS ---{RESET}')
            print(f'{CIANO}1 - Frango Grelhado com Legumes .... R$ 25,50{RESET}')
            print(f'{CIANO}2 - Carne Moída com Purê ........... R$ 22,00{RESET}')
            print(f'{CIANO}3 - Vegetariana com Arroz Integral . R$ 23,80{RESET}\n')

            escolha = input(f'{BRANCO}Escolha a marmita: {RESET}').strip()
            if escolha == '1':
                nome_item = 'Frango Grelhado com Legumes'; preco_item = 25.50
            elif escolha == '2':
                nome_item = 'Carne Moída com Purê'; preco_item = 22.00
            elif escolha == '3':
                nome_item = 'Vegetariana com Arroz Integral'; preco_item = 23.80
            else:
                item_valido = False

        elif categoria == '2':
            print(f'\n{ROXO}--- GELADINHOS ---{RESET}')
            print(f'{CIANO}1 - Morango com Leite Condensado ..... R$ 3,50{RESET}')
            print(f'{CIANO}2 - Maracujá Cremoso ................. R$ 3,00{RESET}')
            print(f'{CIANO}3 - Coco Queimado .................... R$ 4,00{RESET}\n')

            escolha = input(f'{BRANCO}Escolha o geladinho: {RESET}').strip()
            if escolha == '1':
                nome_item = 'Morango com Leite Condensado'; preco_item = 3.50
            elif escolha == '2':
                nome_item = 'Maracujá Cremoso'; preco_item = 3.00
            elif escolha == '3':
                nome_item = 'Coco Queimado'; preco_item = 4.00
            else:
                item_valido = False

        elif categoria == '3':
            print(f'\n{ROXO}--- SUCOS ---{RESET}')
            print(f'{CIANO}1 - Laranja Natural (300ml) ..... R$ 6,00{RESET}')
            print(f'{CIANO}2 - Abacaxi com Hortelã ......... R$ 7,50{RESET}')
            print(f'{CIANO}3 - Limão Suíço ................. R$ 5,50{RESET}\n')

            escolha = input(f'{BRANCO}Escolha o suco: {RESET}').strip()
            if escolha == '1':
                nome_item = 'Laranja Natural (300ml)'; preco_item = 6.00
            elif escolha == '2':
                nome_item = 'Abacaxi com Hortelã'; preco_item = 7.50
            elif escolha == '3':
                nome_item = 'Limão Suíço'; preco_item = 5.50
            else:
                item_valido = False
        else:
            item_valido = False

        if item_valido == False:
            print(f'\n{VERMELHO}Opção inválida. Tente de novo.{RESET}\n')
            continue

        quantidade_txt = input(f'{BRANCO}Quantidade: {RESET}').strip()
        if quantidade_txt.isdigit() == False:
            print(f'\n{VERMELHO}Quantidade inválida.{RESET}\n'); continue
        
        quantidade = int(quantidade_txt)
        if quantidade <= 0:
            print(f'\n{VERMELHO}A quantidade precisa ser maior que zero.{RESET}\n'); continue

        subtotal = quantidade * preco_item
        total = total + subtotal
        quantidade_itens = quantidade_itens + quantidade
        resumo_pedido = resumo_pedido + '{}x {} - R$ {:.2f}\n'.format(quantidade, nome_item, subtotal)

        print(f'\n{VERDE}Item adicionado com sucesso!{RESET}')
        print(f'{AMARELO}Subtotal: R$ {subtotal:.2f}{RESET}')
        print(f'{AMARELO}Total atual: R$ {total:.2f}{RESET}\n')

    # --- Resumo e Pagamento ---
    print(f'\n{ROXO}╔════════════════════════════════════════╗{RESET}')
    print(f'{ROXO}║{BRANCO}              RESUMO FINAL              {ROXO}║{RESET}')
    print(f'{ROXO}╚════════════════════════════════════════╝{RESET}\n')

    if total == 0:
        print(f'{VERMELHO}Nenhum pedido foi feito.{RESET}')
    else:
        print(f'{CIANO}Cliente: {usuario_logado}{RESET}')
        print(f'{CIANO}Itens comprados: {quantidade_itens}{RESET}\n')
        print(resumo_pedido)
        print(f'{VERDE}Total do pedido: R$ {total:.2f}{RESET}\n')

        pagamento_aprovado = False
        metodo_pagamento = ''
        valor_registrado = 0.0

        print(f'{AMARELO}Formas de pagamento:{RESET}')
        print(f'{CIANO}1 - Dinheiro | 2 - Pix | 3 - Débito | 4 - Crédito | 5 - VA | 6 - VR{RESET}\n')

        for tentativa_pagamento in range(1, 4):
            print(f'{AZUL}Tentativa de pagamento {tentativa_pagamento} de 3{RESET}')
            metodo = input(f'{BRANCO}Escolha a forma de pagamento: {RESET}').strip()

            if metodo in ['1', '2', '3', '4', '5', '6']:
                opcoes = {'1': 'Dinheiro', '2': 'Pix', '3': 'Cartão de Débito', '4': 'Cartão de Crédito', '5': 'VA', '6': 'VR'}
                metodo_pagamento = opcoes[metodo]
                
                valor_txt = input(f'{BRANCO}Valor/Saldo disponível (use vírgula): {RESET}').strip().replace(',', '.')
                if valor_txt.replace('.', '', 1).isdigit():
                    valor_registrado = float(valor_txt)
                    if valor_registrado >= total:
                        pagamento_aprovado = True; break
                    else:
                        print(f'{VERMELHO}Valor insuficiente. Faltam R$ {total - valor_registrado:.2f}{RESET}\n')
                else:
                    print(f'{VERMELHO}Valor inválido.{RESET}\n')
            else:
                print(f'{VERMELHO}Forma de pagamento inválida.{RESET}\n')

        if pagamento_aprovado:
            if metodo_pagamento in ['Dinheiro', 'Pix']:
                print(f'{VERDE}Pagamento aprovado! Troco: R$ {valor_registrado - total:.2f}{RESET}')
            else:
                print(f'{VERDE}Pagamento aprovado por {metodo_pagamento}!{RESET}')

            # Salva no histórico local
            resumo_salvar = resumo_pedido.strip().replace('\n', ' / ')
            with open(arquivo_pedidos, 'a', encoding='utf-8') as arquivo:
                arquivo.write('Cliente:{};Total:{:.2f};Pagamento:{};Itens:{}\n'.format(usuario_logado, total, metodo_pagamento, resumo_salvar))
            print(f'\n{VERDE}Pedido salvo no histórico do usuário!{RESET}')
        else:
            print(f'{VERMELHO}Pagamento não aprovado. Pedido cancelado.{RESET}')

print(f'\n{AZUL}Fim do pedido. Obrigado pela preferência!{RESET}')
