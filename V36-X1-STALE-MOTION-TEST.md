# V36 — Limite de previsão do movimento remoto

Base publicada: `0385a455056c9a0c02e50b3c574eea17f42c897e`. Patch no ZIP de build: `cfb057bfe99305595496ebf53fab318ab5955423`.

- Mantém a interpolação e o limite de previsão de 55 ms em condições normais. Reduz progressivamente a previsão após 150 ms sem nova amostra, zerando-a aos 350 ms. O objetivo é reduzir a posição artificialmente adiantada do adversário durante interrupções; não altera a posição autoritativa, dano, contas ou inventários.
- Verificações executadas: cinco casos da fórmula (50, 150, 250, 350 e 1500 ms); integridade de cabeçalhos e CRC da entrada modificada; comparação byte a byte dos dados comprimidos das outras 12 entradas do ZIP.
- Não executados: inicialização completa do servidor, npm run check, npm run test:x1, navegadores físicos, teste de rede móvel. Não há medição de redução de ping. Não promover ao Render antes desses testes e de revisar a versão efetivamente publicada.
- Branch isolada; produção não alterada.
