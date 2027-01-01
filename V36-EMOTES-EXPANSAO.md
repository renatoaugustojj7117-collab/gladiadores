# V36 — emotes expandidos
Base 9077262 (Arena de Ferro, corrida e motor atual).
- Três emotes originais gratuitos: Campeão, Coração e Órbita, complementam os três existentes. Poses dos membros e partículas 3D procedurais; sem música, sem itens de terceiros.
- Lobby: botão Emotes (ou V); seleção 1–6, toque ou clique. Prévia no mesmo avatar e skin, sem alterar saldo/inventário. Cancela ao abrir outra página, iniciar jogo ou tocar no botão novamente.
- Partida: mesmo seletor, V ou toque, movimento cancela. Sem alteração de vida, economia ou regras. X1 e 2v2 propagam IDs 1–6, duração máxima 4,2 segundos, rejeitam ID inválido. Cliente antigo pode mostrar o emote padrão; atualizar ambos os navegadores.
- Câmera de emote evita coberturas próximas tentando ângulos frontais laterais; nenhuma alteração da câmera normal.
- Somente index.html, online.js, legacy-server.cjs no ZIP. Sem alterações banco, contas, loja, servidor de pagamento, mapa ou música.
- Scripts: apply-v36-emotes-expansao.py, test-v36-emotes-expansao-browser.cjs (lobby/partida PC/touch), test-v36-emotes-expansao-x1.cjs (dois browsers), test-v36-emotes-expansao-server.cjs (API X1/2v2). Rodar testes contra servidor local isolado, sem banco de produção.
