# JAVALI TECH — correio de presentes
**Candidato de teste. Não publicar/migrar produção antes de autorização do proprietário.**
Base b0cf96d6 (V36). A URL oficial e economia atual foram preservadas. Nenhum presente foi enviado em produção.

## Funcionalidade
- Ícone de envelope no lobby, contador de presentes pendentes, caixa de entrada com título, mensagem, ouro virtual, Dimas virtuais e skin, resgate individual ou em lote (até 50) e histórico recente de coletados.
- Administração somente para a conta com papel `is_owner` no banco: informar ID, verificar nome, conferir recompensa e confirmar envio. O backend verifica token/sessão e papel, não confia no cliente.
- Envio idempotente por UUID para retries do mesmo pedido; resgate transacional com bloqueio da conta, crédito cumulativo e marcação do presente na mesma transação. Recibos pertencem somente ao destinatário. Skins coletadas são carregadas do correio persistente ao entrar em qualquer dispositivo.
- A carteira e o progresso de combate já eram locais por navegador; o correio preserva esse modelo e aplica diferenças dos cumulativos de recompensa existentes. **Não é uma migração de toda a carteira/inventário para o servidor**; gastos/progressão de uma instalação não são sincronizados com outra.

## Banco
O arquivo `v35-online/mailbox-schema.sql` acrescenta apenas a tabela `glad_v14_mail` e um índice. A inicialização do serviço roda a migração no mesmo advisory lock/transação do esquema existente. Nenhuma coluna, credencial, ID, saldo ou inventário existente é apagado ou substituído; os créditos de correio só mudam os cumulativos de recompensa de uma conta quando ela resgata um presente. A implantação depende da autorização explícita para essa migração aditiva. Não execute em produção nem envie presentes reais para validar.

## Validação
PostgreSQL 17.12 isolado, bind em 127.0.0.1; primeiro sem a tabela de correio (esquema legado, três contas sintéticas, recompensa e banner preexistentes), depois inicialização do candidato. Testes de acesso sem sessão/sem papel, ID inválido, parâmetros, reenvio, isolamento entre jogadores, resgate concorrente, resgate em lote, persistência de skin e cumulativos.
Chromium de PC, touch paisagem e retrato: abrir correio, enviar pelo admin, aprovar ID e nome, coletar com o jogador, verificar saldos e skin no Cofre, recarregar sem duplicar. O iPhone físico não foi testado.
Regressões: npm run check, test-x1-confirmacao.cjs, test-arsenal-x1.cjs, test-emote-x1.cjs, npm run test:x1.

## Reprodução isolada
Extraia o ZIP em um diretório temporário, instale dependências do jogo e suba um PostgreSQL local descartável. Para reproduzir a migração, extraia accounts.cjs original do commit base em `/tmp/mail-original/accounts.cjs`; execute tests/mailbox/seed-legacy.cjs com pg instalado e NODE_PATH correspondente, DATABASE_URL=postgresql://mailtest@127.0.0.1:15439/postgres apontando EXCLUSIVAMENTE para o postgres local descartável e GLAD_OWNER_CODE='local-only-test-owner-key-1234567'. Inicie o candidato com PORT=18981, a mesma DATABASE_URL e GLAD_OWNER_CODE de teste, ENABLE_PAYMENTS=false, NETLIFY_DATABASE_URL='' e MP_ACCESS_TOKEN=''. Execute `node test-mailbox.cjs`; o teste impõe origem 127.0.0.1. Para o teste de navegador, instale playwright-core e @sparticuz/chromium localmente e execute tests/mailbox/browser.cjs. Nenhuma credencial real necessária.
