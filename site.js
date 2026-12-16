const all = selector => document.querySelectorAll(selector);
const toggle = document.querySelector('.toggle');
function menu(open) {
  toggle.setAttribute('aria-expanded', String(open));
}
toggle.onclick = () => menu(toggle.getAttribute('aria-expanded') !== 'true');
document.addEventListener('click', e => { if (!toggle.contains(e.target)) menu(false); });
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') {
    if (toggle.getAttribute('aria-expanded') === 'true') toggle.focus();
    menu(false);
    document.body.classList.remove('play');
  }
});
const language = document.querySelector('.lang');
function syncLanguage() { language.hash = location.hash; }
syncLanguage();
window.addEventListener('hashchange', syncLanguage);
if (document.querySelector('.opening') && !location.hash) {
  let play = true;
  try {
    play = !sessionStorage.getItem('hargen-intro');
    sessionStorage.setItem('hargen-intro','1');
  } catch {}
  if (play) {
    document.body.classList.add('play');
    const finish = () => document.body.classList.remove('play');
    setTimeout(finish, 5100);
    window.addEventListener('scroll', finish, {once:true});
    document.addEventListener('pointerdown', finish, {once:true});
  }
}
const tabs = all('.tabs button');
const pictures = all('.ranges img');
tabs.forEach((tab,i) => {
  function select() {
    tabs.forEach((item,j) => {
      item.setAttribute('aria-pressed', String(i === j));
      pictures[j].classList.toggle('active',i === j);
    });
  }
  for (const evt of ['mouseenter','focus','click']) tab.addEventListener(evt,select);
});
all('.product').forEach(item => {
  item.onclick = () => {
    const pressed = item.getAttribute('aria-pressed') === 'true';
    all('.product').forEach(el => el.setAttribute('aria-pressed','false'));
    item.setAttribute('aria-pressed', String(!pressed));
  };
});
const reveal = new IntersectionObserver(entries => {
  for (const entry of entries) if (entry.isIntersecting) {
    entry.target.classList.add('visible');
    reveal.unobserve(entry.target);
  }
}, {threshold:.15});
all('.path, #service').forEach(section => reveal.observe(section));
