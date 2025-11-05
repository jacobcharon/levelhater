const fs = require('fs');
const { exec } = require('child_process');
const util = require('util');
const execPromise = util.promisify(exec);

console.log('Verificando ferramentas disponíveis...');

async function tryPdfGeneration() {
    try {
        // Tentar usar puppeteer se estiver instalado
        const puppeteer = require('puppeteer');
        console.log('Puppeteer encontrado! Gerando PDF...');
        
        const browser = await puppeteer.launch({
            headless: 'new',
            args: ['--no-sandbox', '--disable-setuid-sandbox', '--disable-dev-shm-usage']
        });
        
        const page = await browser.newPage();
        const htmlContent = fs.readFileSync('./curriculo_profissional.html', 'utf-8');
        
        await page.setContent(htmlContent, { waitUntil: 'networkidle0' });
        
        await page.pdf({
            path: './CURRICULO_PROFISSIONAL_ONA_GABRIEL.pdf',
            format: 'A4',
            printBackground: true,
            margin: { top: '1cm', right: '1.5cm', bottom: '1cm', left: '1.5cm' }
        });
        
        console.log('✅ PDF gerado com sucesso!');
        await browser.close();
        return true;
    } catch (error) {
        console.log('Puppeteer não disponível:', error.message);
        return false;
    }
}

tryPdfGeneration().then(success => {
    if (!success) {
        console.log('\n📝 PDF não pôde ser gerado automaticamente.');
        console.log('Por favor, abra o arquivo curriculo_profissional.html no navegador');
        console.log('e use Ctrl+P (ou Cmd+P) > Salvar como PDF');
    }
}).catch(err => {
    console.error('Erro:', err);
    process.exit(1);
});
