# Brute Force Security Lab

Projeto educacional para o desafio de segurança da informação da DIO. Estudo de Kali Linux, Medusa e riscos de autenticação em FTP, DVWA e SMB, com análise defensiva offline de eventos sintéticos.

## Escopo e objetivos

Esta entrega utiliza a modalidade adaptada do desafio. Não foram executados ataques, tentativas de senha, enumeração remota ou máquinas virtuais. O código analisa registros fictícios; não realiza autenticação, não abre conexões e não comprova acessos reais. O objetivo é compreender padrões de falhas, distinguir força bruta de password spraying e propor controles defensivos.

## Ambiente de referência (planejado, não executado)

VirtualBox com duas VMs: Kali Linux (estação de auditoria) e Metasploitable 2 (alvo intencionalmente vulnerável, com DVWA). Uma rede host-only permite comunicação entre VMs e host, sem acesso externo por padrão; rede interna é uma modalidade distinta, que isola também do host. Evitar modo bridge e adaptadores adicionais conectados à internet durante exercícios. Usar snapshots, dados fictícios e autorização explícita. Medusa é uma ferramenta de auditoria de autenticação; seu uso real não faz parte desta implementação.

## Cenários estudados

| Serviço | Conceito | Evidência sintética | Defesa |
|---|---|---|---|
| FTP | Muitas tentativas contra uma conta | 4 falhas na mesma conta | Desativar FTP desnecessário, preferir SFTP, limitar tentativas |
| DVWA | Tentativas repetidas em formulário web | 4 falhas na mesma conta | Limitação de taxa, MFA quando aplicável, monitoramento |
| SMB | Password spraying: poucas tentativas por conta, distribuídas entre contas | 4 contas distintas com falha | Restringir SMB, monitorar falhas distribuídas, senhas únicas |

A enumeração de usuários é a identificação de contas existentes; respostas distintas podem revelar sua existência. O conjunto sintético já contém identificadores fictícios e não realiza enumeração. Wordlists são conjuntos de candidatos usados em auditorias; não são necessárias para a análise offline e não são fornecidas como listas de ataque.

## Execução

Requisito: Python 3.10 ou superior. Não há dependências externas. Abra o terminal na raiz do repositório:

```bash
python laboratorio.py
python -m unittest discover -s tests -v
```

O relatório deve apresentar 13 eventos, 12 falhas, dois alertas de repetição (FTP e DVWA), um alerta de dispersão (SMB) e um sucesso sintético. O sucesso é um dado de entrada fictício, não uma validação de credenciais.

## Arquivos

- `laboratorio.py`: analisador defensivo.
- `dados/eventos.json`: registros fictícios.
- `tests/test_laboratorio.py`: testes automatizados.
- `evidencias/`: saídas reais da execução local.
- `docs/estudo.md`: metodologia, limitações e mitigação.

## Reflexão

Senhas previsíveis e ausência de controles de autenticação aumentam o risco. Limites por conta ajudam contra força bruta, mas devem ser combinados com monitoramento por origem e múltiplas contas. Alertas não provam invasão: erros legítimos podem produzir padrões semelhantes. Em produção, correlacionar horários, origens, contexto e registros de sucesso; evitar bloqueios indiscriminados que possam causar indisponibilidade.

## Referências para aprofundamento

- Kali Linux: https://www.kali.org/
- Medusa: http://www.foofus.net/jmk/medusa/medusa.html
- DVWA: https://github.com/digininja/DVWA
- Nmap: https://nmap.org/book/
- VirtualBox: https://www.virtualbox.org/manual/
- Python: https://docs.python.org/3/

Links de estudo, não fontes consultadas durante a execução offline.
