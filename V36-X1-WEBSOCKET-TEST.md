# V36 — X1 com WebSocket (branch experimental)

Base: V35.4 e testes de prioridade/conexão, commit 42ec4661eb755fdfb8ad1849137e98c1a3245a7d. O arquivo de build correto do Render é `JAVALI_TECH_V35_PUBLICACAO_WEB (1).zip`.

- O X1 utiliza uma conexão WebSocket persistente, com HTTP de reserva durante abertura, falhas e reconexões. O intervalo de atualização de 50 ms e a fila prioritária de combate existentes são mantidos. Não é ainda um servidor de push independente: cada estado continua respondendo à atualização do jogador.
- O servidor mantém as mesmas regras e validações de dano, munição, estado e movimento. Não há alterações nas contas, banco de dados, saldos, patentes ou skins.
- O socket aceita apenas atualizações de sala do próprio site, com limite de mensagem, taxa e proteção contra troca de token. Contas e pagamentos não são expostos pelo socket.
- `npm run check` e `npm run test:x1` passaram no Node 24 (duas conexões reais, pose remota, skin equipada, reconexão, HTTP de reserva, dano e deduplicação de ação).
- Teste em dois navegadores Chromium locais, um desktop e um viewport touch horizontal 844×390: ambos abriram a mesma sala X1, receberam mensagens WebSocket e exibiram movimento remoto; sem erros JavaScript não tratados. Conta de teste simulada exclusivamente no navegador local, sem acesso ao banco de produção.
- Não foi testado em Safari físico no iPhone, rede móvel/Internet, nem uso de contas reais. Não foram feitas medições de redução de ping na produção. O build em execução local emitiu avisos preexistentes sobre duas fontes de skins; a aparência das skins não foi validada.
- Nenhuma publicação no Render. Verificar armazenamento de contas, compatibilidade do upgrade WebSocket no Render e comportamento em dois aparelhos reais antes da implantação.
