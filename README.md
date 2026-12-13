# Projeto Hydra — Simulação Educacional de Ransomware e Keylogger

Laboratório prático desenvolvido em ambiente controlado para compreender o funcionamento interno de dois tipos comuns de malware (**Ransomware** e **Keylogger**) e analisar estratégias de defesa e mitigação, com fins estritamente educacionais.

> **Aviso Legal:** Todos os testes e scripts deste repositório foram executados exclusivamente em ambiente local isolado (Kali Linux via WSL2 e ambiente de teste Windows) para fins de estudo em cibersegurança.

---

## Estrutura do Repositório

* **`criptografar.py`**: Gera uma chave simétrica (`Fernet` — AES-128 + HMAC-SHA256), criptografa os arquivos de teste em `arquivos_alvo/` e gera a nota de resgate simulada (`LEIA_ME_RESGATE.txt`).
* **`descriptografar.py`**: Carrega a chave gerada (`chave.key`), valida a integridade e restaura os arquivos originais.
* **`keylogger.py`**: Captura eventos de teclado em tempo real utilizando a biblioteca `pynput` e grava em `log.txt` até que a tecla `ESC` seja pressionada.
* **`enviar_email.py`**: Lê o conteúdo de `log.txt` e realiza a exfiltração simulada via protocolo SMTP (`smtplib`) para um servidor receptor local (`aiosmtpd`).
* **`.gitignore`**: Impede o versionamento acidental de artefatos sensíveis (`chave.key` e `log.txt`).

---

## O Que Foi Feito no Laboratório

### 1. Simulação de Ransomware (Kali Linux)
* Foi criado um diretório isolado (`arquivos_alvo/`) contendo um arquivo de texto fictício (`relatorio.txt`) para os testes.
* Com o script `criptografar.py` e a biblioteca `cryptography` (`Fernet`), foi gerada uma chave simétrica (`chave.key`), o conteúdo do arquivo de teste foi criptografado e foi criada a mensagem de resgate simulada (`LEIA_ME_RESGATE.txt`).
* Em seguida, foi executado o script `descriptografar.py`, que leu a chave simétrica gerada e restaurou o conteúdo original do arquivo sem perdas.

### 2. Simulação de Keylogger e Exfiltração SMTP (Windows + Kali Linux)
* No Kali Linux, foi iniciado um servidor SMTP local de depuração (`aiosmtpd`) na porta `1025` para atuar como receptor remoto simulado, sem tráfego externo pela internet.
* No ambiente de teste Windows, foi executado o script `keylogger.py` (`pynput`), que capturou as teclas digitadas em um arquivo local (`log.txt`) até o pressionamento da tecla `ESC`.
* Por fim, foi executado o script `enviar_email.py` (`smtplib`), que leu o `log.txt` e transmitiu os dados capturados para o servidor SMTP em escuta no Kali Linux.

---

## Evidências dos Testes

### Simulação de Ransomware (Criptografia e Restauração)
![Teste Ransomware](imagens/ramsomware.png)

### Captura de Teclas e Envio (Windows)
![Teste Keylogger Windows](imagens/keylogger2.png)

### Recepção do Log via Servidor SMTP Local (Kali Linux)
![Recepção SMTP Kali](imagens/keylogger1.png)

---

## Medidas de Defesa e Mitigação

* **Contra Ransomware:**
  * **Backups imutáveis e offline (Regra 3-2-1):** Manter cópias desconectadas da rede ou com bloqueio contra alteração (*Object Lock*) para restaurar dados sem pagar resgate.
  * **EDR e monitoramento comportamental:** Detectar e bloquear processos desconhecidos que tentam ler e sobrescrever múltiplos arquivos em sequência rápida.
  * **Princípio do Menor Privilégio:** Restringir permissões de escrita em pastas sensíveis e compartilhamentos de rede apenas aos usuários necessários.
  * **Gestão segura de chaves:** Em cenários reais, nunca armazenar chaves simétricas em texto claro no disco e manter sistemas atualizados contra falhas de escalonamento de privilégio.

* **Contra Keyloggers e Exfiltração:**
  * **Antivírus / EDR com inspeção de hooks:** Bloquear aplicações não assinadas que tentam registrar *hooks* globais de teclado no sistema operacional.
  * **Firewall e filtragem de saída (Egress Filtering):** Bloquear conexões SMTP diretas (portas `25`, `465`, `587` ou portas altas incomuns como `1025`) originadas de estações de trabalho comuns.
  * **Autenticação Multifator (MFA) e Gerenciadores de Senha:** Usar preenchimento automático (que evita a digitação tecla a tecla) e MFA resistente a phishing (chaves FIDO2/Passkeys) para invalidar credenciais mesmo se capturadas.
  * **Conscientização e higiene digital:** Evitar executar scripts, anexos ou binários de fontes não confiáveis.
