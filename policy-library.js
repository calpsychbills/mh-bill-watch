(() => {
"use strict";
const root=document.getElementById("research"), q=document.getElementById("researchQuery"), category=document.getElementById("researchCategory"), status=document.getElementById("researchStatus"), list=document.getElementById("researchResults"), count=document.getElementById("researchCount");
if(!root||!q||!category||!status||!list||!count)return;
let sources=[], publications=[], implementation=[], briefs=[], loaded=false, loading=false, selectedBill=null;
const TOPIC_GROUPS=[["Healthcare access and financing","Medi-Cal|medicaid;Reimbursement|billing|payment|claims|pps;Parity;Insurance|coverage|health plans;Network adequacy|network standards|timely access;FQHCs|fqhc|community health centers|federally qualified health centers|rhc|rhcs"],["Professional practice","Psychology|psychologist|psychologists|psychological associate|psychological associates;Licensure|licensing|license;Supervision|supervised;Workforce|staffing|shortages;Scope of practice;Training|certification|credentialing"],["Behavioral health systems","BHSA|behavioral health services act|proposition 1;CalAIM;BH-CONNECT;CARE Court|care act;988|lifeline;Crisis services|crisis;Integrated care|integrated behavioral health|primary care|data exchange|care coordination"],["Population health","Youth|children|child|adolescent|adolescents|teen|teens;Older adults|aging|seniors;Veterans|veteran;Disability|disabilities|neurodevelopmental;Racial equity|health equity|racial disparities|ethnic disparities|racial;LGBTQ+ health|lgbtq|lgbt|gender identity|sexual orientation;Rural health|rural"],["Clinical and emerging issues","Trauma|traumatic|aces|adverse childhood experiences;Suicide prevention|suicide|self-harm;Substance use|addiction|opioid|overdose|alcohol;Serious mental illness|severe mental illness|smi|psychosis|schizophrenia;Chronic pain|pain management;AI|artificial intelligence|chatbot|chatbots;Telehealth|telemedicine|telepsychology"],["Social and legal systems","Housing;Homelessness|homeless|unhoused;Diversion|justice-involved;Civil rights|discrimination|nondiscrimination;Involuntary treatment|involuntary commitment|conservatorship;Privacy|confidentiality|hipaa;Employment|workplace|labor|vocational"]];
const node=(tag,text,cls)=>{const e=document.createElement(tag);if(text)e.textContent=text;if(cls)e.className=cls;return e};
function safeUrl(value){try{const u=new URL(value);return u.protocol==="https:"&&!u.username&&!u.password?u.href:null}catch{return null}}
function normTopic(v){return " "+String(v||"").toLowerCase().replace(/[^a-z0-9]+/g," ").trim()+" "}
function topicMatch(v,terms){return terms.some(t=>normTopic(v).includes(normTopic(t)))}
function sourceText(s){return [s.name,s.focus,s.category].join(" ")}
function publicationText(p){return [p.title,p.summary,...p.topics,...(p.related_bills||[]).map(b=>b.title+" "+b.rationale)].join(" ")}
function implementationText(p){return [p.title,p.scope,p.summary,p.watch,...p.milestones.map(m=>m.description)].join(" ")}
function briefText(b){return [b.title,b.question,b.summary,...b.unknowns,...b.observations.map(o=>o.text)].join(" ")}
function render(){
 const terms=q.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
 const matches=sources.filter(s=>(!category.value||s.category===category.value)&&(!status.value||s.status===status.value)&&terms.every(t=>[s.name,s.focus,s.category,s.url].join(" ").toLowerCase().includes(t)));
 list.replaceChildren();
 count.textContent=matches.length+" of "+sources.length+" sources · "+matches.filter(s=>s.status==="source-checked").length+" source-checked";
 if(!matches.length){list.append(node("p","No sources match these filters.","empty"));return}
 for(const s of matches){
 const card=node("article","","policyCard");card.id="topic-source-"+sources.indexOf(s);
 const meta=node("div","","policyMeta");
 meta.append(node("span",s.category),node("span",s.status==="source-checked"?"Source checked":"Candidate — not checked",s.status==="source-checked"?"policyChecked":""));
 card.append(meta);
 const h=node("h3"),url=safeUrl(s.url);
 if(url){const a=node("a",s.name);a.href=url;a.target="_blank";a.rel="noopener noreferrer";h.append(a)}else h.textContent=s.name;
 card.append(h,node("p",s.focus),node("p",s.checked_on?"Source page checked "+s.checked_on+(s.verification_scope?" · "+s.verification_scope.replaceAll("-"," "):"")+" · Suggested review: "+s.cadence:"Suggested review: "+s.cadence+" · Link awaiting validation","note"));
 list.append(card);
 }
}
const pubQuery=document.getElementById("publicationQuery"),pubResults=document.getElementById("publicationResults"),pubCount=document.getElementById("publicationCount");
function renderPublications(){
 if(!pubQuery||!pubResults||!pubCount)return;
 const terms=pubQuery.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
 const type=document.getElementById("publicationType").value,geo=document.getElementById("publicationGeography").value;
 const matches=publications.filter(p=>(!type||p.type===type)&&(!geo||p.geography===geo)&&(!selectedBill||(p.related_bills||[]).some(b=>b.session===selectedBill.session&&b.bill_id===selectedBill.id))&&terms.every(t=>[p.title,p.publisher,p.summary,p.type,...p.topics,...(p.related_bills||[]).map(b=>b.number+" "+b.title+" "+b.session)].join(" ").toLowerCase().includes(t)));
 const banner=document.getElementById("researchBillFilter");banner.hidden=!selectedBill;
 document.getElementById("researchBillLabel").textContent=selectedBill?"Related to "+selectedBill.number+" · "+selectedBill.session:"";
 pubCount.textContent=matches.length+" of "+publications.length;
 pubResults.replaceChildren();
 if(!matches.length){pubResults.append(node("p",selectedBill?"No reviewed contextual connections yet. This does not mean that no relevant research exists.":"No publications match.","empty"));return}
 for(const p of matches){
 const card=node("article","","publicationCard policyCard"),h=node("h3"),a=node("a",p.title);card.id="topic-publication-"+p.id;
 a.href=safeUrl(p.url);a.target="_blank";a.rel="noopener noreferrer";h.append(a);
 card.append(node("div",p.publisher+" · "+p.published+" · "+p.type+" · "+p.geography,"policyMeta"),h,node("p",p.summary),node("p","Limitations: "+p.limitations,"note"),node("p",p.review_scope+" · "+p.reviewed_on+" · "+p.topics.join(" · "),"note"));
 const links=(Array.isArray(p.related_bills)?p.related_bills:[]).filter(b=>b.relationship==="Topic context"&&safeUrl(b.url));
 if(links.length){const section=node("div","","policyConnections");section.append(node("h4","Related legislation — topic context"));for(const b of links){const row=node("div","","policyConnection");const link=node("a",b.number+" · "+b.session+" — "+b.title);link.href=safeUrl(b.url);link.target="_blank";link.rel="noopener noreferrer";row.append(link,node("p",b.rationale,"note"),node("p",b.source_label,"note"));section.append(row)}card.append(section)}
 pubResults.append(card);
 }
}
if(pubQuery)pubQuery.addEventListener("input",renderPublications);
for(const id of ["publicationType","publicationGeography"])document.getElementById(id).addEventListener("change",renderPublications);
document.getElementById("researchBillClear").addEventListener("click",()=>{selectedBill=null;pubQuery.value="";document.getElementById("publicationType").value=document.getElementById("publicationGeography").value="";if(loaded)renderPublications()});
document.addEventListener("click",e=>{const b=e.target.closest("[data-research-bill]");if(!b)return;selectedBill={id:b.dataset.researchBill,session:b.dataset.researchSession,number:b.dataset.researchNumber};pubQuery.value="";document.getElementById("publicationType").value=document.getElementById("publicationGeography").value="";document.getElementById("publicationResults").closest("details").open=true;document.getElementById("t-research").click();if(loaded){renderPublications();render();renderImplementation();renderBriefs()}requestAnimationFrame(()=>jumpTo("publicationResults"))});
const implQuery=document.getElementById("implementationQuery"),implResults=document.getElementById("implementationResults"),implCount=document.getElementById("implementationCount");
function renderImplementation(){
 const terms=implQuery.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
 const matches=implementation.filter(p=>terms.every(t=>[p.title,p.agency,p.scope,p.status,p.summary,p.watch].join(" ").toLowerCase().includes(t)));
 implCount.textContent=matches.length+" of "+implementation.length;implResults.replaceChildren();
 if(!matches.length){implResults.append(node("p","No implementation records match.","empty"));return}
 for(const p of matches){
 const card=node("article","","policyCard implementationCard");card.id="topic-implementation-"+p.id;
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
 card.append(source,node("p","Source checked "+p.checked_on+" · Rollout does not establish outcomes.","note"));
 for(const x of (p.resources||[])){if(!safeUrl(x.url))continue;const a=node("a",x.title);a.href=safeUrl(x.url);a.target="_blank";a.rel="noopener noreferrer";const wrap=node("p");wrap.append(a);card.append(wrap)}implResults.append(card);
 }
}
implQuery.addEventListener("input",renderImplementation);
const briefQuery=document.getElementById("briefQuery"),briefResults=document.getElementById("briefResults"),briefCount=document.getElementById("briefCount");
function renderBriefs(){
 const terms=briefQuery.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
 const matches=briefs.filter(b=>terms.every(t=>[b.title,b.question,b.summary,...b.unknowns].join(" ").toLowerCase().includes(t)));
 briefCount.textContent=matches.length+" of "+briefs.length;briefResults.replaceChildren();
 if(!matches.length){briefResults.append(node("p","No policy briefs match.","empty"));return}
 const refs=(pids=[],iids=[])=>[...pids.map(id=>publications.find(p=>p.id===id)).filter(Boolean).map(p=>({title:p.title,url:p.url})),...iids.map(id=>implementation.find(p=>p.id===id)).filter(Boolean).map(p=>({title:p.title,url:p.source_url}))];
 function addRefs(container,items){for(const item of items){if(!safeUrl(item.url))continue;const a=node("a",item.title);a.href=safeUrl(item.url);a.target="_blank";a.rel="noopener noreferrer";const li=node("li");li.append(a);container.append(li)}}
 for(const b of matches){
 const card=node("article","","policyCard briefCard");card.id="topic-brief-"+b.id;card.append(node("div","Editorial synthesis · reviewed "+b.reviewed_on,"policyMeta"),node("h3",b.title),node("p",b.question),node("p",b.summary));
 for(const ob of b.observations){const block=node("div","","policyConnections"),ul=node("ul","","note");block.append(node("p",ob.text));addRefs(ul,refs(ob.publication_ids,ob.implementation_ids));block.append(ul);card.append(block)}
 card.append(node("h4","Evidence gaps"));const unknown=node("ul");for(const u of b.unknowns)unknown.append(node("li",u));card.append(unknown,node("h4","Related research and implementation"));const links=node("ul","","note");addRefs(links,refs(b.publication_ids,b.implementation_ids));card.append(links,node("p","Curated editorial synthesis; not a systematic review or advocacy position.","note"));briefResults.append(card);
 }
}
briefQuery.addEventListener("input",renderBriefs);
// Each group owns one permanent panel. Opening a different group does not
// collapse or relocate any previous panel; topic clicks never call scrolling APIs.
const topicPanel=document.getElementById("researchTopicGroups"),topicGroups=[];
function jumpTo(id){
 const target=document.getElementById(id);if(!target)return;
 const details=target.closest("details");if(details)details.open=true;
 target.setAttribute("tabindex","-1");target.scrollIntoView({block:"start"});target.focus({preventScroll:true});
}
function appendLink(parent,label,url){const href=safeUrl(url);if(!href)return;const a=node("a",label);a.href=href;a.target="_blank";a.rel="noopener noreferrer";parent.append(node("p"));parent.lastElementChild.append(a)}
function recordDetail(g,x){
 const card=node("article","","policyCard");
 if(g==="Publications"){
 card.append(node("p",x.publisher+" · "+x.published+" · "+x.type+" · "+x.geography,"note"),node("p",x.summary),node("p","Limitations: "+x.limitations,"note"),node("p",x.review_scope+" · "+x.reviewed_on,"note"));
 appendLink(card,"Original publication",x.url);
 for(const b of x.related_bills||[]){card.append(node("p","Related legislation — topic context: "+b.number+" · "+b.session+" — "+b.title),node("p",b.rationale,"note"));appendLink(card,b.source_label||"Bill source",b.url)}
 }else if(g==="Implementation"){
 card.append(node("p",x.agency+" · "+x.scope+" · "+x.status,"note"),node("p",x.summary));
 for(const m of x.milestones.slice().sort((a,b)=>a.date.localeCompare(b.date))){card.append(node("p",m.date+" · "+m.kind+" — "+m.description));appendLink(card,"Milestone source",m.url)}
 card.append(node("p","What to watch: "+x.watch),node("p","Source checked "+x.checked_on+" · Rollout does not establish outcomes.","note"));appendLink(card,"Official implementation resource",x.source_url);for(const a of x.resources||[])appendLink(card,a.title,a.url);
 }else if(g==="Policy briefs"){
 card.append(node("p","Editorial synthesis · "+x.reviewed_on,"note"),node("p",x.question),node("p",x.summary));
 for(const ob of x.observations){card.append(node("p",ob.text));for(const id of ob.publication_ids||[]){const p=publications.find(y=>y.id===id);if(p)appendLink(card,p.title,p.url)}for(const id of ob.implementation_ids||[]){const p=implementation.find(y=>y.id===id);if(p)appendLink(card,p.title,p.source_url)}}
 card.append(node("h4","Evidence gaps"));const ul=node("ul");for(const u of x.unknowns)ul.append(node("li",u));card.append(ul,node("p","Curated editorial synthesis; not a systematic review or advocacy position.","note"));
 for(const id of x.publication_ids||[]){const p=publications.find(y=>y.id===id);if(p)appendLink(card,p.title,p.url)}for(const id of x.implementation_ids||[]){const p=implementation.find(y=>y.id===id);if(p)appendLink(card,p.title,p.source_url)}
 }else{
 card.append(node("p",x.category+" · "+(x.status==="source-checked"?"Source checked":"Candidate — not checked"),"note"),node("p",x.focus),node("p",x.checked_on?"Source page checked "+x.checked_on+" · "+(x.verification_scope||"Scope not recorded")+" · Suggested review: "+x.cadence:"Link awaiting validation · Suggested review: "+x.cadence,"note"));appendLink(card,"Visit source",x.url);
 }
 return card;
}
function renderGroup(group){
 const selection=group.selection,panel=group.panel;
 for(const b of group.buttons){const active=!!selection&&b.dataset.policyTopic===selection.label;b.setAttribute("aria-pressed",String(active));b.setAttribute("aria-expanded",String(active))}
 panel.hidden=!selection;if(!selection)return;
 panel.replaceChildren();const hero=node("div","","topicHero"),title=node("h2",selection.label),message=node("p");message.setAttribute("role","status");hero.append(node("div","Policy explorer","eyebrow"),title,message);panel.append(hero);
 if(!loaded){message.textContent=group.error?"Research unavailable. Reconnect and retry.":"Loading research…";if(group.error){const retry=node("button","Retry research","textbtn");retry.type="button";retry.addEventListener("click",load);panel.append(retry)}return}
 const terms=selection.terms,groups=[
 {label:"Policy briefs",rows:briefs.filter(b=>topicMatch(briefText(b),terms)),limit:1,meta:b=>"Editorial synthesis · "+b.reviewed_on,title:b=>b.title,summary:b=>b.summary},
 {label:"Implementation",rows:implementation.filter(p=>topicMatch(implementationText(p),terms)),limit:2,meta:p=>p.agency+" · "+p.status,title:p=>p.title,summary:p=>p.summary},
 {label:"Publications",rows:publications.filter(p=>topicMatch(publicationText(p),terms)),limit:2,meta:p=>p.publisher+" · "+p.published+" · "+p.type,title:p=>p.title,summary:p=>p.summary},
 {label:"Sources",rows:sources.filter(s=>topicMatch(sourceText(s),terms)),limit:2,meta:s=>s.status==="source-checked"?"Source checked":"Candidate — not checked",title:s=>s.name,summary:s=>s.focus}];
 const total=groups.reduce((n,g)=>n+g.rows.length,0);message.textContent=total?total+" matching resources · keyword matches, not verified topical coverage.":"No matching resources yet. This does not mean no relevant evidence exists.";
 for(const g of groups){
 if(!g.rows.length)continue;
 const section=node("section","","topicPreviewGroup");section.append(node("h3",g.label+" · "+g.rows.length));const results=node("div");
 function appendRow(x){
 const card=node("article","","topicPreviewCard"),more=node("details","","topicInlineRecord"),summary=node("summary"),copyText=node("span","","topicResultText"),icon=node("span",({"Policy briefs":"▤","Implementation":"✓","Publications":"▣","Sources":"◇"})[g.label],"topicResultIcon"),chevron=node("span","›","topicResultChevron");
 icon.setAttribute("aria-hidden","true");chevron.setAttribute("aria-hidden","true");copyText.append(node("span",g.meta(x),"note"),node("strong",g.title(x)),node("span",g.summary(x),"topicResultExcerpt"));summary.append(icon,copyText,chevron);more.append(summary);
 more.addEventListener("toggle",()=>{if(more.open&&more.children.length===1)more.append(recordDetail(g.label,x))});card.append(more);results.append(card)
 }
 if(g.rows.length>g.limit){const all=node("button","Show all "+g.rows.length+" "+g.label.toLowerCase(),"textbtn topicMore");all.type="button";all.setAttribute("aria-expanded","false");all.addEventListener("click",()=>{const expanded=all.getAttribute("aria-expanded")==="true";if(expanded){while(results.children.length>g.limit)results.lastElementChild.remove();all.textContent="Show all "+g.rows.length+" "+g.label.toLowerCase()}else{for(const x of g.rows.slice(g.limit))appendRow(x);all.textContent="Show fewer "+g.label.toLowerCase()}all.setAttribute("aria-expanded",String(!expanded))});section.append(all)}
 for(const x of g.rows.slice(0,g.limit))appendRow(x);section.append(results);panel.append(section)
 }
}
function renderTopicNavigator(){for(const group of topicGroups)renderGroup(group)}
function initTopicNavigator(){
 for(const [label,topics] of TOPIC_GROUPS){
 const row=node("div","","researchTopicGroup"),heading=node("h3",label),buttons=node("div","","researchTopicButtons"),panel=node("section","","topicStationaryPanel"),group={panel,buttons:[],selection:null,error:false};panel.id="topic-group-"+topicGroups.length;panel.hidden=true;panel.setAttribute("aria-label",label+" results");
 for(const entry of topics.split(";")){const terms=entry.split("|"),topic=terms[0],b=node("button",topic,"researchTopicButton");b.type="button";b.dataset.policyTopic=topic;b.setAttribute("aria-pressed","false");b.setAttribute("aria-expanded","false");b.setAttribute("aria-controls",panel.id);b.addEventListener("click",()=>{group.selection=group.selection&&group.selection.label===topic?null:{label:topic,terms};renderGroup(group);if(!loaded&&!loading)load()});buttons.append(b);group.buttons.push(b)}
 row.append(heading,buttons,panel);topicPanel.append(row);topicGroups.push(group)
 }
}
function renderFreshness(){
 const target=document.getElementById("researchFreshness");
 const date=new Date(), today=Date.UTC(date.getFullYear(),date.getMonth(),date.getDate()), cadence={daily:1,weekly:7,monthly:30,quarterly:90};
 const candidates=sources.filter(s=>s.status!=="source-checked").length;
 const directory=sources.filter(s=>s.status==="source-checked"&&(s.verification_scope||"").startsWith("directory-confirmed")).length;
 const earlier=sources.filter(s=>s.status==="source-checked"&&(!(s.verification_scope)||s.verification_scope.startsWith("Earlier source check"))).length;
 const direct=sources.length-candidates-directory-earlier;
 const due=sources.filter(s=>s.status==="source-checked"&&s.checked_on&&Date.parse(s.checked_on)+86400000*(cadence[s.cadence]||30)<=today).length;
 target.replaceChildren();
 const grid=node("div","","researchFreshnessGrid");
 for(const [label,n] of [["Direct check recorded",direct],["Directory confirmed",directory],["Earlier check, scope missing",earlier],["Unverified candidates",candidates]]){const item=node("div");item.append(node("strong",String(n)),node("span",label,"note"));grid.append(item)}
 target.append(grid,node("p",due+" checked entries have reached their suggested review interval. This does not mean their information is incorrect.","note"),node("p","Scope follow-up is required for directory-confirmed and earlier checks. Counts are calculated from the registry, not a live link scan.","note"));
}
async function load(){
 if(loaded||loading)return;loading=true;for(const group of topicGroups)group.error=false;renderTopicNavigator();count.textContent="Loading policy sources…";
 try{
 const res=await fetch("policy_sources.json",{cache:"no-cache"});if(!res.ok)throw Error("HTTP "+res.status);
 const data=await res.json();if(data.schema!==1||!Array.isArray(data.sources))throw Error("Invalid registry");
 sources=data.sources.filter(s=>s&&typeof s.name==="string"&&typeof s.focus==="string"&&typeof s.category==="string"&&safeUrl(s.url)&&["candidate","source-checked"].includes(s.status)).sort((a,b)=>(a.status==="candidate")-(b.status==="candidate")||a.name.localeCompare(b.name));
 for(const c of [...new Set(sources.map(s=>s.category))].sort()){const o=node("option",c);o.value=c;category.append(o)}
 publications=(Array.isArray(data.publications)?data.publications:[]).filter(p=>p&&safeUrl(p.url)&&["title","publisher","published","type","summary","limitations","review_scope","reviewed_on"].every(k=>typeof p[k]==="string")&&Array.isArray(p.topics)).sort((a,b)=>b.published.localeCompare(a.published));
 implementation=(Array.isArray(data.implementation)?data.implementation:[]).filter(p=>p&&safeUrl(p.source_url)&&["title","agency","scope","status","summary","watch","checked_on"].every(k=>typeof p[k]==="string")&&Array.isArray(p.milestones)&&p.milestones.every(m=>safeUrl(m.url)&&["date","kind","description"].every(k=>typeof m[k]==="string")));
 briefs=(Array.isArray(data.briefs)?data.briefs:[]).filter(b=>b&&typeof b.title==="string"&&typeof b.question==="string"&&typeof b.summary==="string"&&Array.isArray(b.observations)&&Array.isArray(b.unknowns));
 for(const [id,key] of [["publicationType","type"],["publicationGeography","geography"]]){const select=document.getElementById(id);for(const value of [...new Set(publications.map(p=>p[key]).filter(Boolean))].sort()){const opt=node("option",value);opt.value=value;select.append(opt)}}
 render();renderPublications();renderImplementation();renderBriefs();renderFreshness();loaded=true;renderTopicNavigator();
 }catch{count.textContent="Research directory unavailable. Try again when connected.";for(const group of topicGroups)group.error=true;renderTopicNavigator();if(pubCount)pubCount.textContent="Unavailable";implCount.textContent="Unavailable";briefCount.textContent="Unavailable";document.getElementById("researchFreshness").textContent="Freshness data unavailable";list.replaceChildren();const b=node("button","Retry","btn ghost");b.type="button";b.addEventListener("click",load);list.append(b)}
 finally{loading=false}
}
for(const e of [q,category,status])e.addEventListener(e===q?"input":"change",()=>{if(loaded)render()});
document.getElementById("researchClear").addEventListener("click",()=>{q.value=category.value=status.value="";if(loaded)render();q.focus()});
document.getElementById("t-research").addEventListener("click",load);
window.addEventListener("hashchange",()=>{if(location.hash==="#research")load()});
initTopicNavigator();
if(location.hash==="#research"||!root.hidden)load();
})();
