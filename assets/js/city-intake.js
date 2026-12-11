/* Short intake form of the city pages (blocks D and E).
 * Same flow as the home page form: it asks for name and phone, shows the SMS notice of /assets/js/consent.js
 * (which stores clf_sms_consent on accept) and then thanks the visitor. Like the home form, it is not connected
 * to any inbox yet: nothing is sent anywhere.
 */
(function () {
  function init(form) {
    var es = (document.documentElement.lang || '').toLowerCase().indexOf('es') === 0;
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var name = form.querySelector('[name="name"]'), phone = form.querySelector('[name="phone"]');
      var ok = true;
      [name, phone].forEach(function (f) {
        var bad = !f.value.trim();
        f.setAttribute('aria-invalid', bad ? 'true' : 'false');
        if (bad) ok = false;
      });
      if (!ok) return;
      var done = function () {
        var first = name.value.trim().split(' ')[0];
        var thanks = form.parentNode.querySelector('.cp-form__thanks');
        thanks.querySelector('strong').textContent = (es ? '¡Gracias, ' : 'Thank you, ') + first + '!';
        form.hidden = true;
        thanks.hidden = false;
        window.dataLayer = window.dataLayer || [];
        window.dataLayer.push({ event: 'city_form_submit', page: location.pathname });
      };
      if (typeof window.openConsent === 'function') {
        window.openConsent({ hasName: name.value.trim(), hasPhone: phone.value.trim(), callback: done });
      } else {
        done();
      }
    });
  }
  document.addEventListener('DOMContentLoaded', function () {
    Array.prototype.forEach.call(document.querySelectorAll('form.cp-form'), init);
  });
})();
