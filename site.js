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
const bar = document.querySelector('header');
function stick() { bar.classList.toggle('stuck', window.scrollY > 40); }
stick();
window.addEventListener('scroll', stick, {passive: true});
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
const pictures = all('.ranges picture');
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
const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
function slide(item, open) {
  const box = item.querySelector('.answer');
  item.classList.toggle('on', open);
  if (still) { item.open = open; return; }
  const from = item.open ? box.getBoundingClientRect().height : 0;
  box.getAnimations().forEach(a => a.cancel());
  item.open = true;
  const to = open ? box.scrollHeight : 0;
  const run = box.animate({height: [from + 'px', to + 'px'], opacity: [open ? 0 : 1, open ? 1 : 0]}, {duration: 450, easing: 'cubic-bezier(.3,0,.15,1)'});
  run.onfinish = () => { if (!item.classList.contains('on')) item.open = false; };
}
all('details').forEach(item => {
  item.querySelector('summary').addEventListener('click', e => {
    e.preventDefault();
    const open = !item.classList.contains('on');
    if (open) all('details.on').forEach(other => slide(other, false));
    slide(item, open);
  });
});
