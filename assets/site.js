(()=>{
const EMAIL=document.querySelector('meta[name="pahub-email"]').content;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const mail=(subject,body)=>'mailto:'+EMAIL+'?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body);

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
    say('Thank you. Here is your brief. Send it to us and we will reply within one working day to arrange a 15-minute call.','ai');
    const lines=C.q.map((q,i)=>q.k+': '+ans[i]);
    const body='My PAHub brief ('+C.title+')\n\n'+lines.join('\n')+'\n\nAnything else we should know:\n\n\nMy name and best number for a 15-minute call:\n\n';
    const b=document.createElement('div');b.className='brief';
    b.innerHTML='<b>Your brief: '+esc(C.title)+'</b><dl>'+C.q.map((q,i)=>'<dt>'+esc(q.k)+'</dt><dd>'+esc(ans[i])+'</dd>').join('')+'</dl>'+
      '<p class="note">This opens your email with the brief filled in. Add anything else, then send. Or email it to <a href="mailto:'+EMAIL+'">'+EMAIL+'</a>.</p>';
    log.appendChild(b);
    const row=document.createElement('div');row.className='chips';
    row.innerHTML='<a class="btn go" href="'+esc(mail('PAHub brief: '+C.title,body))+'">Send this brief</a><button type="button" class="btn" data-act="copy">Copy brief</button><button type="button" class="btn" data-act="again">Start again</button>';
    log.appendChild(row);
    row.querySelector('[data-act=copy]').addEventListener('click',e=>{
      navigator.clipboard&&navigator.clipboard.writeText(body).then(()=>{e.target.textContent='Copied'});
    });
    row.querySelector('[data-act=again]').addEventListener('click',()=>{log.innerHTML='';ans.length=0;step=0;start()});
  };
  chips.addEventListener('click',e=>{const t=e.target.closest('button');if(!t)return;ans.push(t.dataset.v);say(t.dataset.v,'me');step++;ask()});
  const start=()=>{say(C.hello,'ai');ask()};
  start();
}

// PA application
const f=document.getElementById('apply');
if(f){
  let typed='';
  f.querySelector('[data-act=copy-application]').addEventListener('click',e=>{
    navigator.clipboard&&navigator.clipboard.writeText(typed).then(()=>{e.target.textContent='Copied'});
  });
  f.addEventListener('submit',e=>{
    e.preventDefault();
    const d=new FormData(f);const L=[];
    for(const [k,v] of d.entries()){const lab=f.querySelector('[name="'+k+'"]').closest('label').querySelector('span').textContent.trim();L.push(lab+':\n'+v+'\n')}
    typed=L.join('\n');
    location.href=mail('PAHub Challenge application: '+(d.get('name')||''),L.join('\n'));
    f.querySelector('.after').hidden=false;
  });
}
})();
