const $=id=>document.getElementById(id);
function el(tag,cl,txt){const e=document.createElement(tag);if(cl)e.className=cl;if(txt!==undefined)e.textContent=txt;return e;}
async function load(){
try{
 const r=await fetch('/api/status',{cache:'no-store'});if(!r.ok)throw Error('HTTP '+r.status);const data=await r.json();
 $('health').textContent='● API работает';$('mode').textContent=data.mode==='prototype'?'Прототип':data.mode;
 $('nodes').replaceChildren();data.nodes.forEach(n=>{const box=el('div','node'),s=el('div');s.append(el('strong','',n.name),el('small','',n.pods.length+' Pod · пока не подключён'));box.append(s,el('span','tag',n.status));$('nodes').append(box);});
 $('jobs').replaceChildren();(data.jobs||[]).slice().reverse().forEach(j=>{const box=el('div','job');box.append(el('strong','',j.title),el('small','',j.node+' · '+j.state));$('jobs').append(box);});
 const a=$('onec');const target=data.one_c_url;if(target&&/^https?:\/\//i.test(target)){a.href=target;a.textContent='Открыть публикацию 1С';a.removeAttribute('aria-disabled')}else{a.href='#';a.textContent='Публикация не настроена';a.setAttribute('aria-disabled','true')}
}catch(e){$('health').textContent='● API недоступен';$('mode').textContent='Ошибка';}
}
$('refresh').onclick=load;
$('form').onsubmit=async ev=>{ev.preventDefault();const fd=new FormData(ev.target);try{const r=await fetch('/api/jobs',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({title:fd.get('title'),node:fd.get('node')})});if(!r.ok)throw Error('Не удалось создать');ev.target.reset();await load()}catch(e){alert(e.message)}};
load();
