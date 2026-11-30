# Gladiadores V13

Jogo estático para navegador (PC/mobile). Sem APK, sem build.

## Publicação automática
1. Crie um repositório GitHub (preferencialmente privado), ex. `gladiadores`.
2. Envie os arquivos desta pasta, incluindo `index.html`, `assets/` e `netlify.toml`, à raiz do repositório.
3. No projeto Netlify **já existente**, acesse Project configuration > Build & deploy > Continuous deployment > Repository > Link repository. Escolha GitHub, autorize o repositório e selecione `main`. Não crie outro projeto Netlify para manter o mesmo URL.
4. Build command: vazio; publish directory: `.`. Publique. Novos commits na branch de produção acionam deploy automaticamente.

## Contas e IDs
IDs de 1 a 10.000.000 em sequência no mesmo navegador. Não são globais; navegadores distintos podem ter o mesmo ID. Contas existentes recebem novo ID local e preservam o ID antigo no campo legacyId. O progresso é local. O PIN local não é autenticação segura; não use senhas reais. Para IDs globais, autenticação online, créditos centralizados e multiplayer é preciso um backend/banco de dados.

## Teste local
Abra a pasta em um servidor estático, por exemplo `python -m http.server 8000`, e acesse http://localhost:8000.
