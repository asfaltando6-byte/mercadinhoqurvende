# Mercadinho que Vende

Página de vendas completa: 50 mapas visuais + 3 bônus por R$ 29,90. Inclui todos os arquivos HTML, CSS, JavaScript, imagens e fontes locais necessários para publicar o site.

## Publicar na Vercel

Importe este repositório. Selecione o preset **Other** e mantenha a pasta de saída como **dist**. Não é necessário instalar dependências nem executar build. O arquivo `vercel.json` já configura a saída e os cabeçalhos de cache.

## Executar localmente

```sh
python3 -m http.server 4173 --directory dist
```

Abra `http://localhost:4173`.

## Arquivos

- `dist/index.html`: conteúdo e oferta, checkout Cakto e instalação do Meta Pixel.
- `dist/style.css`: layout, responsividade, animações e Montserrat local.
- `dist/script.js`: carrosséis e notificações com os nomes fornecidos pelo proprietário.
- `dist/assets/`: todas as imagens, amostras ampliáveis, fontes e versões otimizadas.
- `tools/optimize_assets.py`: ferramenta opcional de preparação dos arquivos. Requer Pillow, fonttools e brotli; não é utilizada na publicação.

## Integrações

- Checkout: https://pay.cakto.com.br/7taiigy_1427230
- Meta Pixel: `987498647604603`, com uma inicialização e um PageView no código da hero.
- Klyvo: `https://t.klyvomkt.com/r.js?c=2zs2uya3`, carregado com `defer`.

O botão do checkout é um link HTML direto para permitir o acréscimo dos parâmetros de atribuição pelo rastreamento. Compras não são disparadas como evento na página de vendas.

## Carregamento

- Mockup em AVIF com versões responsivas de 480, 800 e 1280 pixels e fallback em WebP.
- Fotos dos bônus e da loja em AVIF, com fallback.
- Montserrat local em WOFF2, com subconjunto que inclui português e `font-display: swap`.
- Prioridade alta para o mockup principal; imagens abaixo da primeira tela usam carregamento adiado e decodificação assíncrona.
- Fotos internas das seis amostras comprimidas, preservando textos e formas vetoriais.
- Scripts de rastreamento sem bloqueio de carregamento e cache de arquivos estáticos.

As imagens são ilustrativas. O conteúdo dos produtos e a entrega por e-mail e WhatsApp são operados na plataforma de checkout pelo proprietário.
