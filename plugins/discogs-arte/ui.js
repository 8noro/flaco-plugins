(()=>{
 const BASE='/_plugins/discogs-arte',img=u=>BASE+'/img?url='+encodeURIComponent(u);
 const DESTINOS=[['cover','Portada'],['back','Contraportada'],['sleeve','Funda interior A'],['sleeve2','Funda interior B'],['center','Centro del vinilo A'],['center2','Centro del vinilo B'],['disc','Galleta entera']];
 const MARCA='<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="23" fill="#0b0a0e" stroke="rgba(255,255,255,.12)"/><circle cx="24" cy="24" r="14.3" fill="none" stroke="rgba(255,255,255,.1)"/><circle class="dg-ac" cx="24" cy="24" r="8.2"/><circle class="dg-hole" cx="24" cy="24" r="1.7"/></svg>';
 const CSS=`
.dg-ov,.dg-btn{--dg-bg:var(--bg,#131018);--dg-s1:var(--s1,#1b1722);--dg-s2:var(--s2,#262030);--dg-s3:var(--s3,#342c40);--dg-tx:var(--tx,#f5f1f9);--dg-mu:var(--mu,#a69cb3);--dg-a:var(--accent,#8f8bff);--dg-ink:#14101c;--dg-spring:cubic-bezier(.34,1.56,.64,1);font-family:"Segoe UI",system-ui,-apple-system,Roboto,"Helvetica Neue",Arial,sans-serif}
.dg-ov{position:fixed;inset:0;z-index:2147483000;background:var(--dg-bg);color:var(--dg-tx);overflow:auto;overscroll-behavior:contain;text-align:left}
.dg-ov *{box-sizing:border-box}
.dg-ov button{font-family:inherit}
.dg-head{position:absolute;inset:0 0 auto;height:560px;pointer-events:none;background:linear-gradient(color-mix(in srgb,var(--dg-a) 42%,transparent),color-mix(in srgb,var(--dg-a) 8%,transparent) 55%,transparent)}
.dg-in{position:relative;max-width:1040px;margin:auto;padding:max(24px,env(safe-area-inset-top)) 20px 48px}
.dg-top{display:flex;align-items:center;gap:10px}
.dg-top svg{width:36px;height:36px;flex:none}
.dg-word{font-size:22px;font-weight:800;letter-spacing:-.04em;margin-right:auto}
.dg-word i{font-style:normal;color:var(--dg-a)}
.dg-ac{fill:var(--dg-a)}.dg-hole{fill:var(--dg-bg)}
.dg-kicker{margin:32px 0 6px;font-size:12px;font-weight:800;letter-spacing:.32em;text-transform:uppercase;color:var(--dg-mu)}
.dg-h{margin:0;font-size:clamp(34px,5.6vw,64px);font-weight:800;line-height:.96;letter-spacing:-.04em;color:var(--dg-tx)}
.dg-sub{margin:10px 0 22px;color:var(--dg-mu)}
.dg-bar{display:flex;flex-wrap:wrap;gap:8px}
.dg-ov .dg-q{flex:1 1 240px;min-width:0;width:auto;margin:0;padding:12px 18px;border:1px solid var(--dg-s3);border-radius:99px;background:var(--dg-s1);color:var(--dg-tx);font:inherit;font-size:16px}
.dg-ov .dg-pill,.dg-btn{margin:0;padding:10px 18px;border:1px solid transparent;border-radius:99px;background:var(--dg-s2);color:var(--dg-tx);font-size:14px;font-weight:700;line-height:1.2;cursor:pointer;transition:transform .25s var(--dg-spring),background-color .2s}
.dg-ov .dg-pill:hover,.dg-btn:hover{background:var(--dg-s3)}
.dg-ov .dg-pill:active,.dg-btn:active{transform:scale(.95)}
.dg-ov .dg-main,.dg-ov .dg-main:hover,.dg-ov .dg-chip[aria-pressed=true]{background:var(--dg-a);color:var(--dg-ink)}
.dg-ov .dg-main:hover{filter:brightness(1.08)}
.dg-dest{margin:22px 0;padding:14px 16px 16px;border-radius:18px;background:var(--dg-s1)}
.dg-dest p{margin:0 0 10px;font-size:13px;color:var(--dg-mu)}
.dg-chips{display:flex;flex-wrap:wrap;gap:8px}
.dg-ov .dg-chip{padding:8px 14px;font-size:13px}
.dg-l{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:14px;align-items:start}
.dg-ov .dg-card{display:flex;flex-direction:column;gap:8px;min-width:0;margin:0;padding:10px;border:0;border-radius:14px;background:var(--dg-s1);color:var(--dg-tx);font:inherit;text-align:left;cursor:pointer;transition:transform .35s var(--dg-spring),box-shadow .35s,background-color .2s}
.dg-ov .dg-card:hover,.dg-ov .dg-card:focus-visible{background:var(--dg-s2);transform:translateY(-4px);box-shadow:0 22px 54px rgba(0,0,0,.55)}
.dg-cover{display:grid;place-items:center;width:100%;aspect-ratio:1;border-radius:6px;background:var(--dg-s2);overflow:hidden}
.dg-cover img{width:100%;height:100%;object-fit:contain}
.dg-cover svg{width:70%;height:70%}
.dg-t{font-size:13px;font-weight:700;line-height:1.3;overflow-wrap:anywhere;display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:3;overflow:hidden}
.dg-m{font-size:12px;line-height:1.35;color:var(--dg-mu)}
.dg-back{grid-column:1/-1;justify-self:start}
.dg-msg{grid-column:1/-1;display:flex;flex-direction:column;align-items:center;gap:16px;padding:40px 16px;text-align:center;color:var(--dg-mu)}
.dg-msg svg{width:72px;height:72px}
.dg-spin svg{animation:dg-spin 6s linear infinite}
.dg-spin .dg-hole{display:none}
.dg-spin svg{border-radius:50%;background:conic-gradient(#0b0a0e,#342c40,#0b0a0e,#342c40,#0b0a0e)}
.dg-spin svg circle:first-child{fill:transparent}
@keyframes dg-spin{to{transform:rotate(360deg)}}
.dg-ov :focus-visible,.dg-btn:focus-visible{outline:2px solid var(--dg-a);outline-offset:2px}
@media (prefers-reduced-motion:reduce){.dg-ov *,.dg-btn{animation:none!important;transition:none!important}}
`;
 document.head.append(Object.assign(document.createElement('style'),{textContent:CSS}));
 let album=null,src=null;
 const orig=window.cover3d;
 window.cover3d=function(id,s,...r){album=id;src=s;return orig.call(this,id,s,...r)};
 new MutationObserver(()=>{
  document.querySelectorAll('[data-cv=ed]').forEach(ed=>{
   if(ed.parentElement.querySelector('.dg-btn'))return;
   const b=document.createElement('button');b.className='dg-btn';b.textContent='Discogs…';
   b.style.setProperty('display','inline-block','important');
   b.onclick=e=>{e.stopPropagation();abrir(album,src,ed.parentElement.querySelector('[data-cv=close]'))};
   ed.after(b)})}).observe(document.body,{childList:true,subtree:true});

 async function abrir(id,origen,cerrarVisor){
  const antes=document.activeElement;
  const el=document.createElement('div');
  el.className='dg-ov';el.setAttribute('role','dialog');el.setAttribute('aria-modal','true');el.setAttribute('aria-label','Arte desde Discogs');
  el.innerHTML=`<div class="dg-head"></div><div class="dg-in">
  <div class="dg-top">${MARCA}<span class="dg-word">FLAC<i>o</i>!</span><button class="dg-pill" data-x="cerrar">Cerrar</button></div>
  <p class="dg-kicker">Arte desde Discogs</p><h1 class="dg-h">Vestí tu disco</h1><p class="dg-sub">Elegí una edición y usá sus fotos como arte del vinilo.</p>
  <div class="dg-bar"><input class="dg-q" aria-label="Buscar en Discogs" placeholder="Artista y álbum, o un enlace de Discogs"><button class="dg-pill dg-main" data-x="buscar">Buscar</button></div>
  <div class="dg-dest"><p>Usar la foto como</p><div class="dg-chips">${DESTINOS.map(([k,n],i)=>`<button class="dg-pill dg-chip" data-k="${k}" aria-pressed="${!i}">${n}</button>`).join('')}</div></div>
  <div class="dg-l" aria-live="polite"></div></div>`;
  document.body.append(el);
  const q=el.querySelector('input'),lista=el.querySelector('.dg-l');
  let ultimos=[],destino=DESTINOS[0];
  const cerrar=()=>{el.remove();antes?.focus?.()};
  const aviso=(t,gira)=>lista.innerHTML=`<div class="dg-msg${gira?' dg-spin':''}">${MARCA}<div>${esc(t)}</div></div>`;
  const card=(foto,titulo,meta,datos)=>`<button class="dg-card" ${datos}><span class="dg-cover">${foto?`<img src="${esc(img(foto))}" loading="lazy" alt="">`:MARCA}</span>${titulo?`<span class="dg-t">${esc(titulo)}</span>`:''}${meta?`<span class="dg-m">${esc(meta)}</span>`:''}</button>`;
  const resultados=()=>{if(!ultimos.length)return aviso('No encontré ese disco. Probá con otras palabras.');
   lista.innerHTML=ultimos.map((r,i)=>card(r.thumb,r.title,[r.year,r.country,(r.format||[]).join(', ')].filter(Boolean).join(' · '),`data-r="${i}"`)).join('')};
  const buscar=async()=>{aviso('Revolviendo bateas…',true);try{ultimos=(await api(BASE+'/search?q='+encodeURIComponent(q.value))).results||[];resultados()}catch(e){aviso(e.msg||'No se pudo buscar')}};
  const volver='<button class="dg-pill dg-back" data-x="volver">← Resultados</button>';
  el.onkeydown=e=>{e.stopPropagation();if(e.key==='Escape')cerrar();else if(e.key==='Enter'&&e.target===q)buscar()};
  el.onclick=async e=>{e.stopPropagation();const b=e.target.closest('button');if(!b)return;
   if(b.dataset.x==='cerrar')cerrar();
   else if(b.dataset.x==='buscar')buscar();
   else if(b.dataset.x==='volver')resultados();
   else if(b.dataset.k){destino=DESTINOS.find(d=>d[0]===b.dataset.k);el.querySelectorAll('[data-k]').forEach(c=>c.setAttribute('aria-pressed',c===b))}
   else if(b.dataset.r){const r=ultimos[+b.dataset.r];aviso('Cargando fotos…',true);
    try{const d=await api(`${BASE}/photos/${r.type}/${r.id}`);
     const fotos=d.images||[];
     if(fotos.length)lista.innerHTML=volver+fotos.map(i=>card(i.uri150,'',`${i.width}×${i.height}`,`data-f="${esc(i.uri)}" aria-label="Usar foto de ${esc(i.width)}×${esc(i.height)}"`)).join('');
     else{aviso('Esta edición no tiene fotos.');lista.insertAdjacentHTML('afterbegin',volver)}}
    catch(x){aviso(x.msg||'No se pudieron cargar las fotos')}}
   else if(b.dataset.f){const [k,titulo]=destino;
    try{const blob=await (await fetch(img(b.dataset.f))).blob();
     el.style.display='none';
     const f=await cropImage(new File([blob],'discogs.jpg',{type:blob.type}),{ar:1,title:titulo});
     if(f){toast('Subiendo…');await upImg(`/api/admin/album/${id}/${k}`,f);toast('Listo');el.remove();cerrarVisor?.click();setTimeout(()=>cover3d(id,origen),150);return}
    }catch(x){toast(x.message||'No se pudo usar esa foto')}
    el.style.display=''}};
  try{const d=await api('/api/album/'+id);let artista=d.album.artist;
   if(!artista&&d.album.artist_id)artista=(await api('/api/artist/'+d.album.artist_id)).artist.name;
   q.value=[artista,d.album.name].filter(Boolean).join(' ');buscar()}catch(e){q.focus()}
 }
})();
