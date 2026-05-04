# 🍔 Lanchonete Express

Um sistema de vendas completo para terminal, com categorias de produtos, sistema de pagamento e integração com banco de dados local via TXT.

## 📝 Descrição
O sistema exige login para iniciar um pedido (integrado com o `usuarios.txt`). O cliente pode navegar por categorias (Marmitas, Geladinhos e Sucos), adicionar múltiplos itens ao carrinho, escolher entre 6 formas de pagamento e, ao finalizar, o pedido é salvo em um histórico exclusivo do usuário.

## 🎯 Objetivo
Desenvolver um projeto mais robusto que integre diferentes conceitos: login, cálculos matemáticos, laços de repetição infinitos (com parada controlada) e persistência de dados estruturados.

## 🚀 Como executar
1. Execute o arquivo:
   ```bash
   python lanchonete_express.py
   ```
2. **Nota:** Você precisa ter um usuário cadastrado no arquivo `usuarios.txt` (pode usar o Projeto 1 para isso).

## 🛠️ Tecnologias usadas
- **Python 3**
- **Integração de Arquivos** (Lê `usuarios.txt` e grava `pedidos_usuario.txt`)
- **Lógica de Carrinho** (Acumuladores e contadores)

## 💡 O que eu aprendi
Neste projeto, entendi como estruturar um sistema que parece "real", lidando com erros de entrada do usuário, calculando troco e organizando dados para que possam ser lidos por outros programas (como o sistema de histórico).
