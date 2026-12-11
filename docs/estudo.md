# Metodologia e defesa

## Preparação conceitual

O laboratório de referência usa Kali como estação de auditoria e Metasploitable 2 como ambiente vulnerável. Antes de qualquer atividade real, verificar autorização, isolamento, snapshots e ausência de dados pessoais. Não conectar sistemas vulneráveis a redes públicas. FTP, HTTP e SMB representam superfícies distintas de autenticação. FTP convencional não protege credenciais em trânsito; HTTPS protege o transporte, mas não elimina tentativas de senha; SMB deve ter exposição limitada.

## Experimento realizado

1. Construir registros sintéticos de falhas por conta e serviço.
2. Contar falhas agrupadas por serviço e usuário.
3. Identificar origens associadas a falhas em contas distintas.
4. Comparar o relatório com os resultados esperados por testes automatizados.

Os limiares didáticos são três falhas por conta e três contas distintas por origem e serviço. Não há janela temporal, verificação de senha, tráfego ou autenticação real. Dispersão é um indicador compatível com spraying, não uma confirmação: não se sabe se a mesma senha foi utilizada. O sucesso sintético demonstra a distinção entre resultados, não acesso validado.

## Mitigação e resposta

- FTP: substituir por protocolo seguro quando possível, restringir acesso e revisar contas.
- Web: mensagens de erro genéricas, limitação de taxa, MFA, monitoramento e proteção de sessões.
- SMB: segmentação, restrição de exposição, desativação de SMBv1 quando possível e revisão de privilégios.
- Todos: senhas únicas, auditoria de autenticação, alertas correlacionados e política de resposta a incidentes.

Em suspeita de comprometimento, preservar logs, verificar sucessos suspeitos, revogar sessões e redefinir credenciais afetadas conforme política da organização. Avaliar falsos positivos antes de bloquear usuários.

## Limitações

Não foram instalados Kali, Medusa, DVWA ou Metasploitable 2 nesta execução. Não há capturas de tela de VMs nem evidências de acesso real. Os arquivos de evidência registram somente a execução Python local. A modalidade documental/adaptada é prevista no enunciado; a avaliação final cabe à DIO.
