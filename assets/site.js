(()=>{
const EMAIL=document.querySelector('meta[name="pahub-email"]').content;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
// Saves the message on our side and emails it to us. If that fails, the visitor still has their own email app.
const save=async o=>{const r=await fetch('https://thinktankthree.ai/api/note',{method:'POST',body:JSON.stringify({site:'pahub',...o})});const d=await r.json().catch(()=>({}));if(!r.ok||!d.ok)throw new Error(d.error||'')};
const mail=(subject,body)=>'mailto:'+EMAIL+'?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body);

// One send for both forms: says plainly whether it worked, and never clears what was typed.
const send=async(f,o,href,done)=>{
  const b=f.querySelector('[type=submit]'),p=f.querySelector('.after'),was=b.textContent;
  b.disabled=true;b.textContent='Sending…';p.hidden=true;
  try{await save(o);p.textContent=done;b.remove()}
  catch(e){b.disabled=false;b.textContent=was;p.innerHTML=esc(e.message||'That did not send.')+' Try again, or <a href="'+esc(href)+'">send it from your own email</a>.'}
  p.hidden=false;
};

// Brief conversation
const chat=document.getElementById('chat');
if(chat){
  const C=JSON.parse(document.getElementById('brief-config').textContent);
  const log=chat.querySelector('.log'),chips=chat.querySelector('.chips'),bar=chat.querySelector('.prog i');
  let step=0;const ans=[];
  const say=(t,who)=>{const d=document.createElement('div');d.className='msg '+who;d.textContent=t;log.appendChild(d)};
  const ask=()=>{
    bar.style.width=(step/C.q.length*100)+'%';
    if(step<C.q.length){
      say(C.q[step].q,'ai');
      chips.innerHTML=C.q[step].o.map(o=>'<button type="button" data-v="'+esc(o)+'">'+esc(o)+'</button>').join('');
      return;
    }
    chips.innerHTML='';
    say('Thank you. Here is your brief. Tell us where to reach you and send it. We will arrange a 15-minute call.','ai');
    const lines=C.q.map((q,i)=>q.k+': '+ans[i]);
    const text='PAHub brief ('+C.title+')\n\n'+lines.join('\n');
    const b=document.createElement('div');b.className='brief';
    b.innerHTML='<b>Your brief: '+esc(C.title)+'</b><dl>'+C.q.map((q,i)=>'<dt>'+esc(q.k)+'</dt><dd>'+esc(ans[i])+'</dd>').join('')+'</dl>';
    log.appendChild(b);
    const row=document.createElement('form');row.className='apply send';
    row.innerHTML='<label><span>Your name</span><input name="name" required autocomplete="name"></label>'+
      '<label><span>Your email</span><input name="email" type="email" required autocomplete="email"></label>'+
      '<label><span>Best number for the call (optional)</span><input name="phone" type="tel" autocomplete="tel"></label>'+
      '<label><span>Anything else we should know (optional)</span><textarea name="more"></textarea></label>'+
      '<label class="hp" aria-hidden="true"><span>Leave this empty</span><input name="website" tabindex="-1" autocomplete="off"></label>'+
      '<button class="btn go" type="submit">Send my brief</button><p class="after" role="status" hidden></p>'+
      '<p class="note"><a href="/privacy/">How we use this</a></p><button type="button" class="btn" data-act="again">Start again</button>';
    log.appendChild(row);
    row.addEventListener('submit',e=>{e.preventDefault();const d=new FormData(row);
      const t=text+'\n\nBest number: '+(d.get('phone')||'-')+'\nAnything else: '+(d.get('more')||'-');
      send(row,{kind:'PAHub brief',name:d.get('name'),email:d.get('email'),website:d.get('website'),message:t},mail('PAHub brief: '+C.title,t+'\n\n'+d.get('name')),'Sent. We have your brief and will email you to arrange the call.')});
    row.querySelector('[data-act=again]').addEventListener('click',()=>{log.innerHTML='';ans.length=0;step=0;start()});
  };
  chips.addEventListener('click',e=>{const t=e.target.closest('button');if(!t)return;ans.push(t.dataset.v);say(t.dataset.v,'me');step++;ask()});
  const start=()=>{say(C.hello,'ai');ask()};
  start();
}

// PA application
const f=document.getElementById('apply');
if(f){
  f.addEventListener('submit',e=>{
    e.preventDefault();
    const d=new FormData(f);const L=[];
    for(const [k,v] of d.entries()){if(k==='website')continue;const lab=f.querySelector('[name="'+k+'"]').closest('label').querySelector('span').textContent.trim();L.push(lab+':\n'+v+'\n')}
    send(f,{kind:'PAHub Challenge application',name:d.get('name'),email:d.get('email'),website:d.get('website'),message:L.join('\n')},mail('PAHub Challenge application: '+(d.get('name')||''),L.join('\n')),'Sent. We have your application and will email you when a place opens.');
  });
}
})();
