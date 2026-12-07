const sampleGroups={
 'track-one':[['alturas','Alturas da gôndola: o que vai em cada nível'],['combinacoes','Combinações: uma compra lembra a outra'],['caixa','Caixa: pequenos itens, exposição simples']],
 'track-two':[['fluxo','Fluxo: um caminho para conhecer a loja'],['validade','Validade: uma rotina para girar o estoque'],['precos','Preços: clareza na hora de escolher']]
};
function cards(items){return items.map(([src,title])=>`<figure><a class="sample-link" href="assets/amostra-${src}.svg" target="_blank" rel="noopener" aria-label="Ampliar amostra: ${title}"><img src="assets/amostra-${src}.svg" alt="Mapa visual ilustrativo: ${title}" loading="lazy" decoding="async" width="900" height="760"></a><figcaption>${title}</figcaption></figure>`).join('')}
for(const [id,items] of Object.entries(sampleGroups)){const track=document.getElementById(id);track.innerHTML=cards(items)+cards(items);[...track.children].slice(items.length).forEach(el=>{el.setAttribute('aria-hidden','true');el.querySelector('a').tabIndex=-1})}

// Customer names supplied by the owner. No invented purchase times or locations.
const customers=["Diego Vasconcelos", "Enzo Bastos", "Fábio Moura", "Guilherme Pires", "Heitor Campos", "Ian Macedo", "Jorge Guimarães", "Leonardo Siqueira", "Matheus Pacheco", "Murilo Tavares", "Otávio Azevedo", "Paulo Henrique Peixoto", "Ricardo Lacerda", "Rodrigo Aguiar", "Samuel Borges", "Victor Hugo Sales", "William Coelho", "Aline Sampaio", "Bianca Queiroz", "Carolina Brito", "Débora Paiva", "Elaine Ramos", "Flávia Magalhães", "Giovanna Fonseca", "Lívia Barros", "Manuela Duarte"];
const toast=document.getElementById('purchase-toast');let customerIndex=0;let dismissed=false;let hideTimer;
function showCustomer(){if(dismissed||document.hidden)return;document.getElementById('customer-name').textContent=customers[customerIndex++%customers.length];toast.hidden=false;hideTimer=setTimeout(()=>toast.hidden=true,5500)}
setTimeout(showCustomer,14000);setInterval(showCustomer,31000);document.querySelector('.toast-close').addEventListener('click',()=>{dismissed=true;toast.hidden=true;clearTimeout(hideTimer)});
