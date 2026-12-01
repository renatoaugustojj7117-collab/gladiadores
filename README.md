# GLADIADORES V17

Atualização da V13: bonecos em blocos, animação de corrida, controles multitoque, gelo no salto/corrida e carregamento 0–100%. Cada round começa com uma barreira quadrada fixa de proteção de 15 segundos; jogador e bot não podem atirar durante a preparação e o relógio da luta não diminui. A loja oferece 500 créditos virtuais por round, pistola grátis, SMG por 200, M1887 por 300 e até três gelos comprados por 50 cada (começa com zero gelos). O jogador não sai da barreira até o início da luta. No PC, clique na arena após a preparação para liberar a mira. Contas online com IDs centralizados de 1 a 10.000.000. A partida continua contra bots; progresso de combate local por ID.

## Configurar antes de publicar (não use Drop)
1. No projeto Netlify existente, configure um banco PostgreSQL persistente (por exemplo Neon), com conexão TLS. Não coloque credenciais no GitHub.
2. Nas variáveis de ambiente do projeto Netlify, adicione `DATABASE_URL` (URL de conexão do PostgreSQL, com SSL) e `GLAD_OWNER_CODE` (um segredo aleatório exclusivo, de pelo menos 20 caracteres). Use o escopo de Functions e produção. Se a integração já disponibiliza `NETLIFY_DATABASE_URL`, o servidor também aceita essa variável.
3. Envie o conteúdo deste pacote à raiz do repositório GitHub, mantendo as pastas `public/` e `netlify/`, o arquivo `package.json` e o `netlify.toml`. O Netlify deve usar a branch `main`, comando `npm install --no-audit --no-fund`, pasta publicada `public` e Functions `netlify/functions`. Não publique a pasta inteira como site estático.
4. Após publicar, abra o jogo e crie sua conta com o código exclusivo do dono (uma única conta pode resgatar esse código). Não compartilhe o segredo. Crie sua conta primeiro se quiser o ID 1. Outros jogadores deixam esse campo vazio. O banner não é concedido às contas comuns. O servidor cria as tabelas no primeiro acesso. Não reutilize senhas de outros serviços.
5. Crie duas contas comuns em navegadores separados e verifique os IDs seguintes e a ausência do banner. Faça login novamente na conta do dono e confirme o mesmo ID e o banner. Teste joystick + correr + pular + gelo com vários dedos. Caso a conta falhe, revise as variáveis de ambiente e os logs da função.

Contas V13 eram apenas locais; não há como recuperar um cadastro global inexistente. Crie a conta online novamente. Se o nome e a senha antiga (mínimo 8 caracteres) coincidirem no mesmo navegador, o progresso local anterior é importado. O progresso de combate ainda não sincroniza entre dispositivos. O banner é autorizado pelo servidor; como a arte faz parte do cliente, não é um conteúdo secreto. Para um jogo público de grande escala, configure proteção contra abuso/rate limit e monitoramento de autenticação antes da abertura geral.

O arquivo público não contém credenciais. Não publique sem configurar o banco: a tela de contas ficará indisponível.

## Ranqueada V15
- Mestre a partir de 2.200 pontos; Diamante começa em 1.000. As demais patentes mantêm os limites anteriores.
- Bots ganham velocidade, precisão, cadência de tiro, dano e capacidade de destruir gelo conforme a patente. A dificuldade da ranqueada não depende da seleção de dificuldade do treino.
- A primeira promoção para Prata toca a fala em português com voz grave e eco (arquivo MP3 sintetizado, com risadas faladas) e mostra a mensagem no resultado. Respeita a opção de som.
- Cada nova patente conquistada rende 1.000 de ouro e 500 diamantes virtuais, além do ouro normal de vitória. Recompensas e fala não são repetidas na mesma conta/navegador. Patentes já conquistadas na V14 não recebem prêmio retroativo.
- Bronze: +40/-20; Prata: +35/-20; Ouro: +30/-22; Platina: +20/-25; Diamante e Mestre: +12/-28. Mantém a proteção contra queda de patente.
- O progresso permanece local por conta/navegador. Não altere os nomes internos das chaves de armazenamento e tabelas V14, para preservar contas existentes.
- Testes isolados de regras e sintaxe passaram. Teste a dificuldade real em partidas e a reprodução de áudio no navegador antes de liberar ao público.

## V16 — Safe e limite de gelo
- A compra de gelo é limitada a três unidades por jogador por round, a 50 créditos cada. O inventário inicia vazio e o contador reinicia no round seguinte.
- A safe retangular começa a fechar no início de cada round, inclusive durante a preparação de 15 segundos, mas não causa dano durante a proteção. Fecha em 75 segundos até o limite mínimo; após a preparação, jogador e bot perdem 8–24 HP/s fora da zona. O bot tenta voltar para dentro. O limite aparece em azul na arena e no minimapa, e há aviso de dano no HUD.
- Dificuldade da Bronze mantida; Prata em diante mais rápida, precisa e agressiva que na V15. Áudio maligno na primeira promoção para Prata, recompensas e Mestre em 2.200 preservados.
- Parâmetros de safe e dano escolhidos para esta arena; ajuste após testes de partida.

## V17 — Progressão de nível
- Níveis 1 a 200. Vitória de partida completa: +12 XP; derrota completa: +5 XP. Não há XP por round ou abandono.
- Cada nível exige 100 XP + 5 XP por nível anterior (nível 1 → 2: 100 XP; nível 9 → 10: 140 XP). O nível 10 exige 1.080 XP acumulados; a progressão para no nível 200.
- Ao alcançar o nível 10, recebe 10.000 diamantes virtuais uma única vez por perfil local. XP anterior é preservado até o teto e a recompensa é concedida na migração caso já esteja elegível.
- A barra do perfil mostra o progresso para o próximo nível. O resultado exibe XP, promoção de nível e a recompensa, quando aplicável.
- A V17 mantém a safe, o limite de 3 gelos por round, a voz da Prata, a dificuldade da V16 e Mestre a 2.200 pontos.
- O nível e a economia continuam salvos por conta no navegador; ainda não há sincronização de progresso entre dispositivos nem proteção de economia contra edição local.
