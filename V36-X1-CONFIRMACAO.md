# X1: confirmação do servidor e reconexão
- Recibos privados de ações de disparo: confirmados, erro/cobertura, dano e motivo da recusa.
- Fila limitada, bloqueio temporário de novas ações quando a conexão está instável, fallback HTTP e reentrada na mesma sala.
- Cadência e duplicação seguem validadas pelo servidor; sequência de até dois disparos rápidos recebidos juntos pode recuperar apenas o intervalo permitido.
- Contas, dados e mapas não foram alterados.
- Testes locais: sintaxe, WebSocket, HTTP, arsenal, emotes; dois contextos Chrome (PC e touch), movimento simultâneo, disparos, HTTP com atraso artificial de 125 ms e reconexão. Não foi testado em iPhone físico; latência real depende da rede.
