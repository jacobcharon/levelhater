const puppeteer = require('puppeteer');
const fs = require('fs');
const path = require('path');

async function generatePDF() {
    console.log('Iniciando geração do PDF...');

    const browser = await puppeteer.launch({
        headless: 'new',
        args: ['--no-sandbox', '--disable-setuid-sandbox']
    });

    const page = await browser.newPage();

    // Ler o arquivo HTML
    const htmlPath = path.join(__dirname, 'curriculo_profissional.html');
    const htmlContent = fs.readFileSync(htmlPath, 'utf-8');

    // Carregar o HTML
    await page.setContent(htmlContent, { waitUntil: 'networkidle0' });

    // Gerar PDF
    await page.pdf({
        path: path.join(__dirname, 'CURRICULO_PROFISSIONAL_ONA_GABRIEL.pdf'),
        format: 'A4',
        printBackground: true,
        margin: {
            top: '1cm',
            right: '1.5cm',
            bottom: '1cm',
            left: '1.5cm'
        }
    });

    console.log('PDF gerado com sucesso: CURRICULO_PROFISSIONAL_ONA_GABRIEL.pdf');

    await browser.close();
}

generatePDF().catch(err => {
    console.error('Erro ao gerar PDF:', err);
    process.exit(1);
});
