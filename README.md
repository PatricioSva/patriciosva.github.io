# Portfólio de Alysson Patrício

Site estático bilíngue, sem backend nem dependências de execução. `dist/` contém os arquivos publicáveis. Abra `dist/index.html` em um navegador ou sirva a pasta com `python3 -m http.server --directory dist`.

## Atualização

Edite textos e estrutura em `dist/index.html`, estilos em `dist/style.css` e a seleção editorial de projetos e traduções em `dist/app.js`. A API pública do GitHub complementa a tecnologia principal quando disponível; se falhar ou atingir o limite, os dados editoriais continuam funcionando. Revise os estados dos cursos, experiências e links de certificados antes de publicar alterações. Não há credenciais ou dados privados no código.

## GitHub Pages

Crie um repositório para o site, envie estes arquivos e, em Settings → Pages, selecione GitHub Actions como origem. O fluxo `.github/workflows/pages.yml` publica o conteúdo de `dist/` após um push para `main`. A página usa caminhos relativos e funciona em domínio raiz ou subdiretório. O site não precisa de servidor pago. Se desejar publicar no domínio de perfil, use o repositório `PatricioSva.github.io`.

## Verificação

Execute `node --check dist/app.js` e `python3 tests/check.py`. Faça também uma revisão manual em desktop e celular. A demonstração usa pontos sintéticos e não representa validação de um modelo real.
