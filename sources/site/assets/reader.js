// A list, its open papers and a comparison have distinct browser history entries.
// Changing a tab only updates the current entry.
function makeReader({style,related,byId,isolate,restoreList}) {
  const data=catalogueData, {repo,commit}=data, {papers}=paperData;
  const dialog=document.querySelector('#reader'), el=id=>document.getElementById(id);
  const body=el('paperBody'), baseTitle=document.title;
  let id,tab,cache=new Map(),active,baseHash,depth=0;
  history.scrollRestoration='manual';
  PaperActions.use(()=>({data,r:byId.get(id),p:papers[id]}));
  const valid=(key,paper)=>['result','lean','questions'].includes(key)||(key==='related'&&related.get(paper).length);
  const hash=(target,key)=>'#'+new URLSearchParams({result:target,panel:key});
  const pairHash=(a,b)=>'#'+new URLSearchParams({result:a,compare:b||'choose'});
  function checkpoint(){
    if(active) active.y=body.scrollTop;
  }
  function changeTab(next,replace=true){
    checkpoint();
    tab=next;
    const record=byId.get(id);
    if(replace) history.replaceState(history.state,'',hash(id,tab));
    document.title=record.title+' · '+(tab==='lean'?'Lean':tab[0].toUpperCase()+tab.slice(1))+' · SOTA RESEARCH';
    for(const b of el('tabs').children)b.setAttribute('aria-pressed',String(b.dataset.key===tab));
    const key=id+'/'+tab;
    if(!cache.has(key)){
      const root=document.createElement('div');
      root.className='chapter';
      const edges=related.get(id).map(e=>({...e,title:byId.get(e.id).title}));
      root.innerHTML=Publication.panel(tab,record,papers[id],data,edges);
      cache.set(key,{root,y:0});
    }
    active=cache.get(key);
    dialog.classList.remove('compact-head');
    body.replaceChildren(active.root);
    body.scrollTop=active.y;
    if(active.y>60)dialog.classList.add('compact-head');
  }
  body.addEventListener('scroll',()=>{
    if(body.scrollTop<10)dialog.classList.remove('compact-head');
    else if(body.scrollTop>68)dialog.classList.add('compact-head');
  },{passive:true});
  function draw(target,key){
    checkpoint();
    id=target;
    const r=byId.get(id),p=papers[id],edges=related.get(id);
    const [field,hue]=style[r.field];
    dialog.style.setProperty('--tint',hue);
    el('back').hidden=depth<=1;
    el('discipline').textContent=field;
    el('paperTitle').textContent=r.title;
    el('openPage').href=`research/${id}/index.html`;
    el('tabs').replaceChildren();
    for(const [k,label,n] of [['result','Result'],['lean','Lean',p.declarations.length],['questions','Questions'],['related','Related',edges.length]]){
      if(k==='related'&&!n)continue;
      const b=document.createElement('button');
      b.dataset.key=k;
      b.textContent=label;
      if(n){const count=document.createElement('span');count.textContent=n;b.append(count);b.setAttribute('aria-label',label+' '+n);}
      b.onclick=()=>changeTab(k);
      el('tabs').append(b);
    }
    if(!dialog.open)dialog.showModal();
    changeTab(valid(key,id)?key:'result',false);
    if(depth>1)el('back').focus({preventScroll:true});
  }
  function push(target,next,cmp){
    if(!dialog.open){
      baseHash=location.hash;
      depth=0;
      history.replaceState({listY:scrollY},'',location.href);
      cache=new Map();
    }
    depth++;
    const state={baseHash,depth,target,panel:next,listY:history.state?.listY??scrollY};
    history.pushState(state,'',hash(target,next));
    draw(target,next);
    if(cmp)compare(target,cmp);
  }
  const link=(label,url)=>{
    const node=document.createElement('a');
    node.textContent=label;node.href=url;node.target='_blank';node.rel='noopener';
    return node;
  };
  const paired=makeComparison({byId,related,style,papers,repo,commit,link,
    prose:(parent,raw)=>parent.insertAdjacentHTML('beforeend',Publication.prose(raw,repo+'/',true)),
    onPair(a,b){
      history.replaceState(history.state,'',pairHash(a,b));
      document.title=byId.get(a).title+' vs '+byId.get(b).title+' · SOTA RESEARCH';
    },
    onClose(){if(history.state?.comparing)history.back();}
  });
  function compare(a,b){
    history.pushState({...history.state,comparing:true,panel:tab},'',pairHash(a,b));
    paired.show(a,b);
  }
  function show(target,key='result'){push(target,key);}
  el('back').onclick=()=>history.back();
  el('dismiss').onclick=()=>history.go(-depth);
  el('comparePaper').onclick=()=>compare(id);
  el('share').onclick=()=>PaperActions.copy(el('share').lastElementChild,location.href);
  dialog.addEventListener('cancel',e=>{e.preventDefault();history.go(-depth);});
  dialog.onclick=e=>{
    if(e.target===dialog){history.go(-depth);return;}
    const a=e.target.closest('a');
    if(!a||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
    if(a.dataset.follow&&byId.has(a.dataset.follow)){e.preventDefault();show(a.dataset.follow);}
    if(a.dataset.pair){e.preventDefault();compare(id,a.dataset.pair);}
    if(a.dataset.group){
      e.preventDefault();
      const anchor=id;
      dialog.close();
      active=null;
      depth=0;
      document.title=baseTitle;
      isolate(anchor);
    }
  };
  function route(){
    const params=new URLSearchParams(location.hash.slice(1));
    const target=params.get('result'), panel=params.get('panel'), cmp=params.get('compare');
    const state=history.state;
    document.querySelectorAll('.action-dialog[open],#equationDialog[open]').forEach(d=>d.close());
    if(!cmp&&paired.dialog.open)paired.dialog.close();
    if(byId.has(target)&&(cmp||valid(panel,target))){
      if(!state?.depth){
        // A shared deep link should close to that paper's row, even on a fresh visit.
        params.delete('panel');params.delete('compare');
        history.replaceState(null,'','#'+params);
        restoreList(location.hash);
        push(target,panel||'result',cmp);
      }else{
        if(!dialog.open||baseHash!==state.baseHash) restoreList(state.baseHash,state.listY);
        baseHash=state.baseHash;depth=state.depth;
        draw(target,panel||state.panel||'result');
        if(cmp)paired.show(target,cmp);
      }
      return;
    }
    const returning=dialog.open&&location.hash===baseHash;
    if(dialog.open)dialog.close();
    document.title=baseTitle;
    depth=0;
    active=null;
    if(returning){
      if(state?.listY!=null)window.scrollTo(0,state.listY);
    }else restoreList(location.hash,state?.listY);
    baseHash=location.hash;
  }
  addEventListener('popstate',route);
  return {route,show,dialog};
}
