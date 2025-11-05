#!/usr/bin/env python3
"""
Script para converter Markdown para PDF profissional usando WeasyPrint
"""

import markdown
from weasyprint import HTML, CSS
from weasyprint.text.fonts import FontConfiguration

# Ler o arquivo Markdown
with open('/vercel/sandbox/uploads/CV_Profissional_Ona.md', 'r', encoding='utf-8') as f:
    md_content = f.read()

# Converter Markdown para HTML
html_content = markdown.markdown(md_content, extensions=['extra', 'nl2br'])

# CSS profissional para o currículo
css_style = """
@page {
    size: A4;
    margin: 1.5cm 2cm;
    @bottom-center {
        content: "Página " counter(page) " de " counter(pages);
        font-size: 9pt;
        color: #666;
    }
}

body {
    font-family: 'DejaVu Sans', Arial, sans-serif;
    font-size: 10.5pt;
    line-height: 1.5;
    color: #333;
    max-width: 100%;
}

h1 {
    font-size: 24pt;
    font-weight: bold;
    color: #1a1a1a;
    margin-bottom: 5pt;
    text-transform: uppercase;
    letter-spacing: 1pt;
    border-bottom: 3pt solid #2c3e50;
    padding-bottom: 8pt;
}

h2 {
    font-size: 14pt;
    font-weight: bold;
    color: #2c3e50;
    margin-top: 18pt;
    margin-bottom: 10pt;
    text-transform: uppercase;
    border-bottom: 1.5pt solid #3498db;
    padding-bottom: 4pt;
    letter-spacing: 0.5pt;
}

h3 {
    font-size: 11.5pt;
    font-weight: bold;
    color: #2c3e50;
    margin-top: 12pt;
    margin-bottom: 6pt;
}

p {
    margin-bottom: 8pt;
    text-align: justify;
}

strong {
    color: #2c3e50;
    font-weight: bold;
}

ul {
    margin-left: 20pt;
    margin-bottom: 10pt;
}

li {
    margin-bottom: 4pt;
}

hr {
    border: none;
    border-top: 1pt solid #bdc3c7;
    margin: 8pt 0;
}

a {
    color: #3498db;
    text-decoration: none;
}

/* Estilo para informações de contato */
body > p:nth-of-type(1),
body > p:nth-of-type(2),
body > p:nth-of-type(3) {
    text-align: center;
    margin: 3pt 0;
    font-size: 10pt;
}

/* Destaque para seções importantes */
#resumo-executivo,
#competencias-chave {
    background-color: #f8f9fa;
    padding: 12pt;
    border-left: 4pt solid #3498db;
    margin-bottom: 12pt;
}

/* Espaçamento para experiências profissionais */
#experiencia-profissional + ul > li {
    margin-bottom: 15pt;
}

/* Melhor apresentação de listas aninhadas */
ul ul {
    margin-top: 5pt;
}

/* Destaque para datas e locais */
em {
    color: #7f8c8d;
    font-style: italic;
}

/* Print friendly */
* {
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
}
"""

# Criar HTML completo
full_html = f"""
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Currículo - Onailson Silva de Sousa</title>
</head>
<body>
    {html_content}
</body>
</html>
"""

# Configurar fontes
font_config = FontConfiguration()

# Gerar PDF
print("Gerando PDF profissional...")
HTML(string=full_html).write_pdf(
    '/vercel/sandbox/uploads/CV_Profissional_Ona.pdf',
    stylesheets=[CSS(string=css_style, font_config=font_config)],
    font_config=font_config
)

print("✓ PDF gerado com sucesso: CV_Profissional_Ona.pdf")
