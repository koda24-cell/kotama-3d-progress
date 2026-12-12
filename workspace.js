
(()=> {
const body=document.body, root=body.dataset.workspace, by=id=>document.getElementById(id);
const sidebar=by('studioSidebar'), toggle=by('mobileNavToggle'), overlay=by('workspaceOverlay');
const mobile=matchMedia('(max-width:760px)');
function navOpen(open){body.classList.toggle('nav-open',open);toggle.setAttribute('aria-expanded',String(open));sidebar.inert=mobile.matches&&!open;if(open)sidebar.querySelector('summary')?.focus();else if(mobile.matches&&sidebar.contains(document.activeElement))toggle.focus()}
toggle.onclick=()=>navOpen(!body.classList.contains('nav-open'));overlay.onclick=()=>navOpen(false);mobile.addEventListener('change',()=>navOpen(false));navOpen(false);
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&body.classList.contains('nav-open'))navOpen(false)});
const grid=by('grid'), bar=document.querySelector('.studio-filter');
if(grid&&bar){const controls=document.createElement('div');controls.className='view-switch';controls.setAttribute('aria-label','一覧の表示形式');for(const [mode,label] of [['list','リスト'],['gallery','画像一覧']]){const button=document.createElement('button');button.type='button';button.dataset.view=mode;button.textContent=label;controls.append(button);button.onclick=()=>setView(mode)}bar.append(controls);function setView(mode){grid.classList.toggle('list-mode',mode==='list');grid.classList.toggle('gallery-mode',mode==='gallery');for(const b of controls.children)b.setAttribute('aria-pressed',String(b.dataset.view===mode));try{localStorage.setItem('studio-view-'+root,mode)}catch(e){}}let mode='list';try{if(localStorage.getItem('studio-view-'+root)==='gallery')mode='gallery'}catch(e){}setView(mode)}
const links=[...sidebar.querySelectorAll('a[data-workspace]')], set=(id,value)=>{const el=by(id);if(el&&[...el.options].some(o=>o.value===value)){el.value=value;el.dispatchEvent(new Event('change',{bubbles:true}))}};
function activeKey(){if(root==='3d'){if(!by('sceneReviews').hidden)return 'scenes';const kind=by('kind').value;return kind?'kind:'+kind:by('floor').value?'floor:'+by('floor').value:'all'}if(root==='ill'){const format=by('format').value;return format==='GIF'?'format:GIF':by('category').value?'category:'+by('category').value:'all'}return by('category').value?'category:'+by('category').value:'all'}
function sync(){const key=activeKey();for(const a of links){const selected=a.dataset.workspace===root&&a.dataset.key===key;if(selected){a.setAttribute('aria-current','page');a.closest('details').open=true}else a.removeAttribute('aria-current')}const heading=by('workspaceSelection');if(heading){const a=links.find(a=>a.dataset.workspace===root&&a.dataset.key===key);heading.textContent=a?.dataset.title||'素材一覧'}}
function choose(key){const [type,value='']=key.split(':');if(root==='3d'){by(key==='scenes'?'scenesTab':'modelsTab').click();if(key!=='scenes'){set('floor',type==='floor'?value:'');set('kind',type==='kind'?value:'')}}else if(root==='ill'){set('category',type==='category'?value:'');set('format',type==='format'?value:'');set('floor','')}else set('category',type==='category'?value:'');sync();navOpen(false);window.scrollTo({top:0,behavior:'instant'})}
for(const a of links){if(a.dataset.workspace===root)a.addEventListener('click',e=>{if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;e.preventDefault();choose(a.dataset.key);const url=new URL(location.href);if(a.dataset.key==='all')url.searchParams.delete('list');else url.searchParams.set('list',a.dataset.key);history.replaceState(null,'',url)})}
document.addEventListener('change',e=>{if(['floor','kind','category','format'].includes(e.target.id))sync()});by('modelsTab')?.addEventListener('click',sync);by('scenesTab')?.addEventListener('click',sync);
const initial=new URL(location.href).searchParams.get('list');if(root==='ui'){document.addEventListener('studio-ui-ready',()=>{if(initial&&links.some(a=>a.dataset.workspace===root&&a.dataset.key===initial))choose(initial);else sync()},{once:true});if(by('category').options.length>1){if(initial&&links.some(a=>a.dataset.workspace===root&&a.dataset.key===initial))choose(initial);else sync()}}else if(initial&&links.some(a=>a.dataset.workspace===root&&a.dataset.key===initial))choose(initial);else sync();
})();
/* Quality pass: keyboard search, view shortcut, back-to-top, image loading hints. */
(()=>{const search=document.querySelector('.studio-filter input[type="search"],.studio-filter input:not([type])');
if(search&&!document.querySelector('.studio-search-hint')){const hint=document.createElement('span');hint.className='studio-search-hint';hint.innerHTML='<kbd>/</kbd> 検索';search.after(hint)}
document.addEventListener('keydown',e=>{const tag=document.activeElement?.tagName;const typing=['INPUT','TEXTAREA','SELECT'].includes(tag)||document.activeElement?.isContentEditable;
if(e.key==='/'&&!typing&&search){e.preventDefault();search.focus();search.select()}
if((e.key==='g'||e.key==='G')&&!typing){const buttons=[...document.querySelectorAll('.view-switch button')];const next=buttons.find(b=>b.getAttribute('aria-pressed')!=='true');next?.click()}});
const top=document.createElement('button');top.type='button';top.className='studio-backtop';top.textContent='↑';top.setAttribute('aria-label','ページの先頭へ戻る');
top.onclick=()=>window.scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});document.body.append(top);
const onScroll=()=>top.classList.toggle('visible',scrollY>700);addEventListener('scroll',onScroll,{passive:true});onScroll();
const enhance=()=>document.querySelectorAll('img:not([data-quality])').forEach(img=>{img.dataset.quality='1';if(!img.hasAttribute('loading'))img.loading='lazy';img.decoding='async'});
enhance();new MutationObserver(enhance).observe(document.body,{childList:true,subtree:true});})();
