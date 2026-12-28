(() => {
  'use strict';
  const root = document.documentElement;
  const languageButtons = [...document.querySelectorAll('[data-lang]')];
  const navToggle = document.querySelector('.nav-toggle');
  const navigation = document.querySelector('.primary-navigation');
  const form = document.querySelector('#enquiry-form');
  const feedback = document.querySelector('#form-feedback');
  const year = document.querySelector('#current-year');

  function setLanguage(language) {
    const selected = language === 'en' ? 'en' : 'hi';
    root.lang = selected;
    document.querySelectorAll('[data-en][data-hi]').forEach((element) => {
      const value = element.dataset[selected];
      if (value !== undefined) element.innerHTML = value;
    });
    languageButtons.forEach((button) => {
      const active = button.dataset.lang === selected;
      button.classList.toggle('is-active', active);
      button.setAttribute('aria-pressed', String(active));
    });
    document.querySelector('meta[name="description"]').content = selected === 'hi'
      ? 'BI-BUGS Pest Control Services Pvt Ltd — संपर्क करें और अपनी pest-control enquiry भेजने की तैयारी करें।'
      : 'Contact BI-BUGS Pest Control Services Pvt Ltd for your pest-control enquiry.';
  }

  languageButtons.forEach((button) => button.addEventListener('click', () => setLanguage(button.dataset.lang)));

  navToggle?.addEventListener('click', () => {
    const open = navToggle.getAttribute('aria-expanded') !== 'true';
    navToggle.setAttribute('aria-expanded', String(open));
    navigation?.classList.toggle('is-open', open);
  });
  navigation?.querySelectorAll('a').forEach((link) => link.addEventListener('click', () => {
    navigation.classList.remove('is-open');
    navToggle?.setAttribute('aria-expanded', 'false');
  }));

  form?.addEventListener('submit', (event) => {
    event.preventDefault();
    if (!form.reportValidity()) return;
    if (feedback) feedback.textContent = root.lang === 'hi'
      ? 'यह Preview है — आपकी जानकारी कहीं भेजी या सेव नहीं की गई। Live Enquiry सुविधा सुरक्षा और Privacy जाँच के बाद चालू होगी।'
      : 'This is a preview — your details were not sent or saved. Live enquiries will be enabled only after privacy and security checks.';
  });
  if (year) year.textContent = String(new Date().getFullYear());
  setLanguage('hi');
})();
