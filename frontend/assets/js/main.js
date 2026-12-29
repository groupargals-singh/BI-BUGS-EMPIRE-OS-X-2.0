(() => {
  'use strict';
  const root = document.documentElement;
  const languageButtons = [...document.querySelectorAll('[data-lang]')];
  const navToggle = document.querySelector('.nav-toggle');
  const navigation = document.querySelector('.primary-navigation');
  const form = document.querySelector('#enquiry-form');
  const feedback = document.querySelector('#form-feedback');
  const nameField = form?.elements.namedItem('name');
  const mobileField = form?.elements.namedItem('mobile');
  const year = document.querySelector('#current-year');

  function setLanguage(language) {
    const selected = language === 'en' ? 'en' : 'hi';
    root.lang = selected;
    document.querySelectorAll('[data-en][data-hi]').forEach((element) => {
      const value = element.dataset[selected];
      if (value !== undefined) element.innerHTML = value;
    });
    document.title = document.querySelector('title')?.dataset[selected] || document.title;
    document.querySelectorAll('[data-en-aria-label][data-hi-aria-label]').forEach((element) => {
      element.setAttribute('aria-label', element.dataset[`${selected}AriaLabel`]);
    });
    document.querySelectorAll('[data-en-placeholder][data-hi-placeholder]').forEach((element) => {
      element.setAttribute('placeholder', element.dataset[`${selected}Placeholder`]);
    });
    validateName();
    validateMobile();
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

  function closeNavigation({ returnFocus = false } = {}) {
    navigation?.classList.remove('is-open');
    navToggle?.setAttribute('aria-expanded', 'false');
    if (returnFocus) navToggle?.focus();
  }

  navToggle?.addEventListener('click', () => {
    const open = navToggle.getAttribute('aria-expanded') !== 'true';
    navToggle.setAttribute('aria-expanded', String(open));
    navigation?.classList.toggle('is-open', open);
  });
  navigation?.querySelectorAll('a').forEach((link) => link.addEventListener('click', () => closeNavigation()));
  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && navToggle?.getAttribute('aria-expanded') === 'true') {
      closeNavigation({ returnFocus: true });
    }
  });

  function validateName() {
    if (!nameField) return true;
    const value = nameField.value.trim();
    nameField.setCustomValidity(value.length < 2 || value.length > 80
      ? (root.lang === 'hi' ? 'नाम 2 से 80 अक्षरों के बीच होना चाहिए।' : 'Name must be between 2 and 80 characters.')
      : '');
    return nameField.checkValidity();
  }

  function validateMobile() {
    if (!mobileField) return true;
    let value = mobileField.value.trim().replace(/[\s().-]/g, '');
    if (value.startsWith('+91')) value = value.slice(3);
    else if (value.startsWith('91') && value.length === 12) value = value.slice(2);
    mobileField.setCustomValidity(/^\d{10}$/.test(value)
      ? ''
      : (root.lang === 'hi' ? '10 अंकों का भारतीय मोबाइल नंबर दर्ज करें।' : 'Enter a valid 10-digit Indian mobile number; +91 is optional.'));
    return mobileField.checkValidity();
  }

  nameField?.addEventListener('input', validateName);
  mobileField?.addEventListener('input', validateMobile);

  form?.addEventListener('submit', (event) => {
    event.preventDefault();
    const nameValid = validateName();
    const mobileValid = validateMobile();
    if (!nameValid || !mobileValid || !form.reportValidity()) return;
    if (feedback) feedback.textContent = root.lang === 'hi'
      ? 'यह Preview है — आपकी जानकारी कहीं भेजी या सेव नहीं की गई। Live Enquiry सुविधा सुरक्षा और Privacy जाँच के बाद चालू होगी।'
      : 'This is a preview — your details were not sent or saved. Live enquiries will be enabled only after privacy and security checks.';
  });
  const problemSelect = form?.elements.namedItem('problem');
  const problemChoices = [...document.querySelectorAll('[data-problem-choice]')];
  const problemStatus = document.querySelector('#problem-selection-status');
  const problemNames = {
    hi: { termites: 'दीमक', cockroaches: 'कॉकरोच', 'rats-mice': 'चूहे', mosquitoes: 'मच्छर', 'bed-bugs': 'खटमल', ants: 'चींटियाँ', flies: 'मक्खियाँ', 'bees-wasps': 'मधुमक्खी या ततैया', 'wood-damaging-insects': 'लकड़ी को नुकसान पहुँचाने वाले कीट', 'multiple-pest-problems': 'एक से अधिक प्रकार की कीट समस्या', unsure: 'पता नहीं', 'pipeline-drain-sewer-pest-issue': 'पाइपलाइन / नाली / सीवर में कीट समस्या', other: 'अन्य समस्या' },
    en: { termites: 'Termites', cockroaches: 'Cockroaches', 'rats-mice': 'Rats or mice', mosquitoes: 'Mosquitoes', 'bed-bugs': 'Bed bugs', ants: 'Ants', flies: 'Flies', 'bees-wasps': 'Bees or wasps', 'wood-damaging-insects': 'Wood-damaging insects', 'multiple-pest-problems': 'Multiple pest problems', unsure: 'Not sure', 'pipeline-drain-sewer-pest-issue': 'Pipeline / drain / sewer pest concern', other: 'Something else' }
  };
  problemChoices.forEach((choice) => choice.addEventListener('click', () => {
    const value = choice.dataset.problemChoice;
    if (!problemSelect || ![...problemSelect.options].some((option) => option.value === value)) return;
    problemSelect.value = value;
    problemChoices.forEach((item) => item.setAttribute('aria-pressed', String(item === choice)));
    if (problemStatus) problemStatus.textContent = root.lang === 'hi'
      ? `${problemNames.hi[value]} चुना गया। Enquiry Form में समस्या भर दी गई है।`
      : `${problemNames.en[value]} selected. The enquiry form has been prefilled.`;
    form?.scrollIntoView({ behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'center' });
    problemSelect.focus({ preventScroll: true });
  }));
  problemSelect?.addEventListener('change', () => {
    problemChoices.forEach((item) => item.setAttribute('aria-pressed', String(item.dataset.problemChoice === problemSelect.value)));
  });

  if ('IntersectionObserver' in window && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const revealObserver = new IntersectionObserver((entries, observer) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -35px 0px' });
    document.documentElement.classList.add('has-scroll-reveal');
    document.querySelectorAll('[data-reveal]').forEach((element) => revealObserver.observe(element));
  }

  const heroArt = document.querySelector('.hero-art');
  if (heroArt && window.matchMedia('(hover: hover) and (pointer: fine) and (prefers-reduced-motion: no-preference)').matches) {
    heroArt.addEventListener('pointermove', (event) => {
      const bounds = heroArt.getBoundingClientRect();
      const x = (event.clientX - bounds.left) / bounds.width - 0.5;
      const y = (event.clientY - bounds.top) / bounds.height - 0.5;
      heroArt.style.transform = `perspective(1100px) rotateY(${x * 7}deg) rotateX(${-y * 6}deg)`;
    });
    heroArt.addEventListener('pointerleave', () => { heroArt.style.transform = ''; });
  }

  if (year) year.textContent = String(new Date().getFullYear());
  setLanguage('hi');
})();
