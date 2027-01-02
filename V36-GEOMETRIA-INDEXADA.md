# Geometria indexada dos personagens V36
O motor anterior enviava um vértice completo para cada canto de cada triângulo, mesmo quando vários triângulos compartilhavam esse vértice. Agora a topologia é preparada uma vez por malha/variante; WebGL 1 usa drawElements com índices Uint16. O mesmo vértice transformado é reutilizado, mantendo UV, normais, faces, malhas de alta/baixa resolução e recortes dos joelhos. Buffers temporários compartilhados crescem apenas quando necessário. Fallback 2D inalterado; se a topologia exceder 65.535 vértices, volta ao desenho anterior para o personagem em questão. Sem alteração de mapa, controles, regras, rede, DB, contas ou skins.

## Verificação local (Chromium software, mesma cena e resolução fixa)
Mediana de dois lotes de 20 quadros por configuração de cada renderizador (ordem A-B-B-A; CPU de render, não FPS físico).
| cenário | PC 1100×660 antes→depois | touch 844×390 antes→depois |
| --- | --- | --- |
| Lobby | 2,50→2,00ms | 2,35→1,30ms |
| Ferro | 3,85→3,50ms | 3,30→1,95ms |
| Neon / 4v4 | 12,70→9,10ms | 11,25→6,25ms |
| Terminal / 4v4 | 11,50→6,40ms | 10,35→6,10ms |
Quadro congelado para comparar A/B da mesma cena; tempos de frame variáveis por software e proxy, não promessa de FPS. Modelo clássico em alta definição: 373.248→101.920 bytes de geometria por desenho (-72,7%, incluindo índices), 11.664→2.456 vértices. Amostra de personagem remoto: 175.104→56.640 bytes (-67,7%), 5.472→1.428 vértices.
Comparação readPixels: zero pixels diferentes em 8 cenas (4 PC/4 touch), seis skins frente/lateral, oito armas, agachamento, corrida, salto e seis emotes. Nenhum erro GL nas amostras após limpar erro prévio do contexto. Testes em navegador real e servidor local com contas sintéticas.
Um experimento de instancing de objetos estáticos foi descartado por não melhorar consistentemente o benchmark e alterar levemente a imagem; não incluído.
