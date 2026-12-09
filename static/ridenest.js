document.addEventListener('DOMContentLoaded', function () {
  const toggle = document.querySelector('.rn-menu-toggle');
  const navigation = document.getElementById('primary-navigation');

  if (!toggle || !navigation) return;

  toggle.addEventListener('click', function () {
    const isOpen = navigation.classList.toggle('is-open');
    toggle.setAttribute('aria-expanded', String(isOpen));
    toggle.setAttribute('aria-label', isOpen ? 'Close navigation' : 'Open navigation');
  });
});
