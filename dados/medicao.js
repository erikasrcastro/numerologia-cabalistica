/* Google Analytics 4: basic consent, local preference, no GTM or AdSense. */
(() => {
  "use strict";
  const ID = "G-GM4K1FV13K", KEY = "numerologia.analytics.consent.v1";
  const BASE = "/numerologia-cabalistica/";
  const pages = {"":"calculadora","como-calcular-numerologia-cabalistica/":"guia","significado-dos-numeros/":"biblioteca","numero-de-motivacao/":"motivacao","numero-de-impressao/":"impressao","numero-de-expressao/":"expressao","numero-de-destino/":"destino","numero-de-missao/":"missao","agentes/":"agentes","privacidade/":"privacidade"};
  const path = location.pathname.startsWith(BASE) ? location.pathname.slice(BASE.length).replace(/index\.html$/,"") : null;
  if (path===null || !Object.hasOwn(pages,path)) return;
  const page = pages[path], pdfCampaign = page==="calculadora" && location.search==="?utm_source=pdf&utm_medium=qr&utm_campaign=mapa_numerologico", locationSafe = location.origin+BASE+path+(pdfCampaign?"?utm_source=pdf&utm_medium=qr&utm_campaign=mapa_numerologico":"");
  let active = false, started = false, memorySeen = false, choice = null, pref = null;
  const allowed = new Set(["page_view","map_generated","interpretation_viewed","print_requested","calculation_viewed","library_viewed","agent_docs_viewed","guide_viewed","share_requested","story_requested","story_download_requested","story_share_requested"]);
  const groups = new Set(["todos","motivacao","impressao","expressao","destino","missao"]);
  try { pref = JSON.parse(localStorage.getItem(KEY)); if(pref && Date.now()<pref.expires && ["allow","deny"].includes(pref.value)) choice=pref.value; } catch (_) {}
  window["ga-disable-"+ID] = choice!=="allow";
  function event(name, group) {
    if (!active || !allowed.has(name)) return;
    const params = {page_location: locationSafe, page_title: "Numerologia - "+page, content_group: page};
    if (groups.has(group)) params.analysis_type=group;
    window.gtag("event",name,params);
  }
  function start() {
    if (started || choice!=="allow") return;
    started=true; active=true; window["ga-disable-"+ID]=false;
    window.dataLayer=window.dataLayer||[];
    window.gtag=function(){window.dataLayer.push(arguments);};
    window.gtag("consent","default",{analytics_storage:"denied",ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied"});
    window.gtag("consent","update",{analytics_storage:"granted",ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied"});
    let ref=""; try {const u=new URL(document.referrer); if(["http:","https:"].includes(u.protocol)) ref=u.origin+"/";} catch (_) {}
    window.gtag("js",new Date());
    window.gtag("config",ID,{send_page_view:false,allow_google_signals:false,allow_ad_personalization_signals:false,allow_ad_user_data:false,page_location:locationSafe,page_referrer:ref,page_title:"Numerologia - "+page,content_group:page,cookie_prefix:"num",cookie_domain:"none",cookie_path:BASE,cookie_flags:"SameSite=Lax;Secure"});
    const tag=document.createElement("script"); tag.async=true; tag.referrerPolicy="no-referrer";tag.src="https://www.googletagmanager.com/gtag/js?id="+ID;document.head.appendChild(tag);
    event("page_view"); if(page==="guia")event("guide_viewed");if(page==="biblioteca")event("library_viewed");if(page==="agentes")event("agent_docs_viewed");
    if("IntersectionObserver" in window && page==="calculadora"){const el=document.getElementById("memoria");if(el){const ob=new IntersectionObserver(entries=>{if(active&&!memorySeen&&entries.some(e=>e.isIntersecting)){memorySeen=true;event("calculation_viewed");ob.disconnect();}},{threshold:0.1});ob.observe(el);}}
  }
  function eraseCookies(){try{for(const item of document.cookie.split(";")){const name=item.trim().split("=")[0];if(/^(num_|_num_)/.test(name)){for(const p of [BASE,"/"])document.cookie=name+"=; Max-Age=0; path="+p+"; SameSite=Lax; Secure";}}}catch(_){}}
  function choose(value){
    choice=value;
    try{localStorage.setItem(KEY,JSON.stringify({value,expires:Date.now()+180*86400000}));}catch(_){}
    if(value==="deny"){const was=started;active=false;window["ga-disable-"+ID]=true;if(was&&window.gtag)window.gtag("consent","update",{analytics_storage:"denied",ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied"});eraseCookies();if(was){location.reload();return;}}
    else start();
    closePanel();
  }
  const style=document.createElement("style");
  style.textContent=`
  .num-privacy{box-sizing:border-box;position:fixed;inset:auto 24px 24px auto;margin:0;width:min(460px,calc(100% - 32px));max-height:calc(100dvh - 32px);overflow:auto;padding:26px;color:#172a23;background:#fffcf5;border:1px solid #a78b57;border-top:4px solid #24463b;border-radius:14px;box-shadow:0 12px 48px #10191640;font:15px/1.55 system-ui,sans-serif;z-index:1000}
  .num-privacy:not([open]){display:none!important}.num-privacy:modal{inset:0;margin:auto}.num-privacy::backdrop{background:#10191670}
  .num-privacy h2{font:400 27px/1.2 Georgia,serif;margin:0 34px 12px 0;color:#172a23}.num-privacy p{margin:0 0 12px}
  .num-privacy .num-kicker{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:#805c27;font-weight:700}
  .num-privacy .num-privacy-note{font-size:13px;color:#46564e}
  .num-privacy-actions{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:18px 0 12px}
  .num-privacy-actions button{font:600 14px/1.35 system-ui,sans-serif;min-height:48px;border:1px solid #24463b;border-radius:7px;background:#24463b;color:white;padding:11px 12px;cursor:pointer}
  .num-privacy-actions button:hover{background:#17342a}.num-privacy a{color:#24463b;text-decoration:underline;text-underline-offset:3px}
  .num-privacy-close{position:absolute;top:12px;right:12px;width:36px;height:36px;border:0;border-radius:6px;background:transparent;color:#24463b;font:24px/1 system-ui,sans-serif;cursor:pointer}
  .num-privacy-toggle{display:block;margin:12px auto 20px;background:transparent;color:#24463b;border:1px solid #24463b;border-radius:6px;padding:10px 14px;min-height:44px;font:600 13px system-ui,sans-serif;cursor:pointer}
  .num-privacy button:focus-visible,.num-privacy-toggle:focus-visible,.num-privacy a:focus-visible{outline:3px solid #805c27;outline-offset:3px}
  @media(max-width:560px){.num-privacy{inset:auto 12px 12px 12px;width:auto;max-height:min(80dvh,520px);padding:20px}.num-privacy:modal{inset:auto 12px 12px 12px;margin:0}.num-privacy h2{font-size:24px}.num-privacy-actions{grid-template-columns:1fr}}
  @media print{.num-privacy,.num-privacy-toggle{display:none!important}}`;
  document.head.appendChild(style);
  const panel=document.createElement("dialog");panel.className="num-privacy";panel.id="num-consent-dialog";panel.setAttribute("aria-labelledby","num-consent-title");panel.setAttribute("aria-describedby","num-consent-description");panel.innerHTML='<button class="num-privacy-close" type="button" data-choice="deny" aria-label="Fechar e continuar sem medição">×</button><p class="num-kicker">Privacidade · Sua escolha</p><h2 id="num-consent-title" tabindex="-1">Ajude a melhorar a calculadora</h2><p id="num-consent-description">Com sua autorização, usamos o Google Analytics para entender quais conteúdos e recursos são mais úteis.</p><p class="num-privacy-note">Os eventos que criamos não incluem seu nome, datas ou resultados numerológicos. O Google pode usar cookies e identificadores técnicos. A medição é opcional.</p><div class="num-privacy-actions"><button type="button" data-choice="allow">Aceitar medição e continuar</button><button type="button" data-choice="deny">Continuar sem medição</button></div><p class="num-privacy-note"><a href="'+BASE+'privacidade/">Política de privacidade</a> · Todos os recursos continuam gratuitos.</p>';
  const toggle=document.createElement("button");toggle.type="button";toggle.className="num-privacy-toggle";toggle.textContent="Preferências de privacidade e medição";toggle.setAttribute("aria-controls",panel.id);toggle.setAttribute("aria-expanded","false");
  let returnFocus=null;
  function openPanel(modal=false){if(panel.open)return;returnFocus=document.activeElement;if(modal&&typeof panel.showModal==="function"){panel.showModal();panel.querySelector("h2").focus({preventScroll:true});}else if(typeof panel.show==="function"){const previous=document.activeElement;panel.show();if(previous&&typeof previous.focus==="function")previous.focus({preventScroll:true});}else panel.setAttribute("open","");toggle.setAttribute("aria-expanded","true");}
  function closePanel(){if(panel.open&&typeof panel.close==="function")panel.close();else panel.removeAttribute("open");toggle.setAttribute("aria-expanded","false");if(returnFocus&&returnFocus!==document.body&&returnFocus.isConnected)returnFocus.focus({preventScroll:true});}
  toggle.addEventListener("click",()=>{if(panel.open)closePanel();else openPanel(true);});
  panel.addEventListener("click",e=>{const b=e.target.closest("button[data-choice]");if(b)choose(b.dataset.choice);});
  panel.addEventListener("cancel",e=>{e.preventDefault();if(choice===null)choose("deny");else closePanel();});
  document.body.appendChild(panel);document.body.appendChild(toggle);
  // A compact, non-blocking first-visit popup avoids layout shifts and content gates.
  // Explicitly opening preferences uses the native modal, with keyboard focus restored on close.
  if(choice===null)openPanel(false);
  if(choice==="allow")start();
  window.addEventListener("storage",e=>{if(e.key===KEY)location.reload();});
  if(page==="calculadora"){
    const form=document.getElementById("form");if(form)form.addEventListener("submit",()=>{const before=document.querySelector("#cards article");queueMicrotask(()=>{const after=document.querySelector("#cards article");if(after&&after!==before&&!document.getElementById("erro")?.textContent){event("map_generated",form.querySelector('[name="modo"]:checked')?.value);}});},{capture:true});
    document.addEventListener("click",e=>{if(!(e.target instanceof Element))return;const story=e.target.closest("#story-generate,#story-download,#story-share");if(story){event(story.id==="story-generate"?"story_requested":story.id==="story-download"?"story_download_requested":"story_share_requested");return;}const share=e.target.closest("#share-native,#share-wa,#share-fb,#share-copy");if(share){event("share_requested");return;}const b=e.target.closest("#cards button[data-k],#tabs button[data-k],#print-confirm");if(b){if(b.id==="print-confirm")event("print_requested");else event("interpretation_viewed",b.dataset.k);}});
  }
})();
