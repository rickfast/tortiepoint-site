// Mobile menu
const menu = document.querySelector('.menu');
const nav = document.getElementById('nav');
menu.addEventListener('click', () => {
  const open = menu.getAttribute('aria-expanded') !== 'true';
  menu.setAttribute('aria-expanded', open);
  nav.classList.toggle('open', open);
});
nav.addEventListener('click', e => {
  if (e.target.closest('a')) { menu.setAttribute('aria-expanded', false); nav.classList.remove('open'); }
});

document.getElementById('year').textContent = new Date().getFullYear();

// Sign-up. Set data-endpoint on the form to a URL that accepts a POST with an
// `email` field (Buttondown, Formspree, your own). Until then nothing is sent.
const form = document.querySelector('.signup');
const note = form.querySelector('.signup-note');
form.addEventListener('submit', async e => {
  e.preventDefault();
  const endpoint = form.dataset.endpoint;
  if (!endpoint) {
    note.textContent = 'The list isn’t open yet. Check back soon.';
    return;
  }
  const button = form.querySelector('button');
  button.disabled = true;
  try {
    const res = await fetch(endpoint, {
      method: 'POST',
      headers: { Accept: 'application/json' },
      body: new FormData(form),
    });
    if (!res.ok) throw new Error(res.status);
    form.reset();
    note.textContent = 'You’re on the list. We’ll be in touch.';
  } catch {
    note.textContent = 'That didn’t go through. Please try again.';
  } finally {
    button.disabled = false;
  }
});
