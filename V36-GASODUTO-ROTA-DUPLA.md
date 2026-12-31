# V36 — Gasoduto: Rota Dupla

Base publicada: 964d397010112f6b5a7bf00637a3ba75b9f86b5d.
A arena padrão de **Gladiadores contra bot** (Gasoduto) foi redesenhada; o seletor mantém Coliseu de Aço. Não é um novo modo online e não modifica o Coliseu/X1.

- Duas rotas laterais amplas e independentes; centro com trajeto alternativo, contêineres altos para interromper visão e caixas baixas para cobertura. Marcação amarela nas saídas e corredores; nova paleta industrial.
- Geometria simétrica, spawns livres, safe final com passagem e bordas do minimapa em ordem.
- Nome no seletor e no lobby coerente com o mapa escolhido.
- ZIP contém alteração somente em index.html. Nenhuma alteração em contas, saldos, servidor, loja, skins ou WebSocket.
- `node apply-v36-gasoduto-dynamic.cjs` valida geometria; o modo `--apply <arquivo>` é reexecutável.
- Passaram `npm run check`, `npm run test:x1` (pose, reconexão, dano e deduplicação), e Chromium local usando a entrada real: PC e emulação touch 844×390, seletor, partida, movimento, reinício do round e restauração do Coliseu. A sessão de teste do navegador foi simulada sem banco de produção.
- Safari físico e partidas de longa duração ainda não foram testados.
- Para combinar com a branch experimental do arsenal, reaplicar esta alteração ao ZIP validado do arsenal e retestar ambos; não substituir o ZIP de main pela versão de teste antiga.
