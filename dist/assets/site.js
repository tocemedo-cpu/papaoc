const slides = [...document.querySelectorAll('[data-slide]')];
if (slides.length) {
  let current = 0;
  function showSlide(step) {
    slides[current].hidden = true;
    current = (current + step + slides.length) % slides.length;
    slides[current].hidden = false;
    document.querySelector('.slide-n').textContent = String(current + 1).padStart(2, '0');
    document.querySelector('.slide-track i').style.width = ((current + 1) / slides.length * 100) + '%';
  }
  document.querySelector('.prev').addEventListener('click', () => showSlide(-1));
  document.querySelector('.next').addEventListener('click', () => showSlide(1));
}

const tabs = [...document.querySelectorAll('.sector-btn')];
function chooseSector(index) {
  tabs.forEach((tab, i) => {
    const active = i === index;
    tab.setAttribute('aria-selected', String(active));
    tab.tabIndex = active ? 0 : -1;
    document.getElementById(tab.getAttribute('aria-controls')).hidden = !active;
  });
}
tabs.forEach((tab, index) => {
  tab.addEventListener('click', () => chooseSector(index));
  tab.addEventListener('keydown', event => {
    const keys = {ArrowDown: (index + 1) % tabs.length, ArrowUp: (index + tabs.length - 1) % tabs.length, Home: 0, End: tabs.length - 1};
    if (!(event.key in keys)) return;
    event.preventDefault();
    chooseSector(keys[event.key]);
    tabs[keys[event.key]].focus();
  });
});

const menus = [...document.querySelectorAll('header details')];
document.addEventListener('click', event => {
  for (const menu of menus) {
    if (!menu.contains(event.target) || event.target.closest('a')) menu.open = false;
  }
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape') for (const menu of menus) {
    if (menu.open) { menu.open = false; menu.querySelector('summary').focus(); }
  }
});
document.querySelectorAll('.lang-list a').forEach(link => {
  link.search = window.location.search;
  link.hash = window.location.hash;
});

const form = document.querySelector('.enquiry');
if (form) {
  const area = document.querySelector('#area');
  const message = document.querySelector('#mensagem');
  const requestedArea = new URLSearchParams(location.search).get('area');
  if ([...area.options].some(option => option.value === requestedArea)) area.value = requestedArea;
  form.addEventListener('submit', event => {
    event.preventDefault();
    if (!message.value.trim()) { message.focus(); return; }
    const subject = 'PAPAOC — ' + area.selectedOptions[0].text;
    const email = 'papaoc@papaoc.com';
    const url = 'mailto:' + email + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(message.value.trim());
    const pt = document.documentElement.lang.startsWith('pt');
    const state = form.querySelector('.form-state');
    state.textContent = pt ? 'Se a sua aplicação de email não abrir, envie a mensagem directamente para ' + email + '.' : 'If your email app does not open, send the message directly to ' + email + '.';
    state.hidden = false;
    window.location.href = url;
  });
}
