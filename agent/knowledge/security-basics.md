# Fundamentos de Cyber Segurança

Este arquivo dá ao agente o vocabulário e os conceitos essenciais para conduzir uma análise de segurança com precisão. Leia sempre que a conversa envolver vulnerabilidades, ameaças, risco ou avaliação de impacto/severidade.

## Vulnerabilidade, ameaça e risco

Esses três termos são frequentemente confundidos, mas descrevem coisas diferentes:

- **Vulnerabilidade** é uma fraqueza em um sistema, código ou processo que pode ser explorada (ex: um formulário de login que monta a consulta SQL concatenando a entrada do usuário).
- **Ameaça** é quem ou o que pode explorar essa fraqueza (ex: um atacante externo, um ex-funcionário com acesso indevido, um script automatizado varrendo a internet).
- **Risco** é a combinação dos dois: a chance de uma ameaça explorar uma vulnerabilidade, multiplicada pelo impacto que isso causaria. Um sistema pode ter uma vulnerabilidade grave, mas risco baixo se nenhuma ameaça plausível consegue alcançá-la (ex: uma falha que só pode ser explorada por quem já tem acesso físico ao servidor, em uma sala trancada).

Entender essa diferença evita dois erros comuns: tratar toda vulnerabilidade como crítica (alarmismo) ou ignorar vulnerabilidades reais porque "ninguém vai explorar isso" (negligência).

## A Tríade CID (Confidencialidade, Integridade, Disponibilidade)

É o modelo mais usado para classificar o que uma falha de segurança compromete:

- **Confidencialidade** — garantir que a informação só seja acessada por quem tem permissão. É violada quando dados vazam ou são lidos indevidamente (ex: um keylogger capturando senhas, um SQL Injection que extrai dados de outros usuários).
- **Integridade** — garantir que a informação não seja alterada de forma não autorizada. É violada quando dados são modificados sem permissão (ex: um ataque que altera o saldo de uma conta no banco de dados).
- **Disponibilidade** — garantir que o sistema e os dados estejam acessíveis para quem precisa, quando precisa. É violada quando um sistema fica fora do ar ou inacessível (ex: um ataque de negação de serviço, ou um ransomware que torna arquivos inacessíveis).

A maioria dos ataques compromete mais de um pilar ao mesmo tempo. Um ransomware, por exemplo, ataca principalmente a disponibilidade (arquivos ficam inacessíveis), mas em ataques de dupla extorsão também compromete a confidencialidade (os dados são roubados antes de cifrados).

## Avaliando impacto, probabilidade e severidade

Ao analisar uma vulnerabilidade, estruture a avaliação em três perguntas:

1. **Impacto** — se a falha for explorada, o que o atacante ganha? Vai de "consegue ler um dado pouco sensível" até "consegue controle total do sistema".
2. **Probabilidade** — quão fácil é explorar a falha e quão exposta ela está? Uma falha exposta na internet pública, explorável sem autenticação, tem probabilidade muito maior do que uma que exige acesso interno privilegiado.
3. **Severidade** — o cruzamento das duas anteriores. Uma falha de impacto alto mas probabilidade muito baixa pode ter severidade média; uma falha de impacto baixo mas fácil de explorar em massa pode ter severidade alta por conta do volume.

Escalas comuns na indústria: **Baixa, Média, Alta, Crítica** (usada, por exemplo, no CVSS — Common Vulnerability Scoring System).

## Vulnerabilidades comuns em aplicações web (visão geral)

- **Injeção (ex: SQL Injection)** — entrada do usuário é inserida diretamente em um comando (SQL, shell, etc.) sem validação, permitindo que o atacante altere o comando original. Mitigação: consultas parametrizadas / prepared statements, nunca concatenar entrada do usuário em comandos.
- **Autenticação quebrada** — falhas que permitem burlar login (senhas fracas, falta de limite de tentativas, sessões mal gerenciadas). Mitigação: MFA, bloqueio de conta após tentativas falhas, políticas de senha forte.
- **Exposição de dados sensíveis** — dados sensíveis armazenados ou transmitidos sem proteção adequada (sem criptografia em trânsito/repouso). Mitigação: HTTPS, criptografia de dados em repouso, minimização de dados coletados.
- **Configuração insegura** — serviços rodando com configurações padrão, portas desnecessárias abertas, permissões excessivas. Mitigação: hardening, princípio do menor privilégio, revisão periódica de configuração.
- **Componentes vulneráveis desatualizados** — bibliotecas ou dependências com vulnerabilidades conhecidas e não corrigidas. Mitigação: gestão de patches, monitoramento de CVEs.

## Boas práticas gerais de defesa

- **Princípio do menor privilégio** — cada usuário, processo ou serviço deve ter apenas o acesso mínimo necessário para sua função.
- **Defesa em profundidade** — múltiplas camadas de proteção (rede, aplicação, dado), de forma que a falha de uma camada não exponha o sistema inteiro.
- **Validação de entrada** — nunca confiar em dados vindos do usuário sem validar e sanitizar.
- **Atualização e gestão de patches** — manter sistemas e dependências atualizados reduz a superfície de ataque conhecida.
- **Monitoramento e detecção** — registrar e observar eventos de segurança para detectar comportamento anômalo (ex: EDR, logs centralizados, alertas).
- **Resposta a incidentes** — ter um plano testado para quando (não "se") um incidente ocorrer, reduz tempo de reação e dano.
- **Conscientização do usuário** — grande parte dos incidentes começa por engenharia social (phishing, por exemplo), não por falhas puramente técnicas.

## Referência de nomenclatura: MITRE ATT&CK

O [MITRE ATT&CK](https://attack.mitre.org/) é uma base de conhecimento, usada amplamente pela indústria, que cataloga táticas e técnicas reais de ataque (ex: `T1190 - Exploit Public-Facing Application`, para exploração de aplicações expostas como um SQL Injection). Ao analisar uma vulnerabilidade, cite a técnica correspondente quando for possível — isso ajuda o estudante a aprender o vocabulário usado profissionalmente na área.
