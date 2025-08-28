## Projeto de Criptografia

Este repositório contém um exemplo simples de implementação de algoritmos de
criptografia simétrica e assimétrica **sem** o uso de bibliotecas externas.
O objetivo é demonstrar os conceitos de cifragem e decifragem para fins
educacionais, de forma que o código possa ser executado em ambientes
restritivos (como este), onde não é possível instalar pacotes adicionais.

### Descrição

O arquivo principal [`crypto_algorithms.py`](crypto_algorithms.py) define:

1. **Cifra simétrica (XOR repetitivo)**: uma função que faz a operação
   bit a bit (XOR) entre cada byte do texto e um byte correspondente da
   chave. A chave é repetida ao longo do texto. Há funções para cifrar e
   decifrar.
2. **Cifra assimétrica (RSA simplificado)**: geração de chaves RSA a
   partir de dois números primos aleatórios, cifragem e decifragem de
   inteiros usando exponenciação modular, além de conversão entre
   strings e inteiros. O tamanho das chaves foi reduzido (64 bits) para
   agilizar a demonstração; para aplicações reais utilize chaves a
   partir de 2048 bits.

### Execução

Para executar o script e testar a cifragem, certifique‑se de ter o
Python 3 instalado e rode no terminal:

```bash
python crypto_algorithms.py
```

O programa solicitará um texto a ser cifrado e uma chave simétrica. Em
seguida apresentará o resultado da cifragem/decifragem simétrica e
gerará chaves RSA para cifrar e decifrar o mesmo texto.