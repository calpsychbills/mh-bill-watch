(() => {
"use strict";
const root=document.getElementById("research"), q=document.getElementById("researchQuery"), category=document.getElementById("researchCategory"), status=document.getElementById("researchStatus"), list=document.getElementById("researchResults"), count=document.getElementById("researchCount");
if(!root||!q||!category||!status||!list||!count)return;
let sources=[], loaded=false, loading=false;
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
async function load(){
 if(loaded||loading)return;loading=true;count.textContent="Loading policy sources…";
 try{
 const res=await fetch("policy_sources.json",{cache:"no-cache"});if(!res.ok)throw Error("HTTP "+res.status);
 const data=await res.json();if(data.schema!==1||!Array.isArray(data.sources))throw Error("Invalid registry");
 sources=data.sources.filter(s=>s&&typeof s.name==="string"&&typeof s.focus==="string"&&typeof s.category==="string"&&safeUrl(s.url)&&["candidate","source-checked"].includes(s.status)).sort((a,b)=>(a.status==="candidate")-(b.status==="candidate")||a.name.localeCompare(b.name));
 for(const c of [...new Set(sources.map(s=>s.category))].sort()){const o=node("option",c);o.value=c;category.append(o)}
 loaded=true;render();
 }catch{count.textContent="Research directory unavailable. Try again when connected.";list.replaceChildren();const b=node("button","Retry","btn ghost");b.type="button";b.addEventListener("click",load);list.append(b)}
 finally{loading=false}
}
for(const e of [q,category,status])e.addEventListener(e===q?"input":"change",()=>{if(loaded)render()});
document.getElementById("researchClear").addEventListener("click",()=>{q.value=category.value=status.value="";if(loaded)render();q.focus()});
document.getElementById("t-research").addEventListener("click",load);
window.addEventListener("hashchange",()=>{if(location.hash==="#research")load()});
if(location.hash==="#research"||!root.hidden)load();
})();
