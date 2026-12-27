s=open('index.html',encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r('<nav><a href="#carteira">','<nav><a href="#apresentacao">Apresentação</a><a href="#carteira">')
r('<div class="top" id="carteira"><div class="w bar">','<div class="top" id="topo"><div class="w bar">')
r('<a class="logo" href="#carteira">','<a class="logo" href="#topo">')
r('<div class="w hero"><div class="head">','''<div class="w"><details id="apresentacao" class="apr" open><summary><h2>Apresentação</h2></summary><div class="aprg"><div><h3>O que é BOCA do Leão?</h3><p><b>B</b>olsa <b>O</b>rientada à <b>C</b>arteira de <b>A</b>posentadoria, onde o Leão de boca aberta é quem espera, à espreita, para atacar no preço certo.</p></div>
<div><h3>Diferenciais</h3><ul><li>Histórico de proventos desde 2018</li><li>Preço-teto baseado em rendimento de 6% ou mais</li><li>Atualização diária de preço atual (PA), DY e P/L</li><li>Histórico do número de pagamentos de dividendos por ano</li><li>Relação entre JCP e preço-teto (JCP/PT)</li><li>Pontuação e notas em função dos indicadores</li><li>Resumo dos indicadores no seu WhatsApp</li></ul></div></div></details></div>
<div class="w hero" id="carteira"><div class="head">''')
r('.foot{padding:14px 20px','''.apr{border-top:1px solid #ffffff38;border-bottom:1px solid #ffffff38;padding-block:18px}.apr summary{cursor:pointer;list-style:none;display:flex;align-items:center;justify-content:space-between;min-height:44px}.apr summary::-webkit-details-marker{display:none}.apr summary::after{content:"Mostrar";font-weight:600;font-size:15px;text-decoration:underline}.apr[open] summary::after{content:"Recolher"}.apr h2{font-size:28px}.apr h3{margin-bottom:8px;color:#d3f25c}.aprg{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:24px 56px;padding-block:12px 10px}.aprg p{font-size:18px}.aprg ul{margin:0;padding-inline-start:20px;columns:2;column-gap:40px}.aprg li{break-inside:avoid;padding-bottom:7px}.aprg li::marker{color:#b7e03c}@media(max-width:800px){.aprg{grid-template-columns:minmax(0,1fr)}.aprg ul{columns:1}}
html.foto .stack td::before,html.foto .r>*::before{content:none!important}.in{align-items:end}#ind{background:#d3f25c;color:#09152b;border:0;min-height:48px}#ind:disabled{opacity:.6}#indM{margin:-10px 0 16px;color:#d5ebe6}#indM:empty{display:none}
.foot{padding:14px 20px''')
r('autocomplete="off"></label></div></div>\n<div id="avi"','autocomplete="off"></label><button id="ind">Atualizar indicadores</button></div></div><p id="indM" class="sm" role="status"></p>\n<div id="avw" class="avi" hidden><p id="avwT"></p><a class="btn pri" id="avwB" target="_blank" rel="noopener" href="https://wa.me/">Enviar no WhatsApp</a><button id="avwF">Agora não</button></div>\n<div id="avi"')
r('.avi #aviF{','.avi #aviF,.avi #avwF{')
r('hidden>Atualizar agora</a>','hidden>Rodar atualização extra (dono do site)</a>')
r('<h2>Mensagem de segunda-feira</h2>','<h2>Resumo no WhatsApp</h2>')
r('''<p>O texto acompanha os dados desta página. O botão abre o WhatsApp com o texto pronto; falta só tocar em enviar.</p><label style="display:grid;gap:5px;font-size:14px;font-weight:600;margin-top:16px;max-width:260px">Meu WhatsApp, com DDD<input id="fone" inputmode="tel" autocomplete="tel" placeholder="Sem número, você escolhe o contato"></label><div class="act">''',
'''<p>Cadastre seu número e escolha a frequência. No dia, o site avisa que o resumo está pronto e abre o WhatsApp com o texto; falta só tocar em enviar.</p><form id="fWa" novalidate style="margin-top:16px"><label>Meu WhatsApp, com DDD<input id="fone" inputmode="tel" autocomplete="tel" placeholder="(31) 90000-0000"></label><label>Frequência<select id="freq"><option value="">Sem aviso</option><option value="d">Diária</option><option value="s">Semanal, às segundas</option><option value="m">Mensal, no dia 1º</option></select></label></form><p class="sm mut" id="freM" role="status" style="margin-top:10px"></p><div class="act">''')
r('<button id="cop">Copiar texto</button></div>','<button id="cop">Copiar texto</button><button id="ics" hidden>Pôr lembrete na agenda</button></div>')
r('O backup recupera tudo e leva a carteira para outro aparelho.','O backup é um PDF com a página como você a vê e recupera tudo aqui ou em outro aparelho. Ele contém suas quantidades e seu telefone: pense antes de enviar a alguém.')
r('<button id="bkD">Baixar backup</button>','<button id="bkD">Baixar backup em PDF</button>')
r('accept=".json,application/json"','accept=".pdf,.json,application/pdf,application/json"')
r('<b>Baixe o backup.</b>','<b>Baixe o backup em PDF.</b>')
# estado
r(' fica:()=>grava(),',''' renova:n=>{Object.assign(D,n);LOCAL.catalogo=D.acoes;avisa()},marca:o=>{Object.assign(P.cfg,o);grava()},
 fica:()=>grava(),''')
r("$('fone').value=cfg.fone||'';","$('fone').value=cfg.fone||'';$('freq').value=cfg.freq||'';")
r("'?text='+encodeURIComponent(m);","'?text='+encodeURIComponent(m);zap();")
a=s.index("$('bkD').onclick=");b=s.index("$('bkU').onclick=")
s=s[:a]+'''const baixa=(b,n)=>{const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=n;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),2e4)};
const lib=(u,h)=>new Promise((ok,no)=>{const e=document.createElement('script');e.src='https://cdn.jsdelivr.net/npm/'+u;e.integrity=h;e.crossOrigin='anonymous';e.onload=ok;e.onerror=()=>{e.remove();no(Error('biblioteca de PDF indisponível'))};document.head.append(e)});
// O PDF é a página fotografada em A4; o conteúdo do backup vai no campo de palavras-chave, para poder ser restaurado.
async function pdf(){if(!window.jspdf)await lib('jspdf@4.2.1/dist/jspdf.umd.min.js','sha384-qovJwSBbRDPP5cEjCp8S0UP66wrvnjaa60XMOGzTNanrThcrGfXfnZkvgY8N1KT3');if(!window.html2canvas)await lib('html2canvas-pro@2.7.0/dist/html2canvas-pro.min.js','sha384-LR+b6GYWoOedlNdyAW8edD0u7C+SRzip00TNQNYnFmbeaMOrZN1l+ss2T3Zdwuu3');await document.fonts.ready;
 const W=1240,H=1754,Z=1.6,mm=210/W,d=new jspdf.jsPDF({unit:'mm',format:'a4',compress:true});let y=0;
 d.setProperties({title:'BOCA do Leão: backup da carteira',keywords:'BOCA1:'+btoa(unescape(encodeURIComponent(LOCAL.exporta())))});
 for(const e of document.querySelectorAll('#topo,section,footer')){let q=[];
  const c=await html2canvas(e,{scale:Z,windowWidth:W,windowHeight:H,scrollX:0,scrollY:0,backgroundColor:'#ffffff',logging:false,onclone:(doc,x)=>{doc.documentElement.dataset.theme='light';doc.documentElement.style.scrollbarWidth='none';for(const i of doc.querySelectorAll('.avi,dialog,#indM'))i.remove();doc.getElementById('bkD').textContent='Baixar backup em PDF';for(const i of doc.querySelectorAll('#bkM,#freM'))i.textContent='';for(const i of doc.querySelectorAll('.scroll'))i.style.overflow='visible';const t=x.getBoundingClientRect().top;q=[...x.querySelectorAll('tr,.r,.det,.li,h1,h2,h3,p,li,.act,label,.mt,.foot')].filter(i=>i.getClientRects().length).map(i=>{const b=i.getBoundingClientRect();return[b.top-t,b.bottom-t]})}});
  const T=c.height/Z;let p=0;if(y>H*.7&&y+T>H){d.addPage();y=0}while(p<T-1){const livre=H-y;let f=Math.min(T,p+livre);if(f<T){const ok=v=>!q.some(([a,b])=>a<v-1&&b>v+1&&b-a<H*.6),v=[...new Set(q.flat())].filter(v=>v>p+40&&v<=f&&ok(v)).sort((a,b)=>b-a)[0];if(v)f=v;else if(y>0){d.addPage();y=0;continue}}
   const k=document.createElement('canvas');k.width=c.width;k.height=Math.max(1,Math.round((f-p)*Z));k.getContext('2d').drawImage(c,0,Math.round(-p*Z));d.addImage(k.toDataURL('image/jpeg',.88),'JPEG',0,y*mm,210,(f-p)*mm);y+=f-p;p=f;if(p<T-1){d.addPage();y=0}}}
 return d.output('blob')}
$('bkD').onclick=async()=>{const B=[$('bkD'),$('aviB')],n='boca-do-leao-backup-'+hoje();if(B[0].disabled)return;const t=B.map(b=>b.textContent);B.forEach(b=>{b.disabled=true;b.textContent='Gerando o PDF…'});$('bkM').textContent='';
 document.documentElement.classList.add('foto');try{baixa(await pdf(),n+'.pdf');$('bkM').textContent='Backup em PDF baixado. Para recuperar, use Restaurar backup e escolha esse arquivo.'}catch(x){baixa(new Blob([LOCAL.exporta()],{type:'application/json'}),n+'.json');$('bkM').textContent=`O PDF não pôde ser gerado (${x.message}). Baixei o backup no formato de dados, que também restaura tudo.`}
 document.documentElement.classList.remove('foto');B.forEach((b,i)=>{b.disabled=false;b.textContent=t[i]});LOCAL.salvou()};
const abreBk=async f=>{const t=await f.text();if(!t.startsWith('%PDF'))return t;const m=t.match(/BOCA1:([\\w+/=]+)/);if(!m)throw Error('este PDF não é um backup do site, ou foi salvo de novo por outro programa');return decodeURIComponent(escape(atob(m[1])))};
'''+s[b:]
r('LOCAL.importa(await f.text())','LOCAL.importa(await abreBk(f))')
# whatsapp + atualizar + apresentação
r("$('fone').onchange=()=>{db.doc('config/geral').update({fone:$('fone').value.replace(/\\D/g,'')})};",
'''$('fone').onchange=()=>{const n=$('fone').value.replace(/\\D/g,'');db.doc('config/geral').update({fone:n});$('freM').textContent=n&&n.length<10?'Confira o número: faltam dígitos. Use DDD + número.':n?'Número salvo neste navegador.':''};
const FQ={d:['diário','diariamente','FREQ=DAILY'],s:['semanal','às segundas','FREQ=WEEKLY;BYDAY=MO'],m:['mensal','no dia 1º','FREQ=MONTHLY;BYMONTHDAY=1']},ini=f=>{const d=new Date(hoje()+'T12:00');if(f==='s')d.setDate(d.getDate()-(d.getDay()+6)%7);if(f==='m')d.setDate(1);return d.toISOString().slice(0,10)};
$('fWa').onsubmit=e=>e.preventDefault();
$('freq').onchange=()=>{const f=$('freq').value;db.doc('config/geral').update({freq:f,env:hoje()});$('freM').textContent=f?`Pronto: aviso ${FQ[f][0]}. Ele aparece quando você abre o site; para ser lembrado com o site fechado, ponha o lembrete na agenda.`:'Aviso desligado.'};
function zap(){const f=cfg.freq;$('ics').hidden=!f;$('avwB').href=$('wa').href;let fe='';try{fe=sessionStorage.getItem('avw')}catch{}const v=f&&FQ[f]&&(cfg.env||'')<ini(f)&&!fe;$('avw').hidden=!v;if(v)$('avwT').textContent=`Seu resumo ${FQ[f][0]} dos indicadores está pronto.`}
$('wa').onclick=$('avwB').onclick=()=>{setTimeout(()=>LOCAL.marca({env:hoje()}))};$('avwF').onclick=()=>{try{sessionStorage.setItem('avw','1')}catch{}$('avw').hidden=true};
$('ics').onclick=()=>{const f=cfg.freq,h=hoje().replace(/-/g,'');baixa(new Blob([['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//BOCA do Leao//PT','BEGIN:VEVENT','UID:resumo@bocadoleao.com','DTSTAMP:'+h+'T000000Z','DTSTART:'+ini(f).replace(/-/g,'')+'T123000','DURATION:PT10M','RRULE:'+FQ[f][2],'SUMMARY:BOCA do Leão: enviar resumo no WhatsApp','DESCRIPTION:https://bocadoleao.com/','URL:https://bocadoleao.com/','BEGIN:VALARM','ACTION:DISPLAY','DESCRIPTION:BOCA do Leão','TRIGGER:PT0M','END:VALARM','END:VEVENT','END:VCALENDAR',''].join('\\r\\n')],{type:'text/calendar'}),'boca-do-leao-lembrete.ics');$('freM').textContent='Abra o arquivo baixado para incluir o lembrete na sua agenda.'};
$('ind').onclick=async()=>{const b=$('ind'),a=cfg.indicadoresEm;b.disabled=true;$('indM').textContent='Buscando os dados mais recentes…';try{const x=await fetch('dados.js?'+Date.now(),{cache:'no-store'});if(!x.ok)throw 0;const t=await x.text(),n=JSON.parse(t.slice(t.indexOf('=')+1).trim().replace(/;$/,''));LOCAL.renova(n);$('indM').textContent=n.indicadoresEm>a?`Atualizado: cotações de ${dt(n.indicadoresEm)}.`:`Você já está com os dados mais recentes: cotações de ${dt(n.indicadoresEm)}, verificadas em ${dt(n.proventosEm)}. O site consulta o Fundamentus todos os dias, por volta das 12h.`}catch{$('indM').textContent='Não consegui buscar os dados agora. Confira a internet e tente de novo.'}b.disabled=false};
try{$('apresentacao').open=localStorage.getItem('boca-apr')!=='0'}catch{}$('apresentacao').addEventListener('toggle',()=>{try{localStorage.setItem('boca-apr',$('apresentacao').open?'1':'0')}catch{}});
document.querySelector('nav a').onclick=()=>{$('apresentacao').open=true};''')
i=s.index(" const m=location.hostname.match(");j=s.index("\n",i)
s=s[:i]+" try{if(/[?&]dono\\b/.test(location.search))localStorage.setItem('boca-dono','1');$('atu').href='https://github.com/lchcardoso-ux/agf-do-leo/actions/workflows/atualizar.yml';$('atu').hidden=!localStorage.getItem('boca-dono')}catch{}"+s[j:]
open('index.html','w',encoding='utf-8').write(s)
p=open('atualizar.py',encoding='utf-8').read()
o="    if url and HOJE.weekday() == 0:\n"
assert p.count(o)==1
p=p.replace(o,"""    # AVISO_FREQ: diaria, semanal (segunda, padrão) ou mensal (dia 1). Rodar à mão sempre envia.
    freq = (os.environ.get('AVISO_FREQ') or 'semanal').lower()
    hora = {'diaria': True, 'semanal': HOJE.weekday() == 0, 'mensal': HOJE.day == 1}.get(freq, False)
    if url and (hora or os.environ.get('GITHUB_EVENT_NAME') == 'workflow_dispatch'):
""").replace('Mensagem semanal enviada.','Mensagem enviada.').replace('A mensagem semanal falhou:','A mensagem falhou:')
open('atualizar.py','w',encoding='utf-8').write(p)
