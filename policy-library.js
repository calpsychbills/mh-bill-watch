(() => {
"use strict";
const root=document.getElementById("research"), q=document.getElementById("researchQuery"), category=document.getElementById("researchCategory"), status=document.getElementById("researchStatus"), list=document.getElementById("researchResults"), count=document.getElementById("researchCount");
if(!root||!q||!category||!status||!list||!count)return;
let sources=[], publications=[], implementation=[], loaded=false, loading=false, selectedBill=null;
const node=(tag,text,cls)=>{const e=document.createElement(tag);if(text)e.textContent=text;if(cls)e.className=cls;return e};
function safeUrl(value){try{const u=new URL(value);return u.protocol==="https:"&&!u.username&&!u.password?u.href:null}catch{return null}}
function render(){
 const terms=q.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
 const matches=sources.filter(s=>(!category.value||s.category===category.value)&&(!status.value||s.status===status.value)&&terms.every(t=>[s.name,s.focus,s.category,s.url].join(" ").toLowerCase().includes(t)));
 list.replaceChildren();
 count.textContent=matches.length+" of "+sources.length+" sources · "+matches.filter(s=>s.status==="source-checked").length+" source-checked";
 if(!matches.length){list.append(node("p","No sources match these filters.","empty"));return}
 for(const s of matches){
 const card=node("article","","policyCard");
 const meta=node("div","","policyMeta");
 meta.append(node("span",s.category),node("span",s.status==="source-checked"?"Source checked":"Candidate — not checked",s.status==="source-checked"?"policyChecked":""));
 card.append(meta);
 const h=node("h3"),url=safeUrl(s.url);
 if(url){const a=node("a",s.name);a.href=url;a.target="_blank";a.rel="noopener noreferrer";h.append(a)}else h.textContent=s.name;
 card.append(h,node("p",s.focus),node("p",s.checked_on?"Source page checked "+s.checked_on+" · Suggested review: "+s.cadence:"Suggested review: "+s.cadence+" · Link awaiting validation","note"));
 list.append(card);
 }
}
const pubQuery=document.getElementById("publicationQuery"),pubResults=document.getElementById("publicationResults"),pubCount=document.getElementById("publicationCount");
function renderPublications(){
 if(!pubQuery||!pubResults||!pubCount)return;
 const terms=pubQuery.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
 const matches=publications.filter(p=>(!selectedBill||(p.related_bills||[]).some(b=>b.session===selectedBill.session&&b.bill_id===selectedBill.id))&&terms.every(t=>[p.title,p.publisher,p.summary,p.type,...p.topics,...(p.related_bills||[]).map(b=>b.number+" "+b.title+" "+b.session)].join(" ").toLowerCase().includes(t)));
 const banner=document.getElementById("researchBillFilter");banner.hidden=!selectedBill;
 document.getElementById("researchBillLabel").textContent=selectedBill?"Related to "+selectedBill.number+" · "+selectedBill.session:"";
 pubCount.textContent=matches.length+" of "+publications.length;
 pubResults.replaceChildren();
 if(!matches.length){pubResults.append(node("p",selectedBill?"No reviewed contextual connections yet. This does not mean that no relevant research exists.":"No publications match.","empty"));return}
 for(const p of matches){
 const card=node("article","","publicationCard policyCard"),h=node("h3"),a=node("a",p.title);
 a.href=safeUrl(p.url);a.target="_blank";a.rel="noopener noreferrer";h.append(a);
 card.append(node("div",p.publisher+" · "+p.published+" · "+p.type,"policyMeta"),h,node("p",p.summary),node("p","Limitations: "+p.limitations,"note"),node("p",p.review_scope+" · "+p.reviewed_on+" · "+p.topics.join(" · "),"note"));
 const links=(Array.isArray(p.related_bills)?p.related_bills:[]).filter(b=>b.relationship==="Topic context"&&safeUrl(b.url));
 if(links.length){const section=node("div","","policyConnections");section.append(node("h4","Related legislation — topic context"));for(const b of links){const row=node("div","","policyConnection");const link=node("a",b.number+" · "+b.session+" — "+b.title);link.href=safeUrl(b.url);link.target="_blank";link.rel="noopener noreferrer";row.append(link,node("p",b.rationale,"note"),node("p",b.source_label,"note"));section.append(row)}card.append(section)}
 pubResults.append(card);
 }
}
if(pubQuery)pubQuery.addEventListener("input",renderPublications);
document.getElementById("researchBillClear").addEventListener("click",()=>{selectedBill=null;pubQuery.value="";if(loaded)renderPublications()});
document.addEventListener("click",e=>{const b=e.target.closest("[data-research-bill]");if(!b)return;selectedBill={id:b.dataset.researchBill,session:b.dataset.researchSession,number:b.dataset.researchNumber};pubQuery.value="";document.getElementById("publicationResults").closest("details").open=true;document.getElementById("t-research").click();if(loaded)renderPublications()});
const implQuery=document.getElementById("implementationQuery"),implResults=document.getElementById("implementationResults"),implCount=document.getElementById("implementationCount");
function renderImplementation(){
 const terms=implQuery.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
 const matches=implementation.filter(p=>terms.every(t=>[p.title,p.agency,p.scope,p.status,p.summary,p.watch].join(" ").toLowerCase().includes(t)));
 implCount.textContent=matches.length+" of "+implementation.length;implResults.replaceChildren();
 if(!matches.length){implResults.append(node("p","No implementation records match.","empty"));return}
 for(const p of matches){
 const card=node("article","","policyCard implementationCard");
 const h=node("h3",p.title);
 card.append(node("div",p.agency+" · "+p.scope,"policyMeta"),h,node("p",p.status,"policyChecked"),node("p",p.summary));
 const timeline=node("ol","","implementationTimeline");
 for(const m of p.milestones.slice().sort((a,b)=>a.date.localeCompare(b.date))){
 const item=node("li"),link=node("a","Source");
 link.href=safeUrl(m.url);link.target="_blank";link.rel="noopener noreferrer";
 item.append(node("div",m.date+" · "+m.kind,"policyMeta"),node("p",m.description),link);timeline.append(item)
 }
 card.append(timeline,node("p","What to watch: "+p.watch,"note"));
 const source=node("a","Official implementation resource");source.href=safeUrl(p.source_url);source.target="_blank";source.rel="noopener noreferrer";
 card.append(source,node("p","Source checked "+p.checked_on+" · Rollout does not establish outcomes.","note"));implResults.append(card);
 }
}
implQuery.addEventListener("input",renderImplementation);
async function load(){
 if(loaded||loading)return;loading=true;count.textContent="Loading policy sources…";
 try{
 const res=await fetch("policy_sources.json",{cache:"no-cache"});if(!res.ok)throw Error("HTTP "+res.status);
 const data=await res.json();if(data.schema!==1||!Array.isArray(data.sources))throw Error("Invalid registry");
 sources=data.sources.filter(s=>s&&typeof s.name==="string"&&typeof s.focus==="string"&&typeof s.category==="string"&&safeUrl(s.url)&&["candidate","source-checked"].includes(s.status)).sort((a,b)=>(a.status==="candidate")-(b.status==="candidate")||a.name.localeCompare(b.name));
 for(const c of [...new Set(sources.map(s=>s.category))].sort()){const o=node("option",c);o.value=c;category.append(o)}
 publications=(Array.isArray(data.publications)?data.publications:[]).filter(p=>p&&safeUrl(p.url)&&["title","publisher","published","type","summary","limitations","review_scope","reviewed_on"].every(k=>typeof p[k]==="string")&&Array.isArray(p.topics)).sort((a,b)=>b.published.localeCompare(a.published));
 implementation=(Array.isArray(data.implementation)?data.implementation:[]).filter(p=>p&&safeUrl(p.source_url)&&["title","agency","scope","status","summary","watch","checked_on"].every(k=>typeof p[k]==="string")&&Array.isArray(p.milestones)&&p.milestones.every(m=>safeUrl(m.url)&&["date","kind","description"].every(k=>typeof m[k]==="string")));
 loaded=true;render();renderPublications();renderImplementation();
 }catch{count.textContent="Research directory unavailable. Try again when connected.";if(pubCount)pubCount.textContent="Unavailable";implCount.textContent="Unavailable";list.replaceChildren();const b=node("button","Retry","btn ghost");b.type="button";b.addEventListener("click",load);list.append(b)}
 finally{loading=false}
}
for(const e of [q,category,status])e.addEventListener(e===q?"input":"change",()=>{if(loaded)render()});
document.getElementById("researchClear").addEventListener("click",()=>{q.value=category.value=status.value="";if(loaded)render();q.focus()});
document.getElementById("t-research").addEventListener("click",load);
window.addEventListener("hashchange",()=>{if(location.hash==="#research")load()});
if(location.hash==="#research"||!root.hidden)load();
})();
