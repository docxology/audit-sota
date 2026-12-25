(() => {
  'use strict';
  const {fields, records, repo, commit, lean, authors, releases} = catalogueData;
  const $ = selector => document.querySelector(selector);
  const search = $('#search'), topic = $('#topic'), order = $('#order'), results = $('#results');
  const longHint=search.placeholder;
  new ResizeObserver(([entry])=>{
    search.placeholder=entry.contentRect.width<246 ? 'Search the catalogue' : longHint;
  }).observe(search);
  const elements = new Map();
  const scope=$('#scope'),release=$('#release'),arcs=$('#arcs');
  const level={
    get value(){return $('input[name=level]:checked').value;},
    set value(value){const radio=[...document.getElementsByName('level')].find(x=>x.value===String(value)); if(radio)radio.checked=true;}
  };
  const latest=$('#latest');
  latest.href='#release='+releases.at(-1).date;
  for(const date of [...releases].reverse())release.add(new Option(date.label+' · '+date.count,date.date));
  const {papers,edges} = paperData;
  const byId = new Map(records.map(r=>[r.id,r]));
  const related = new Map(records.map(r=>[r.id,[]]));
  for (const {a,b,reason,url} of edges) {
    related.get(a).push({id:b,reason,url});
    related.get(b).push({id:a,reason,url});
  }
  const style=fieldStyle;
  const svg = (id, size=16) => '<svg aria-hidden="true" width="'+size+'" height="'+size+'"><use href="#'+id+'"/></svg>';
  const dims=s=>s.replace(/(\d)\s*(?:x|×|\\times)\s*(?=\d)/gi,'$1×');
  const normalize=s=>dims(s.normalize('NFKD').toLowerCase()).replace(/[\u0300-\u036f]/g,'').replace(/[’‘]/g,"'").replace(/[–—‑−]/g,'-').replace(/[_\s{}]/g,'');
  const normName=s=>normalize(s).replace(/[.'-]/g,'');
  const names=Object.keys(authors);
  const credits=new Map(names.map(n=>[normName(n),n]));
  const groups = fields.map((name,i) => {
    const entries = records.filter(r => r.field === i);
    topic.add(new Option(name + ' ('+entries.length+')', i));
    return entries;
  });
  const refreshRail = makeRail({related,elements,byId,style});
  const reader = makeReader({style, related, byId, isolate, restoreList:restore});
  const ordered = [];
  for (let i=0; i < Math.max(...groups.map(g=>g.length)); ++i) {
    for (const group of groups) if (group[i]) ordered.push(group[i]);
  }
  // Keep the spread of topics while placing the immediate companions side by side.
  const overview = [];
  const seen = new Set();
  for (const {id} of ordered) {
    if (seen.has(id)) continue;
    for (const key of [id,...related.get(id).map(e=>e.id)]) {
      if (seen.has(key)) continue;
      overview.push(byId.get(key));
      seen.add(key);
    }
  }
  const mostLinked=[...records].sort((a,b)=>related.get(b.id).length-related.get(a.id).length);
  const index=new Map(records.map(r=>{
    const p=papers[r.id];
    const parts={
      Title:r.title, Field:fields[r.field]+' | '+style[r.field][0],
      Result:[r.summary,p.result,p.contribution].join(' | '),
      'Lean declaration':p.declarations.map(d=>d.name+' | '+d.description).join(' | '),
      Question:[p.question,...p.open].join(' | '),
      'Proof idea':p.idea, Directory:r.id
    };
    return [r.id,Object.entries(parts).map(([label,text])=>[label,normalize(text)])];
  }));
  $('#count').textContent = records.length + ' results';
  $('#areas').textContent = fields.length + ' fields';
  $('#lean').textContent = 'Lean ' + lean;
  $('#lean').href = repo + '/actions/workflows/lean.yml';
  const alphabetic = [...records].sort((a,b)=>a.title.localeCompare(b.title,'en',{numeric:true}));
  let matches = [], reading, selected, cluster, author;

  function isolate(id) {
    search.value=topic.value=order.value=scope.value=release.value='';
    author=null;
    cluster=selected=id;
    reading=false;
    arcs.checked=true;
    level.value='1';
    update();
    elements.get(id).querySelector('.row').focus({preventScroll:true});
    $('.matches').scrollIntoView({block:'start'});
  }

  function restore(address,y) {
    const hash = address.slice(1);
    const params = new URLSearchParams(hash);
    search.value = params.get('q') || '';
    for (const control of [topic, order, scope,release]) {
      control.value = params.get(control.id) || '';
      if (control.selectedIndex < 0) control.selectedIndex = 0;
    }
    level.value=/^[0-3]$/.test(params.get('level')) ? params.get('level') : '1';
    arcs.checked=params.get('arcs')!=='off';
    cluster=byId.has(params.get('group')) ? params.get('group') : null;
    author = !cluster && Object.hasOwn(authors,params.get('author')) ? params.get('author') : null;
    reading = params.get('view') === 'reading';
    const id = params.get('result') || hash;
    selected = byId.has(id) ? id : hash ? null : overview[0].id;
    update(true);
    if(y!=null) window.scrollTo(0,y);
    else if(hash && selected)elements.get(selected).scrollIntoView({block:'start'});
    else window.scrollTo(0,0);
  }

  function saveState() {
    const params = new URLSearchParams();
    if (author) params.set('author',author);
    if (release.value) params.set('release',release.value);
    if (cluster) params.set('group',cluster);
    if (scope.value) params.set('scope',scope.value);
    if (level.value!=='1') params.set('level',level.value);
    if (!arcs.checked) params.set('arcs','off');
    if (search.value) params.set('q', search.value);
    if (topic.value) params.set('topic', topic.value);
    if (order.value) params.set('order', order.value);
    if (reading) params.set('view','reading');
    if (selected) params.set('result',selected);
    history.replaceState({listY:scrollY}, '', '#' + (params.toString() || 'list'));
  }

  function row(r) {
    if (elements.has(r.id)) return elements.get(r.id);
    const [label,hue,glyph] = style[r.field];
    const el = document.createElement('article');
    el.id = r.id;
    el.style.setProperty('--tint', hue);
    el.innerHTML = '<h2><button type="button" class="row" aria-expanded="false">'+
      '<svg class="glyph" width="19" height="19" aria-hidden="true" viewBox="0 0 20 20">'+glyph+'</svg>'+
      '<span class="title"></span><span class="tag"></span><span class="expand">'+svg('plus',18)+
      svg('minus',18)+'</span></button></h2><div class="detail" hidden></div>';
    const toggle = el.querySelector('button'), content = el.querySelector('.detail');
    el.querySelector('.title').textContent = r.title;
    el.querySelector('.tag').textContent = label;
    el.querySelector('.tag').title = fields[r.field];
    content.id = 'details-' + r.id;
    toggle.setAttribute('aria-controls',content.id);
    toggle.onclick = () => {
      if (reading) { expand(el, content.hidden); refreshRail(r.id); return; }
      if (selected && selected !== r.id) {
        const previous = elements.get(selected);
        const start = toggle.getBoundingClientRect().top;
        expand(previous,false);
        const end = toggle.getBoundingClientRect().top;
        // Keep a clicked row under the pointer if the preceding summary folds away.
        if (end < start) window.scrollBy(0, end-start);
      }
      selected = content.hidden ? r.id : null;
      expand(el, !!selected);
      saveState();
      refreshRail(selected);
      if (selected) reveal(el);
    };
    const evidence=document.createElement('div');
    evidence.className='context-line';
    evidence.hidden=true;
    content.before(evidence);
    elements.set(r.id,el);
    return el;
  }
  function reveal(el) {
    const bounds = el.getBoundingClientRect();
    if (bounds.top < $('.tools').offsetHeight + 12 || bounds.bottom > innerHeight - 10) {
      el.scrollIntoView({block:'nearest'});
    }
  }
  function populate(el) {
    const r = byId.get(el.id);
    const content = el.querySelector('.detail');
    const p = document.createElement('p');
    const parts = r.summary.split(/\$\x60([^\x60]+)\x60\$/g);
    parts.forEach((part,i) => {
      if (i%2 === 0) { p.append(part); return; }
      const span = document.createElement('span');
      span.className = 'formula';
      if (window.katex) {
        katex.render(part, span, {throwOnError:false, trust:false});
      } else span.textContent = part;
      p.append(span);
    });
    const paper = papers[r.id];
    const extra = document.createElement('div');
    extra.className='drill';
    const open = (name,key)=>{
      const b=document.createElement('button');
      b.textContent=name;
      b.setAttribute('aria-haspopup','dialog');
      if(key==='related') b.insertAdjacentHTML('afterbegin',svg('nodes',15));
      b.onclick=()=>reader.show(r.id,key);
      extra.append(b);
    };
    open('Read result','result');
    open('Lean '+paper.declarations.length,'lean');
    open('Questions','questions');
    if (related.get(r.id).length) open('Related '+related.get(r.id).length,'related');
    const actions = document.createElement('div');
    actions.className = 'actions';
    const folder = 'problems/' + r.id + '/';
    for (const [text, path] of [
      ['Paper PDF', folder+r.id+'.pdf'],
      ['Guide', folder+'GUIDE.pdf'],
    ]) {
      const link = document.createElement('a');
      link.href = path;
      link.target = '_blank';
      link.rel = 'noopener';
      link.textContent = text;
      link.insertAdjacentHTML('beforeend',svg('external',11));
      actions.append(link);
    }
    const page=document.createElement('a');
    page.href='research/'+r.id+'/index.html';
    page.textContent='Full page';
    actions.append(page);
    const copy = document.createElement('button');
    copy.className = 'copy';
    copy.setAttribute('aria-label','Copy link to this result');
    copy.setAttribute('aria-live','polite');
    copy.innerHTML = svg('link',17) + '<span>Copy link</span>';
    copy.onclick = async () => {
      const url=new URL(page.href);
      if(!url.protocol.startsWith('file'))url.pathname=url.pathname.replace(/index\.html$/,'');
      try {
        await navigator.clipboard.writeText(url.href);
        copy.classList.add('copied');
        copy.lastElementChild.textContent = 'Copied';
        setTimeout(()=>{ copy.classList.remove('copied'); copy.lastElementChild.textContent = 'Copy link'; }, 1800);
      } catch {
        prompt('Link to this result', url.href);
      }
    };
    actions.append(copy);
    content.append(p,extra,actions);
    enrichment(el);
  }
  function enrichment(el) {
    const detail=el.querySelector('.detail');
    if (+level.value<2 || detail.querySelector('.declarations')) return;
    const paper=papers[el.id];
    const d=document.createElement('div');
    d.className='declarations';
    for (const item of paper.declarations) {
      const a=document.createElement('a');
      a.textContent=item.description;
      a.href=repo+'/blob/'+commit+'/problems/'+el.id+'/'+item.path;
      a.target='_blank';
      a.rel='noopener';
      const code=document.createElement('code');
      code.textContent=item.name;
      a.append(code);
      d.append(a);
    }
    const cmd=document.createElement('pre');
    cmd.textContent=paper.command;
    d.append(cmd);
    detail.querySelector('.drill').before(d);
  }
  function expand(el, open) {
    const detail = el.querySelector('.detail');
    if (open && !detail.hasChildNodes()) populate(el);
    else if (open) enrichment(el);
    el.querySelector('button').setAttribute('aria-expanded', String(open));
    detail.hidden = !open;
    el.classList.toggle('open',open);
  }
  function update(initial=false) {
    const q=search.value.trim();
    const exact=credits.get(normName(q));
    const input=dims(q).split(/\s+/).filter(Boolean).map(normalize);
    const tokens=exact?[]:input;
    const values=cluster ? [byId.get(cluster),...related.get(cluster).map(x=>byId.get(x.id))] :
      order.value==='field' ? records : order.value==='az'?alphabetic : order.value==='links'?mostLinked:overview;
    const showRelated = scope.value==='related' || scope.value==='both';
    const showQuestions = scope.value==='questions' || scope.value==='both';
    const activeName=author||exact;
    const hits=new Map();
    const find=(r,terms)=>terms.every(t=>index.get(r.id).some(([,s])=>s.includes(t)));
    const eligible=r=>(!author||authors[author].includes(r.id))&&(!topic.value||r.field===Number(topic.value))&&
      (!release.value||r.date===release.value)&&(!showRelated||related.get(r.id).length)&&(!showQuestions||papers[r.id].open.length);
    matches=values.filter(r=>eligible(r)&&(!exact||authors[exact].includes(r.id))&&find(r,tokens));
    if(q&&!exact){
      for(const r of matches) {
        const fields=index.get(r.id).filter(([,s])=>tokens.some(t=>s.includes(t)));
        const hit=fields.find(([,s])=>tokens.every(t=>s.includes(t)));
        hits.set(r.id,hit?hit[0]:fields.map(([label])=>label).slice(0,3).join(' · '));
      }
    }
    const hints=$('#suggestions');
    hints.replaceChildren();
    hints.hidden=true;
    if(q&&!author){
      const suggested=exact?[exact]:normName(q).length>=3?names.filter(n=>normName(n).includes(normName(q))).slice(0,5):[];
      if(suggested.length){
        hints.hidden=false;
        for(const name of suggested){
          const item=document.createElement('button');
          item.textContent=name+' · '+authors[name].length+' related';
          item.onclick=()=>{search.value='';author=name;cluster=selected=null;update();};
          hints.append(item);
        }
      }
      if(exact){
        const mentions=values.filter(r=>eligible(r)&&find(r,input)&&!authors[exact].includes(r.id));
        if(mentions.length){
          const other=document.createElement('details');
          const cap=document.createElement('summary');
          cap.textContent='Other text matches · '+mentions.length;
          other.append(cap);
          for(const r of mentions){
            const entry=document.createElement('button');
            entry.textContent=r.title;
            entry.onclick=()=>reader.show(r.id);
            other.append(entry);
          }
          hints.append(other);
        }
      }
    }
    if (!matches.some(r=>r.id===selected)) selected=null;
    $('#field-name').textContent=topic.value?style[Number(topic.value)][0]:'All fields';
    $('#order-name').textContent=order.selectedOptions[0].text;
    const filtered=!!(author||cluster||topic.value||scope.value||release.value);
    const labels=[author,cluster?'Related papers':'',release.value?Publication.date(release.value):'',scope.value?scope.selectedOptions[0].text:''].filter(Boolean);
    $('#match-count').textContent=[...labels,matches.length+' of '+records.length+' results'].join(' · ');
    $('.matches').hidden=!(filtered||q);
    $('#reset').textContent=filtered?'Show all':'Clear search';
    const searchAll=$('#searchAll');
    searchAll.hidden=!filtered||!q;
    searchAll.textContent='Search all '+records.length+' results';
    $('#empty p').textContent=filtered?'No matches within this selection.':'No matching results. Try a different term.';
    $('#ledger').classList.toggle('arcs-on',arcs.checked);
    results.dataset.level=level.value;
    $('#options').classList.toggle('custom',!!scope.value || !!release.value || level.value!=='1' || !arcs.checked);
    $('#empty').hidden = matches.length > 0;
    $('#list').setAttribute('aria-pressed',String(!reading));
    $('#reading').setAttribute('aria-pressed',String(reading));
    results.classList.toggle('reading', reading);
    const fragment = document.createDocumentFragment();
    for (const r of matches) {
      const el = row(r);
      const context=el.querySelector('.context-line');
      context.replaceChildren();
      const source=activeName && paperData.evidence[activeName][r.id];
      if(source){
        const a=document.createElement('a');
        a.href=source.url;a.textContent=source.label+' ↗';a.rel='noopener';a.target='_blank';
        context.append(a);
      }
      if(hits.has(r.id)) context.append((source?' · ':'')+'Match in '+hits.get(r.id));
      context.hidden=!context.childNodes.length;
      expand(el,reading || r.id===selected);
      fragment.append(el);
    }
    results.replaceChildren(fragment);
    refreshRail(selected);
    if (!initial) {
      if (window.scrollY > $('header').offsetHeight) window.scrollTo(0,$('header').offsetHeight);
      saveState();
    }
  }
  search.oninput = topic.onchange = order.onchange = scope.onchange = release.onchange = () => {
    selected=null;
    update();
  };
  const settings=$('#settings'), options=$('#options');
  function settingsOpen(value) {
    settings.hidden=!value;
    options.setAttribute('aria-expanded',String(value));
  }
  options.onclick=()=>settingsOpen(settings.hidden);
  document.addEventListener('pointerdown',e=>{
    if (!settings.contains(e.target) && !options.contains(e.target)) settingsOpen(false);
  });
  document.addEventListener('focusin',e=>{
    if (!settings.contains(e.target) && !options.contains(e.target)) settingsOpen(false);
  });
  function displaySettings(next=reading){
    const line=$('.tools').getBoundingClientRect().bottom;
    // The 12px scroll margin can leave a sliver of the previous row visible.
    const anchor=[...results.children].find(el=>el.getBoundingClientRect().bottom>line+16);
    const offset=anchor?.getBoundingClientRect().top;
    if(next!==reading&&anchor)selected=anchor.id;
    reading=next;
    update(true);
    if(anchor) {
      const top=anchor.getBoundingClientRect().top;
      window.scrollBy(0,top-Math.max(offset,line-anchor.offsetHeight+30));
    }
    saveState();
  }
  $('#levels').onchange=arcs.onchange=()=>displaySettings();
  results.addEventListener('wheel',e=>{
    if(!e.altKey||e.ctrlKey||e.metaKey||!e.deltaY)return;
    e.preventDefault();
    level.value=Math.max(0,Math.min(3,Number(level.value)-Math.sign(e.deltaY)));
    displaySettings();
  },{passive:false});
  $('#defaults').onclick=()=>{
    scope.value=topic.value=order.value=release.value=search.value='';
    arcs.checked=true;
    level.value='1';
    selected=overview[0].id;
    cluster=author=null;
    reading=false;
    update();
    settingsOpen(false);
    options.focus();
  };
  $('#list').onclick=()=>displaySettings(false);
  $('#reading').onclick=()=>displaySettings(true);
  $('#reset').onclick=$('#searchAll').onclick=()=>{
    if(!cluster&&!author&&!topic.value&&!scope.value&&!release.value)search.value='';
    topic.value=scope.value=release.value='';
    cluster=author=selected=null;
    update();
    search.focus({preventScroll:true});
  };
  $('#up').onclick = () => {window.scrollTo(0,0); search.focus({preventScroll:true});};
  document.addEventListener('keydown', e=>{
    if (reader.dialog.open) return;
    if (!settings.hidden && e.key==='Escape') {
      settingsOpen(false);
      options.focus();
      return;
    }
    if (settings.contains(e.target)) return;
    if (e.altKey || e.metaKey || e.ctrlKey || e.isComposing || e.target.tagName === 'SELECT') return;
    if (e.key==='/' && e.target!==search) {e.preventDefault(); search.focus(); search.select(); return;}
    if (e.key==='Escape' && e.target!==search) {
      const current = e.target.closest('article') || elements.get(selected);
      if (current?.classList.contains('open')) {
        const button = current.querySelector('button');
        button.click();
        button.focus();
      }
    }
    if (e.key==='Enter' && (e.target===document.body || e.target===search)) {
      const record=byId.get(selected) || matches[0];
      if (record) {e.preventDefault();reader.show(record.id);}
      return;
    }
    if (e.key!=='ArrowDown' && e.key!=='ArrowUp') return;
    if (e.target===search && e.key==='ArrowUp') return;
    if (e.target!==search && !e.target.closest('article') && e.target!==document.body) return;
    const index = matches.findIndex(r=>r.id === e.target.closest('article')?.id);
    const start=index<0 ? (e.key==='ArrowDown'?-1:0) : index;
    const next = matches[(start+(e.key==='ArrowDown'?1:-1)+matches.length)%matches.length];
    if (next) {
      e.preventDefault();
      const button = elements.get(next.id).querySelector('button');
      button.focus({preventScroll:true});
      reveal(button);
    }
  });
  reader.route();
})();
