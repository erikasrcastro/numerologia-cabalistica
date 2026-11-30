/* Google Analytics 4: basic consent, local preference, no GTM or AdSense. */
(() => {
  "use strict";
  const ID = "G-GM4K1FV13K", KEY = "numerologia.analytics.consent.v1";
  const BASE = "/numerologia-cabalistica/";
  const pages = {"":"calculadora","como-calcular-numerologia-cabalistica/":"guia","significado-dos-numeros/":"biblioteca","numero-de-motivacao/":"motivacao","numero-de-impressao/":"impressao","numero-de-expressao/":"expressao","numero-de-destino/":"destino","numero-de-missao/":"missao","agentes/":"agentes","privacidade/":"privacidade"};
  const path = location.pathname.startsWith(BASE) ? location.pathname.slice(BASE.length).replace(/index\.html$/,"") : null;
  if (path===null || !Object.hasOwn(pages,path)) return;
  const page = pages[path], locationSafe = location.origin+BASE+path;
  let active = false, started = false, memorySeen = false, choice = null, pref = null;
  const allowed = new Set(["page_view","map_generated","interpretation_viewed","print_requested","calculation_viewed","library_viewed","agent_docs_viewed","guide_viewed"]);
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
  function choose(value){choice=value;try{localStorage.setItem(KEY,JSON.stringify({value,expires:Date.now()+180*86400000}));}catch(_){}if(value==="deny"){const was=started;active=false;window["ga-disable-"+ID]=true;if(was&&window.gtag)window.gtag("consent","update",{analytics_storage:"denied",ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied"});eraseCookies();if(was){location.reload();return;}}else start(); panel.hidden=true;toggle.focus();}
  const style=document.createElement("style");style.textContent=".num-privacy{box-sizing:border-box;max-width:980px;margin:18px auto;padding:16px;color:#172a23;background:#fffcf5;border:1px solid #d9d0bf;border-radius:9px;font:14px/1.55 system-ui,sans-serif}.num-privacy[hidden]{display:none!important}.num-privacy p{margin:0 0 10px}.num-privacy-actions{display:flex;gap:8px;flex-wrap:wrap}.num-privacy button,.num-privacy-toggle{font:600 14px system-ui,sans-serif;border:1px solid #24463b;border-radius:6px;background:#24463b;color:white;padding:10px 14px;cursor:pointer}.num-privacy a{color:#24463b;text-decoration:underline}.num-privacy-toggle{display:block;margin:12px auto 20px;background:transparent;color:#24463b}.num-privacy button:focus-visible,.num-privacy-toggle:focus-visible{outline:3px solid #a47731;outline-offset:3px}@media(max-width:1020px){.num-privacy{margin:16px}}@media print{.num-privacy,.num-privacy-toggle{display:none!important}}";document.head.appendChild(style);
  const panel=document.createElement("section");panel.className="num-privacy";panel.setAttribute("aria-label","Preferências de medição");panel.innerHTML='<p><strong>Medição de visitas (opcional)</strong></p><p>Com sua autorização, usamos o Google Analytics para medir visitas e ações gerais, como gerar um mapa ou solicitar impressão. Não enviamos os campos de nome, datas ou números pessoais nos eventos que criamos. O Google pode usar cookies e identificadores técnicos. Você pode recusar e continuar usando tudo gratuitamente. <a href="'+BASE+'privacidade/">Política de privacidade</a>.</p><div class="num-privacy-actions"><button type="button" data-choice="deny">Recusar medição</button><button type="button" data-choice="allow">Aceitar medição</button></div>';
  panel.hidden=choice!==null;
  const toggle=document.createElement("button");toggle.type="button";toggle.className="num-privacy-toggle";toggle.textContent="Preferências de privacidade e medição";toggle.setAttribute("aria-expanded",String(!panel.hidden));toggle.addEventListener("click",()=>{panel.hidden=!panel.hidden;toggle.setAttribute("aria-expanded",String(!panel.hidden));if(!panel.hidden)panel.querySelector("button").focus();});
  panel.addEventListener("click",e=>{const b=e.target.closest("button[data-choice]");if(b){choose(b.dataset.choice);toggle.setAttribute("aria-expanded","false");}});
  const main=document.querySelector("main");if(main)main.before(panel);else document.body.prepend(panel);document.body.appendChild(toggle);
  if(choice==="allow")start();
  window.addEventListener("storage",e=>{if(e.key===KEY)location.reload();});
  if(page==="calculadora"){
    const form=document.getElementById("form");if(form)form.addEventListener("submit",()=>{const before=document.querySelector("#cards article");queueMicrotask(()=>{const after=document.querySelector("#cards article");if(after&&after!==before&&!document.getElementById("erro")?.textContent){event("map_generated",form.querySelector('[name="modo"]:checked')?.value);}});},{capture:true});
    document.addEventListener("click",e=>{if(!(e.target instanceof Element))return;const b=e.target.closest("#cards button[data-k],#tabs button[data-k],#print-confirm");if(b){if(b.id==="print-confirm")event("print_requested");else event("interpretation_viewed",b.dataset.k);}});
  }
})();
