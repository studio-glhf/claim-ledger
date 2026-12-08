const LABEL={replicated:"Replicated",partially_replicated:"Partially replicated",not_reproduced:"Not reproduced",contradicted:"Contradicted",untested:"Untested"};
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const link=(u,t)=>{const a=el("a",null,t);a.href=u;a.rel="noopener";return a};
let data=[],collections={};
function render(){
  const q=document.getElementById("q").value.toLowerCase(),st=document.getElementById("st").value,col=document.getElementById("col").value;
  const rows=data.filter(c=>(!st||c.status===st)&&(!col||c.collection===col)&&(!q||JSON.stringify(c).toLowerCase().includes(q)));
  document.getElementById("count").textContent=rows.length+" of "+data.length+" claims";
  const list=document.getElementById("list");list.replaceChildren();const ci=document.getElementById("colintro");ci.replaceChildren();if(col&&collections[col]){ci.append(el("h2",null,collections[col].title),el("p","muted",collections[col].intro))}
  for(const c of rows){
    const card=el("article","card");card.id=c.id;
    const top=el("div","meta");top.append(el("span","pill "+c.status,LABEL[c.status])," ",...(c.collection==="landmark"?[el("span","pill untested","Landmark")," "]:[]),c.id+" · "+c.method+" · "+c.benchmark+" ");
    const pl=link("claims/"+c.id+".html","permalink");pl.className="meta";top.append(pl);
    card.append(top,el("h3",null,c.title));if(c.landmark_note){const ln=el("p","claim");ln.append(el("b",null,"Why this landmark matters: "),c.landmark_note);card.append(ln)}
    const cl=el("p","claim");cl.append(el("b",null,"Claim: "),c.claim+" ");cl.append(link(c.source.url,"("+c.source.label+")"));card.append(cl);
    const sm=el("p","claim");sm.append(el("b",null,"What independent attempts found: "),c.summary);card.append(sm);
    const indep=c.evidence.filter(e=>e.role==="independent_attempt"),adj=c.evidence.filter(e=>e.role!=="independent_attempt");
    card.append(el("p","evh","Independent attempts"));
    if(!indep.length){card.append(el("p","none","No independent attempt found."))}else{const ul=el("ul","ev");for(const e of indep){const li=el("li");li.append(link(e.url,e.label));ul.append(li)}card.append(ul)}
    if(adj.length){card.append(el("p","evh","Related evidence"));const ul=el("ul","ev");for(const e of adj){const li=el("li");li.append(link(e.url,e.label));ul.append(li)}card.append(ul)}
    if(c.checks){const ck=el("details","meta");ck.append(el("summary",null,"Task, setup and author-overlap notes"));const ul=el("ul","ev");for(const [k,v] of [["Task match",c.checks.task_match],["Setup",c.checks.setup],["Author overlap",c.checks.author_overlap]]){if(!v)continue;const li=el("li");li.append(el("b",null,k+": "),v);ul.append(li)}ck.append(ul);card.append(ck)}
    const bd=el("details","meta");bd.append(el("summary",null,"Embed this status badge"));bd.append(el("code",null,"[![Claim Ledger "+c.id+"](https://studio-glhf.github.io/claim-ledger/badges/"+c.id+".svg)](https://studio-glhf.github.io/claim-ledger/#"+c.id+")"));card.append(bd);
    card.append(el("p","meta","Last checked "+c.last_checked+". "+c.checked_by+"."));
    list.append(card);
  }
}
const qp=new URLSearchParams(location.search).get("collection");if(qp==="landmark")document.getElementById("col").value="landmark";
fetch("data.json").then(r=>r.json()).then(d=>{data=d.claims;collections=d.collections||{};document.getElementById("upd").textContent="Data updated "+d.updated+".";render()});
document.getElementById("q").addEventListener("input",render);
document.getElementById("st").addEventListener("change",render);
document.getElementById("col").addEventListener("change",()=>{const v=document.getElementById("col").value;history.replaceState(null,"",v?"?collection="+v:location.pathname);render()});
