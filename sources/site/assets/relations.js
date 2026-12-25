// The rail mirrors the displayed rows. It has no separate list or hidden ranking.
function makeRail({related, elements, byId, style}) {
  const list = document.querySelector('#results');
  const svg = document.querySelector('#rail');
  const toggle = document.querySelector('#arcs');
  const positions = new Map();
  const nodes = document.createElementNS(svg.namespaceURI,'g');
  const lines = document.createElementNS(svg.namespaceURI,'g');
  svg.append(nodes,lines);
  let hovered, keyboard, active, frame;
  let lit = [];
  function draw() {
    for (const el of lit) el.classList.remove('connected','tracing');
    lit = [];
    lines.replaceChildren();
    const id = hovered || keyboard || active;
    if (!positions.has(id) || !toggle.checked) return;
    const y = positions.get(id);
    const targets = related.get(id).filter(t=>positions.has(t.id));
    if (!targets.length) return;
    if(matchMedia('(max-width: 760px)').matches && targets.length>1){
      targets.sort((a,b)=>Math.abs(positions.get(a.id)-y)-Math.abs(positions.get(b.id)-y));
      targets.length=1;
    }
    const hue = style[byId.get(id).field][1];
    const el = elements.get(id);
    el.classList.add('tracing');
    lit.push(el);
    const width = svg.clientWidth;
    const arcs = [];
    for (const [i,t] of targets.sort((a,b)=>Math.abs(y-positions.get(a.id))-Math.abs(y-positions.get(b.id))).entries()) {
      const target = elements.get(t.id);
      lit.push(target);
      target.classList.add('connected');
      const y2 = positions.get(t.id);
      // Leave a little room between nested connections, also when rows are far apart.
      const length = Math.min(1,Math.abs(y-y2)/350);
      const x = 5+(width-10)*(.4+.45*length+.42*(i+1)/targets.length);
      const d = 'M5 '+y+' C'+x+' '+y+' '+x+' '+y2+' 5 '+y2;
      arcs.push('<path class="aura" d="'+d+'"/><path d="'+d+'"/><circle cx="5" cy="'+y2+'" r="2.6"/>');
    }
    arcs.push('<circle cx="5" cy="'+y+'" r="3.5"/>');
    lines.style.color = hue;
    lines.innerHTML = arcs.join('');
  }
  function geometry() {
    positions.clear();
    const marks = [];
    const offset = list.getBoundingClientRect().top;
    if (toggle.checked) for (const article of list.children) {
      const r = article.firstElementChild.getBoundingClientRect();
      const y = r.top + r.height/2 - offset;
      positions.set(article.id,y);
      if (related.get(article.id).length) marks.push('<circle cx="5" cy="'+y+'" r="1.9"/>');
    }
    nodes.innerHTML = marks.join('');
    draw();
  }
  function refresh(id) {
    active = id;
    if (!elements.get(hovered)?.isConnected) hovered = null;
    if (!elements.get(keyboard)?.isConnected) keyboard = null;
    cancelAnimationFrame(frame);
    frame=requestAnimationFrame(geometry);
  }
  list.addEventListener('pointerover',e=>{
    if (e.pointerType==='touch') return;
    const id=e.target.closest('article')?.id;
    if (id===hovered) return;
    hovered=id;
    draw();
  });
  list.addEventListener('pointerleave',()=>{hovered=null; draw();});
  list.addEventListener('focusin',e=>{
    keyboard=e.target.closest('article')?.id;
    if (e.target.matches(':focus-visible')) hovered=null;
    draw();
  });
  list.addEventListener('focusout',()=>{keyboard=null; draw();});
  new ResizeObserver(()=>refresh(active)).observe(list);
  return refresh;
}
