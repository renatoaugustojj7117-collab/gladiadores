# V36 — Arsenal e Rota Dupla
Base: ba61ba1574880f3e1d4c79816b8dba80481e6078, mapa Gasoduto Rota Dupla preservado.
Apliquei a transformação de arsenal da branch test/v36-arsenal-20261229 sobre a base atual, em vez de substituir o ZIP do mapa.
Na preparação do round, o jogador pode comprar AWM, UMP, AK, SCAR e M1014, além dos slots iniciais (MP40, M1887, Desert Eagle). O X1 usa os oito IDs, mantendo os três IDs anteriores. Não há alterações nas contas, moedas persistentes, skins, nem reintrodução de Battle Royale.
Identificação da versão no lobby e no carregamento: V36 / ARSENAL + ROTA DUPLA.
Testes: npm run check, regressão test:x1, novo test-arsenal-x1.cjs (dois clientes WebSocket, IDs novos, dano, munição, recarga, ações duplicadas), Chromium PC 1280x720 e touch 844x390 pela entrada real do jogo com sessão sintética local (lobby, busca de partida, mapa, loja, compra UMP, disparo e recarga). Safari de iPhone físico não testado. Modelos estilizados procedurais, não validados visualmente contra todas as referências.
Não inclui 4v4 real, novos emotes, eventos ou outras pendências da issue #1.
