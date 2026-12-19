# Python Cybersecurity Lab

**Laboratório educacional de Segurança Cibernética utilizando Python.**

## Sobre o projeto

Este repositório reúne experimentos práticos desenvolvidos durante meus estudos de Segurança da Informação e Cibersegurança.

O objetivo é compreender conceitos relacionados ao funcionamento de ameaças digitais, criptografia, monitoramento de eventos, comunicação de rede e mecanismos de defesa.

Todos os experimentos são destinados a fins educacionais e devem ser executados em ambientes controlados, com autorização.

## Objetivos

- Compreender conceitos de criptografia simétrica.
- Estudar manipulação e recuperação de arquivos.
- Conhecer mecanismos de monitoramento de eventos.
- Compreender comunicação SMTP em Python.
- Estudar comportamentos associados a malwares.
- Identificar mecanismos de prevenção e defesa.
- Desenvolver boas práticas de segurança da informação.

## Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Desenvolvimento dos experimentos |
| Cryptography | Criptografia Fernet |
| Pynput | Estudo de eventos de teclado |
| SMTP | Comunicação por e-mail |
| Git | Controle de versão |
| GitHub | Documentação e hospedagem |

## Organização do projeto

### 01 - Criptografia

Estudo de criptografia simétrica utilizando a biblioteca Cryptography.

Conteúdos:
- Geração e gerenciamento de chaves.
- Criptografia e descriptografia.
- Integridade e validação dos dados.
- Tratamento de exceções.
- Recuperação de arquivos.

### 02 - Monitoramento de eventos

Estudo dos eventos de teclado utilizando Pynput.

Conteúdos:
- Eventos de pressionamento de teclas.
- Listeners.
- Teclas especiais.
- Monitoramento autorizado.
- Riscos associados a keyloggers.

Os experimentos não devem realizar captura indiscriminada de informações privadas.

### 03 - Comunicação por e-mail

Estudo da comunicação SMTP utilizando Python.

Conteúdos:
- Protocolo SMTP.
- Autenticação.
- Envio de mensagens.
- MIMEText.
- Segurança de credenciais.

### 04 - Medidas defensivas

Documentação de mecanismos de prevenção e proteção.

Conteúdos:
- Antivírus e EDR.
- Firewall.
- Sandboxing.
- Conscientização do usuário.
- Backup e recuperação.
- Autenticação multifator.

## Instalação

Clone o repositório:

```bash
git clone https://github.com/SEU-USUARIO/python-cybersecurity-lab.git
```

Entre no diretório:

```bash
cd python-cybersecurity-lab
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Ambiente de testes

Os experimentos devem ser executados em ambientes controlados, preferencialmente máquinas virtuais, utilizando arquivos descartáveis e dados fictícios.

## Segurança

- Não utilizar os experimentos em sistemas de terceiros sem autorização.
- Não armazenar senhas ou chaves privadas no repositório.
- Não publicar informações pessoais.
- Não executar amostras maliciosas fora de ambientes isolados.
- Preservar cópias de segurança dos arquivos utilizados.

## Aprendizados

Este projeto faz parte do meu processo de aprendizado em programação, sistemas operacionais e segurança cibernética.

A proposta é documentar a evolução técnica, os problemas encontrados, as soluções desenvolvidas e os conhecimentos adquiridos em cada experimento.

## Licença

Este projeto está disponibilizado para fins educacionais, sob licença MIT, respeitando as limitações de uso e segurança descritas neste documento.

