# Convites para salas
- X1, Duelo 2v2 e Contra Squad 4v4: criar sala, copiar código ou link, enviar manualmente. O link contém somente sala e modo, nunca token, ID de conta ou senha.
- Após entrar na própria conta, o destinatário vê o modo e código preenchidos; precisa confirmar ENTRAR. Links inválidos não iniciam conexão.
- Modal em duas colunas no celular em paisagem, barra de ocupação, cópia manual quando clipboard indisponível. Mensagem de cópia independente do estado da sala. Erro definitivo de sala inexistente retorna ao lobby em vez de tentar reconectar por 85 segundos.
- Sem alteração de servidor, economia, bancos, contas ou outros modos.
- Teste: npm run check, npm run test:x1, npm run test:duel e test-v36-convite-browser.cjs em servidor local isolado com Chromium/Playwright. X1 dois browsers, 2v2 quatro conexões, 4v4 oito conexões, login tardio sintético, convite válido/inválido, nenhum autojoin, cópia e fallback, scroll em 844x390, entrada e saída. Sem teste iPhone físico.
