const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const pg=await b.newPage();
await pg.goto('file://'+path.join(__dirname,'folhas.html'));await pg.waitForTimeout(500);
await pg.pdf({path:path.join(__dirname,'folhas-A4-todos-os-cards.pdf'),width:'297mm',height:'210mm',printBackground:true});
await b.close()})();
