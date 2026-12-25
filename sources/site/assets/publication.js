// Shared HTML for static pages and the in-catalogue reader.
const Publication = (()=>{
  const mathlib=typeof module==='undefined'?window.katex:require('./katex/katex.min.js');
  const esc=x=>String(x).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
  function external(url,label,cls='') {
    return `<a class="${cls}" href="${esc(url)}" target="_blank" rel="noopener">${esc(label)} ↗</a>`;
  }
  function math(tex,block) {
    const tag=block?'div':'span';
    const html=mathlib?mathlib.renderToString(tex,{trust:false,throwOnError:true,displayMode:block}):esc(tex);
    return `<${tag} class="${block?'display-math':'formula'}">${html}</${tag}>`;
  }
  function prose(raw,base,detail=false) {
    function inline(str) {
      const tokens=/\$\x60([^\x60]+)\x60\$|\*\*(.+?)\*\*|\[((?:[^\[\]\n]|\[[^\[\]\n]*\])+)\]\(((?:[^()\s]|\([^()]*\))+)(?: "[^"]*")?\)|\x60([^\x60]+)\x60|(?<![\p{L}*])\*([A-Za-z][A-Za-z -]{0,55})\x2a/gu;
      let at=0,out='';
      for(const m of str.matchAll(tokens)) {
        const [full,tex,bold,caption,path,code,em]=m;
        out+=esc(str.slice(at,m.index));
        if(tex) out+=math(tex,false);
        else if(bold) out+=`<strong>${inline(bold)}</strong>`;
        else if(caption) {
          const other=path.match(/^\.\.\/([\w-]+)\/$/);
          if(other) out+=`<a class="crossref" data-follow="${other[1]}" href="${detail?'research/':'../'}${other[1]}/index.html">${inline(caption)}</a>`;
          else {
            const url=new URL(path,base);
            if(!['https:','http:'].includes(url.protocol))throw Error('Unsupported reference');
            out+=`<a href="${esc(url.href)}" target="_blank" rel="noopener">${inline(caption)}</a>`;
          }
        } else out+=code?`<code>${esc(code)}</code>`:`<em>${esc(em)}</em>`;
        at=m.index+full.length;
      }
      return out+esc(str.slice(at));
    }
    const blocks=raw.split(/\x60{3}(math|text)\s*\n([\s\S]*?)\n\s*\x60{3}/g);
    let out='', list='';
    function endList(){ if(list)out+=`</li></${list}>`;list=''; }
    for(let i=0;i<blocks.length;i+=3){
      for(const part of blocks[i].split(/\n\s*\n|\n(?=(?:-|\d+\.) )/)){
        const s=part.trim();
        if(!s)continue;
        const marker=s.match(/^(-|\d+\.) /);
        if(marker){
          const tag=marker[1]==='-'?'ul':'ol';
          if(list!==tag){ endList();list=tag;out+=`<${tag}>`; }
          else out+='</li>';
          out+='<li>'+inline(s.slice(marker[0].length));
        } else {endList();out+='<p>'+inline(s)+'</p>';}
      }
      if(blocks[i+1])out+=blocks[i+1]==='math'?math(blocks[i+2],true):`<pre>${esc(blocks[i+2])}</pre>`;
    }
    endList();
    return out;
  }
  const date=iso=>new Date(iso+'T00:00:00Z').toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric',timeZone:'UTC'});
  function links(r,data){
    const {repo,commit,origin}=data;
    const base=repo+'/blob/'+commit+'/problems/'+r.id+'/';
    const permalink=origin+'/research/'+r.id+'/';
    const pdf=base+r.id+'.pdf';
    const directPDF=origin+'/problems/'+r.id+'/'+r.id+'.pdf';
    return {base,permalink,pdf,directPDF,guide:base+'GUIDE.pdf',readme:base+'README.md',
      notes:base+'lean/README.md',files:base.replace('/blob/','/tree/')+'lean/',
      issue:repo+'/issues/new?'+new URLSearchParams({title:'Discussion — '+r.title,body:`${r.title}\n${permalink}\n\n`})};
  }
  function citation(r,data,d) {
    const {base,pdf}=links(r,data);
    const url=d?base+d.path:pdf;
    const note='Git revision '+data.commit+(d?' · Lean declaration '+d.name:'');
    const tokens={
      'C^3':'$C^{3}$','B₃':'$B_{3}$','₂':'$_{2}$','±i√3':'$\\pm i\\sqrt{3}$','±1':'$\\pm 1$',
      '₁':'$_{1}$','≥':'$\\geq$','ν':'$\\nu$','×':'$\\times$','−':'$-$','2|Q|+2':'$2|Q|+2$',
      'F_sigma':'$F_{\\sigma}$','G_s':'$G_s$','W_1':'$W_1$','W_2':'$W_2$','W_3':'$W_3$',
      'à':'{\\\x60a}','ö':'{\\"o}','–':'--','’':"'",'·':'\\textperiodcentered{}'
    };
    const tex=s=>s.replace(/C\^3|B₃|±i√3|±1|2\|Q\|\+2|\b(?:F_sigma|G_s|W_[123])\b|[₁₂≥ν×−àö–’·%#&_${}]/gu,c=>tokens[c]??'\\'+c);
    const ref=`SOTA PROJECT. ${r.title}. ${date(r.date)}. ${note}. ${url}`;
    const bib=`@misc{sota-${r.id}${d?'-'+d.name.replace(/[^a-zA-Z0-9]/g,'-'):''},
  author = {{SOTA PROJECT}},
  title = {{${tex(r.title)}}},
  year = {${r.date.slice(0,4)}},
  date = {${r.date}},
  note = {${tex(note)}},
  url = {${url}}
}`;
    return {ref,bib};
  }
  function commands(r,p,data) {
    const {repo,commit}=data;
    const dir='sota-'+r.id;
    return {first:`git clone ${repo}.git ${dir} &&\ncd ${dir} &&\ngit checkout --detach ${commit} &&\n${p.command.replaceAll('\n',' &&\n')}`,
      existing:`test "$(git rev-parse HEAD)" = "${commit}" && (\n  ${p.command.replaceAll('\n',' &&\n  ')}\n)`};
  }
  function panel(type,r,p,data,related,detail=true){
    const {base,readme,notes,files}=links(r,data);
    const folder=(detail?'':'../../')+'problems/'+r.id+'/';
    const pdf=folder+r.id+'.pdf', guide=folder+'GUIDE.pdf';
    const text=s=>prose(s,base,detail);
    const section=(title,body,ref='')=>`<section><h3>${esc(title)}${ref}</h3>${body}</section>`;
    if(type==='result'){
      const full=`<details class="full"${detail?'':' open'}><summary>Full statement</summary>${text(p.result)}</details>`;
      const contribution=p.contribution?`<details class="contribution"><summary>Our contribution</summary>${text(p.contribution)}</details>`:'';
      return section('Result',text(r.summary)+full+contribution+`<div class="resources">${external(pdf,'Paper PDF')}${external(guide,'Guide')}<a href="${folder+r.id}.zip" download>Package ZIP ↓</a>${external(readme,'Project README')}</div>`)+
        section('Proof idea',text(p.idea),external(data.repo+'/blob/'+data.commit+'/'+p.ideaSource,'Proof outline'));
    }
    if(type==='questions'){
      const fromGuide=p.openSources[0]?.includes('/GUIDE.pdf');
      return section('Original question and context',text(p.question),external(readme,'Project README'))+
        (p.open.length?section('Further questions in the '+(fromGuide?'guide':'paper')+' · '+p.open.length,
          p.open.map((q,i)=>`<div class="further">${text(q)}${external((detail?'':'../../')+p.openSources[i],(fromGuide?'Guide':'Paper')+' · p. '+p.openSources[i].split('#page=')[1])}</div>`).join('')):'');
    }
    if(type==='lean'){
      const cmd=commands(r,p,data);
      return section('What Lean verifies',text(p.scope),external(notes,'Formalization notes'))+
        section('Lean declarations',p.declarations.map((d,i)=>`<div class="decl-row"><a class="declaration" href="${esc(base+d.path)}" target="_blank" rel="noopener"><span>${esc(d.description)} ↗</span><code>${esc(d.name)}</code></a><button class="decl-cite" data-cite="${i}" aria-label="Cite ${esc(d.name)}">Cite</button></div>`).join(''),external(files,'Source files'))+
        section('Verify in Lean '+data.lean,`<div class="build">
          <p>Install Git and ${external('https://lean-lang.org/install/','Lean with Elan')}. Start in a new directory to check this exact revision.</p>
          <div class="build-mode" role="group" aria-label="Build instructions">
          <button data-build="first" aria-pressed="true">First build</button><button data-build="existing" aria-pressed="false">Existing clone</button></div>
          <pre data-cmd="first">${esc(cmd.first)}</pre>
          <div data-cmd="existing" hidden><p>Run from the root of a clean clone. The build starts only if HEAD is ${data.commit.slice(0,10)}. If it differs, use First build in a new directory.</p><pre>${esc(cmd.existing)}</pre></div>
          <button class="subtle-action" data-copy-command>Copy commands</button></div>
          <p class="audit">${external(data.repo+'/actions/workflows/lean.yml','GitHub Actions')} The workflow builds new or changed Lean projects. Identical projects retain their previous verification.</p>`);
    }
    return section('Related papers',related.map(e=>{
      const href=detail?'research/'+e.id+'/':'../'+e.id+'/';
      const comp=`${detail?'':'../../'}catalogue.html#result=${r.id}&amp;compare=${e.id}`;
      return `<div class="related-item"><a href="${href}index.html" data-follow="${e.id}" class="jump">${esc(e.title)} <span>›</span></a><p>${esc(e.reason)}</p><div class="basis">${e.url?external(e.url,'Shared reference'):'Shared topic'} <a href="${comp}" data-pair="${e.id}">Compare</a></div></div>`;
    }).join(''),`<a href="${detail?'':'../../'}catalogue.html#group=${r.id}&amp;result=${r.id}" data-group="${r.id}">View together</a>`);
  }
  return {esc,prose,date,links,external,panel,citation,commands};
})();
if(typeof module!=='undefined')module.exports=Publication;
