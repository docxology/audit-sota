const PaperActions=(()=>{
  let active;
  const overlay=document.createElement('dialog');
  overlay.className='action-dialog';
  overlay.setAttribute('aria-labelledby','actionTitle');
  overlay.innerHTML=`<div class="action-shell"><div class="action-top"><h2 id="actionTitle"></h2><button aria-label="Close" autofocus>×</button></div><div class="action-content"></div></div>`;
  document.body.append(overlay);
  const body=overlay.querySelector('.action-content');
  overlay.querySelector('button').onclick=()=>overlay.close();
  overlay.onclick=e=>{if(e.target===overlay)overlay.close();};
  function show(name,html){
    overlay.querySelector('h2').textContent=name;
    body.innerHTML=html;
    overlay.showModal();
  }
  async function copy(btn,text){
    const old=btn.textContent;
    try {
      await navigator.clipboard.writeText(text);
      btn.textContent='Copied';
      btn.disabled=true;
      setTimeout(()=>{btn.textContent=old;btn.disabled=false;},1500);
    }catch{prompt('Copy this text',text);}
  }
  const info=document.getElementById('paper-info');
  if(info){
    const data=JSON.parse(info.textContent);
    active=()=>({data,r:data.record,p:data});
    const links=document.querySelectorAll('.jump-links a');
    const update=()=>{
      const y=document.querySelector('.jump-links').getBoundingClientRect().bottom+40;
      const current=[...links].reverse().find(a=>document.querySelector(a.hash).getBoundingClientRect().top<=y)||links[0];
      links.forEach(a=>a.setAttribute('aria-current',a===current?'location':'false'));
    };
    window.addEventListener('scroll',update,{passive:true});
    update();
  }
  const {citation,links,esc}=Publication;
  function cite(r,p,data,index){
    const decl=index!==''?p.declarations[Number(index)]:null;
    const {ref,bib}=citation(r,data,decl);
    show(decl?'Cite declaration':'Cite this result',`<div class="build-mode" role="group" aria-label="Citation format"><button aria-pressed="true">Text</button><button aria-pressed="false">BibTeX</button></div>
      <pre tabindex="0">${esc(ref)}</pre><div class="action-row"><button class="copy-citation">Copy citation</button><a download="${r.id}.bib" href="data:application/x-bibtex;charset=utf-8,${encodeURIComponent(bib+'\n')}">Download .bib</a></div>`);
    const pre=body.querySelector('pre'),cpy=body.querySelector('.copy-citation');
    const opts=body.querySelectorAll('.build-mode button');
    opts.forEach((b,i)=>b.onclick=()=>{
      opts.forEach(a=>a.setAttribute('aria-pressed',String(b===a)));
      pre.textContent=i?bib:ref;
    });
    cpy.onclick=()=>copy(cpy,pre.textContent);
  }
  document.addEventListener('click',e=>{
    const b=e.target.closest('button,a');
    if(!b || !active || !b.matches('[data-cite],[data-build],[data-copy-command],[data-discuss],[data-copy-link]'))return;
    const {data,r,p}=active();
    if(b.hasAttribute('data-cite'))cite(r,p,data,b.dataset.cite);
    if(b.hasAttribute('data-copy-link'))copy(b,links(r,data).permalink);
    if(b.hasAttribute('data-discuss')){
      e.preventDefault();
      show('Discuss this result',`<p>${esc(r.title)}</p><p>GitHub issues are public. You can edit the title and message before posting.</p><div class="action-row">${Publication.external(links(r,data).issue,'Discuss publicly on GitHub')}<button>Copy reference</button></div>`);
      body.querySelector('button').onclick=ev=>copy(ev.target,citation(r,data).ref);
    }
    const build=b.closest('.build');
    if(!build)return;
    if(b.hasAttribute('data-build')){
      build.querySelectorAll('[data-build]').forEach(o=>o.setAttribute('aria-pressed',String(o===b)));
      build.querySelectorAll('[data-cmd]').forEach(el=>el.hidden=el.dataset.cmd!==b.dataset.build);
    } else copy(b,build.querySelector('pre[data-cmd]:not([hidden]),[data-cmd]:not([hidden]) pre').textContent);
  });
  return {use:get=>{active=get;},copy};
})();
