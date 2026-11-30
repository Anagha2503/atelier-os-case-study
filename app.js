document.documentElement.classList.add('js');
const secs=[...document.querySelectorAll('.sec')];
if('IntersectionObserver' in window){const io=new IntersectionObserver(e=>e.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}}),{threshold:.08});secs.forEach(s=>io.observe(s))}else secs.forEach(s=>s.classList.add('in'));
const b=document.getElementById('int'),on=()=>{const v=document.body.classList.toggle('show-int');b.setAttribute('aria-pressed',v)};
b.onclick=on;if(location.search.includes('internal'))on();
addEventListener('scroll',()=>{document.getElementById('pg').style.width=(scrollY/(document.documentElement.scrollHeight-innerHeight)*100)+'%'},{passive:true});
document.querySelectorAll('.toc a').forEach(a=>a.onclick=()=>a.closest('details').open=false);
