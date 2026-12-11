/* Short intake form of the city pages (Houston and the Valley cities).
 * Same flow as the home page form: it asks for name and phone, shows the SMS notice of /assets/js/consent.js
 * and, once the visitor continues, sends the lead with the consent to Formspree (window.CLF_sendLead, task K).
 * The thank-you only shows when Formspree answered OK; otherwise the visitor sees the phone and WhatsApp.
 */
(function () {
  function init(form) {
    var es = (document.documentElement.lang || '').toLowerCase().indexOf('es') === 0;
    var err = form.querySelector('.cp-form__error');
    var btn = form.querySelector('button[type="submit"]');
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var name = form.querySelector('[name="name"]'), phone = form.querySelector('[name="phone"]');
      var what = form.querySelector('[name="what"]'), trap = form.querySelector('[name="_gotcha"]');
      var ok = true;
      [name, phone].forEach(function (f) {
        var bad = !f.value.trim();
        f.setAttribute('aria-invalid', bad ? 'true' : 'false');
        if (bad) ok = false;
      });
      if (!ok) return;
      if (err) err.hidden = true;
      var showError = function () {
        if (!err) return;
        err.innerHTML = window.CLF_leadError ? window.CLF_leadError(es ? 'es' : 'en')
          : (es ? 'No pudimos enviar tus datos. Llámanos al (346) 680-2695.' : 'We could not send your information. Please call (346) 680-2695.');
        err.hidden = false;
      };
      var send = function (consent) {
        if (typeof window.CLF_sendLead !== 'function') { showError(); return; }
        var label = btn.textContent;
        btn.disabled = true;
        btn.textContent = es ? 'Enviando…' : 'Sending…';
        consent = consent || {};
        if (trap && trap.value) consent._gotcha = trap.value;
        window.CLF_sendLead({
          form: 'city', name: name.value.trim(), phone: phone.value.trim(),
          what_happened: what ? what.value.trim() : '', language: es ? 'es' : 'en'
        }, consent).then(function (sent) {
          btn.disabled = false;
          btn.textContent = label;
          if (!sent) { showError(); return; }
          var first = name.value.trim().split(' ')[0];
          var thanks = form.parentNode.querySelector('.cp-form__thanks');
          thanks.querySelector('strong').textContent = (es ? '¡Gracias, ' : 'Thank you, ') + first + '!';
          form.hidden = true;
          thanks.hidden = false;
          window.dataLayer = window.dataLayer || [];
          window.dataLayer.push({ event: 'city_form_submit', source_page: location.origin + location.pathname });
        });
      };
      if (typeof window.openConsent === 'function') {
        window.openConsent({ hasName: name.value.trim(), hasPhone: phone.value.trim(), callback: send });
      } else {
        showError();
      }
    });
  }
  document.addEventListener('DOMContentLoaded', function () {
    Array.prototype.forEach.call(document.querySelectorAll('form.cp-form'), init);
  });
})();
