# V36 — Mirante do Farol
Novo cenário original do lobby, aberto por padrão. Configurações → Cenário do lobby alterna entre Mirante do Farol e Pier Tropical (original), sem custo. Preferência local independente do perfil. Terraço 3D pavimentado, farol, guarda-corpo, floreiras, anéis luminosos e silhuetas montanhosas ao entardecer em SVG incorporado. Sem assets externos ou música.

Somente `v35-online/index.html` muda no ZIP de publicação. Cenário não entra na partida, não altera colisores, mapa, servidor, conta, inventário, economia ou loja. O provador mantém o fundo neutro e anéis originais; emotes e arraste do avatar permanecem. O plano antigo é mantido byte a byte na lista de cenário. Fundo CSS é atualizado só quando muda.

Teste reproduzível: `node test-v36-lobby-farol.cjs` com Playwright/Chromium, servidor local :18974; teste da URL publicada via `JT_TEST_ORIGIN`. Perfis sintéticos isolados; nenhuma alteração em conta real. O benchmark mede CPU de render (não FPS físico) alternando temas A/B/B/A na mesma viewport e qualidade. 590 elementos estáticos no pier contra 126 no farol, câmera e personagem iguais.
