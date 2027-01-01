# Duelo Relâmpago 2v2 (quatro jogadores reais)

No seletor de modos, abrir Duelo Relâmpago 2v2. Crie a sala privada, compartilhe o código de seis caracteres e entre em quatro navegadores. Os dois primeiros são a primeira dupla; os dois seguintes são a outra. O jogo inicia quando os quatro entram. A interface de espera mostra vagas e nomes. Coliseu de Aço mantém geometria validada no X1.

Equipamento gratuito durante 15s, todas as oito armas e 3 gelos por round, sem Dimas/ouro. A partida usa vitória da dupla, não do primeiro jogador eliminado; se eliminado, assiste ao aliado. Sem dano entre aliados. Respostas de disparo são privadas e confirmadas pelo servidor. Posições, skins, armas, emotes, vida, efeitos e resultados replicados via WebSocket e fallback HTTP. A saída explícita encerra a sala para todos (não substitui por bots); interrupções temporárias tentam reconectar na mesma sala. Sem alteração de economia persistente/contas/progresso. Salas temporárias em memória, como o X1; não sobrevivem ao reinício do servidor.

A integração usa modo/capacidade explícitos no servidor, reaproveitando validação e transporte do X1; X1 continua disponível. Não alterou accounts.cjs, mailbox.cjs, mailbox-schema.sql, x1socket.cjs, server.cjs, mapas anteriores ou configurações de hospedagem. Sem Battle Royale.

## Testes
- `npm run check`, `npm run test:duel` e `DUEL_MULTI=1 node test-duel-2v2.cjs`: quatro clientes WebSocket, início após quatro, token inválido/fifth rejeitados, HTTP/reconexão, equipes, fogo amigo sem dano, movimento, recibos privados e anti-duplicação, primeira eliminação não encerra round; segunda vence; resultado retido mesmo se um já saiu; segundo round e placar preservado; cancelamento de espera.
- `node test-x1-confirmacao.cjs`, `node test-arsenal-x1.cjs`, `node test-emote-x1.cjs`, `npm run test:x1`.
- Chromium quatro contextos (dois PC, dois touch), conta sintética local, sala e código pela interface, roster, seleção UMP grátis, três gelos, movimento simultâneo por teclado/toque refletido nos dois rivais, confirmação real de ação de disparo, WebSocket/HTTP/reconexão, saída via Escape. Nenhum iPhone físico testado; latência depende da rede.
