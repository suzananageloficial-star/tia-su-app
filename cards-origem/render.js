const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const b=await chromium.launch();
for(const f of fs.readdirSync(__dirname).filter(x=>x.endsWith('.html'))){
 const n=f.replace('.html','');
 const pg=await b.newPage({viewport:{width:340,height:227},deviceScaleFactor:3.125});
 await pg.goto('file://'+path.join(__dirname,f));await pg.waitForTimeout(200);
 await pg.screenshot({path:path.join(__dirname,n+'.png')});
 await pg.pdf({path:path.join(__dirname,n+'.pdf'),width:'90mm',height:'60mm',printBackground:true});}
await b.close()})();
