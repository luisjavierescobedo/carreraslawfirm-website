/* SMS consent notice ("One last step" / "Un último paso"), shared by every page.
 *
 * Shows before any call (tel:), text (sms:) or WhatsApp (wa.me) link, once per browser:
 * accepting stores clf_sms_consent in localStorage and later clicks go straight to the channel.
 * Closing without accepting stores nothing and the channel does not open.
 * On a lead form, closing without accepting still sends the lead, with sms_consent = no and no notice text.
 *
 * Every form of the site and every consent go to ONE Formspree form, FORMSPREE_ENDPOINT below
 * (task K). Each submission arrives by email at info@carreraslawfirm.com and stays in Formspree.
 * Form leads carry the SMS consent in the same submission (window.CLF_sendLead).
 * Consents given from a call, text or WhatsApp link are sent on their own; sending never blocks the channel.
 */
const FORMSPREE_ENDPOINT = 'https://formspree.io/f/xyejenby';

(function () {
  var STORAGE_KEY = 'clf_sms_consent';
  var lang = (document.documentElement.lang || 'en').toLowerCase().indexOf('es') === 0 ? 'es' : 'en';
  var T = {
    en: {
      title: 'One last step',
      intro: 'We’d like to keep you updated about your case via text message.',
      name: 'Full Name', phone: 'Phone',
      legal: 'By continuing, you agree to receive SMS/text messages from Carreras Law Firm. Message &amp; data rates may apply. Reply STOP to opt out. See our <a href="/terms/" target="_blank">Terms</a> and <a href="/privacy-policy/" target="_blank">Privacy Policy</a>.',
      cont: 'Continue', close: 'Close'
    },
    es: {
      title: 'Un último paso',
      intro: 'Nos gustaría mantenerte informado sobre tu caso por mensaje de texto.',
      name: 'Nombre Completo', phone: 'Teléfono',
      legal: 'Al continuar, aceptas recibir mensajes SMS/texto de Carreras Law Firm. Pueden aplicar cargos por mensajes y datos. Responde STOP para cancelar. Ve nuestros <a href="/terms/" target="_blank">Términos</a> y <a href="/es/politica-de-privacidad/" target="_blank">Política de Privacidad</a>.',
      cont: 'Continuar', close: 'Cerrar'
    }
  }[lang];

  var CSS = '' +
    '.cc-overlay{display:none;position:fixed;inset:0;z-index:200;background:rgba(15,15,15,.55);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);align-items:center;justify-content:center;padding:20px;font-family:"SC Manrope","Manrope",system-ui,sans-serif;}' +
    '.cc-overlay.open{display:flex;}' +
    '.cc-overlay *{box-sizing:border-box;}' +
    '.cc-modal{background:#fff;border-radius:32px;padding:36px;max-width:440px;width:100%;display:flex;flex-direction:column;gap:18px;box-shadow:0 24px 64px rgba(0,0,0,.2);position:relative;color:#0F0F0F;text-align:left;}' +
    '.cc-close{position:absolute;top:16px;right:16px;background:none;border:none;cursor:pointer;color:rgba(15,15,15,.40);padding:4px;line-height:0;}' +
    '.cc-close svg{width:20px;height:20px;stroke:currentColor;fill:none;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round;}' +
    '.cc-title{font-family:"SC General Sans","General Sans",system-ui,sans-serif;font-weight:600;font-size:22px;letter-spacing:-0.03em;margin:0;line-height:1.1;color:#0F0F0F;}' +
    '.cc-modal p{font-size:14px;color:rgba(15,15,15,.60);margin:0;line-height:1.45;}' +
    '.cc-fields{display:flex;flex-direction:column;gap:12px;}' +
    '.cc-lbl{display:flex;flex-direction:column;gap:5px;font-size:11px;letter-spacing:.06em;color:rgba(15,15,15,.60);text-transform:uppercase;font-weight:500;margin:0;}' +
    '.cc-field{font-family:"SC Manrope","Manrope",system-ui,sans-serif;font-size:15px;letter-spacing:-0.02em;color:#0F0F0F;background:#FEF9F6;border:1.5px solid #E8E2DC;border-radius:10px;padding:13px 14px;transition:border-color 240ms cubic-bezier(.32,.72,.24,1);width:100%;margin:0;}' +
    '.cc-field:focus{outline:none;border-color:#002FA7;box-shadow:0 0 0 4px rgba(0,47,167,.08);}' +
    '.cc-modal p.cc-legal{font-size:12px;color:rgba(15,15,15,.40);line-height:1.45;margin:0;}' +
    '.cc-legal a{color:#002FA7;text-decoration:none;}' +
    '.cc-submit{font-family:"SC General Sans","General Sans",system-ui,sans-serif;font-weight:500;font-size:17px;letter-spacing:-0.02em;border:none;border-radius:999px;padding:18px 32px;cursor:pointer;display:flex;width:100%;align-items:center;justify-content:center;background:#002FA7;color:#FEF9F6;transition:background 240ms cubic-bezier(.32,.72,.24,1);}' +
    '.cc-submit:hover{background:#003ED1;}';

  var HTML = '' +
    '<div class="cc-modal" role="dialog" aria-modal="true" aria-labelledby="consentTitle">' +
      '<button class="cc-close" type="button" aria-label="' + T.close + '"><svg viewBox="0 0 24 24"><line x1="18" x2="6" y1="6" y2="18"></line><line x1="6" x2="18" y1="6" y2="18"></line></svg></button>' +
      '<p class="cc-title" id="consentTitle">' + T.title + '</p>' +
      '<p>' + T.intro + '</p>' +
      '<div class="cc-fields" id="consentFields">' +
        '<label class="cc-lbl"><span>' + T.name + '</span><input autocomplete="name" class="cc-field" id="consentName" placeholder="Maria de la Garza"></label>' +
        '<label class="cc-lbl"><span>' + T.phone + '</span><input autocomplete="tel" class="cc-field" id="consentPhone" placeholder="(956) 555-0123"></label>' +
      '</div>' +
      '<div aria-hidden="true" style="position:absolute;left:-9999px;top:-9999px;"><input autocomplete="off" id="consentWebsite" name="_gotcha" tabindex="-1" type="text"></div>' +
      '<p class="cc-legal" id="consentLegal">' + T.legal + '</p>' +
      '<button class="cc-submit" id="consentSubmit" type="button"><span>' + T.cont + '</span></button>' +
    '</div>';

  var overlay, callback = null, hasContactInfo = false, openedAt = 0, pending = null;
  function $(id) { return document.getElementById(id); }

  function build() {
    if (overlay) return;
    var style = document.createElement('style');
    style.textContent = CSS;
    document.head.appendChild(style);
    overlay = document.createElement('div');
    overlay.className = 'cc-overlay';
    overlay.id = 'consentOverlay';
    overlay.innerHTML = HTML;
    document.body.appendChild(overlay);
    overlay.querySelector('.cc-close').addEventListener('click', dismissConsent);
    $('consentSubmit').addEventListener('click', submitConsent);
    overlay.addEventListener('click', function (e) { if (e.target === overlay) dismissConsent(); });
    overlay.querySelectorAll('.cc-field').forEach(function (f) {
      f.addEventListener('focus', function () { f.style.borderColor = ''; });
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && overlay.classList.contains('open')) dismissConsent();
    });
  }

  function hasConsent() {
    try { return !!localStorage.getItem(STORAGE_KEY); } catch (e) { return false; }
  }
  function storeConsent() {
    try { localStorage.setItem(STORAGE_KEY, new Date().toISOString()); } catch (e) { /* private mode: ask again next time */ }
  }

  function pageUrl() { return location.origin + location.pathname; }

  function post(data, keepalive) {
    if (!FORMSPREE_ENDPOINT) return Promise.resolve(false);
    try {
      return fetch(FORMSPREE_ENDPOINT, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify(data),
        keepalive: !!keepalive
      }).then(function (r) { return r.ok; }).catch(function () { return false; });
    } catch (e) {
      return Promise.resolve(false);
    }
  }

  // Consent given from a call / text / WhatsApp link (no lead form): its own submission.
  function saveConsent(data) {
    data._subject = 'Consentimiento SMS · ' + location.pathname + ' · ' + (data.name || '');
    data.form = 'sms_consent_' + data.channel;
    return post(data, true);
  }

  // Lead from a form. fields: form, name, phone and whatever that form asks; consent: from openConsent's callback.
  // Resolves true only when Formspree answered OK.
  function sendLead(fields, consent) {
    var data = {
      _subject: 'Nuevo lead web · ' + location.pathname + ' · ' + (fields.name || ''),
      source_page: pageUrl(),
      language: fields.language || lang
    };
    var k;
    for (k in fields) if (fields[k] !== undefined && fields[k] !== '') data[k] = fields[k];
    consent = consent || {};
    for (k in consent) data[k] = consent[k];
    return post(data, false);
  }

  // Message shown when a lead could not be sent: phone and WhatsApp, never a false "thank you".
  function leadError(l) {
    return (l || lang) === 'es'
      ? 'No pudimos enviar tus datos. Llámanos al <a href="tel:+13466802695">(346) 680-2695</a> o escríbenos por WhatsApp al <a class="wa-link" href="https://wa.me/19563286064" rel="noreferrer" target="_blank">(956) 328-6064</a>.'
      : 'We could not send your information. Please call us at <a href="tel:+13466802695">(346) 680-2695</a> or message us on WhatsApp at <a class="wa-link" href="https://wa.me/19563286064" rel="noreferrer" target="_blank">(956) 328-6064</a>.';
  }

  function channelOf(href) {
    if (/^tel:/i.test(href)) return 'call';
    if (/^sms:/i.test(href)) return 'sms';
    return 'whatsapp';
  }

  // opts: { hasName, hasPhone, callback } (lead forms; callback gets the consent fields, yes or no) or { channel, href, newTab } (links)
  function openConsent(opts) {
    build();
    opts = opts || {};
    hasContactInfo = !!(opts.hasName && opts.hasPhone);
    var fields = $('consentFields');
    if (hasContactInfo) {
      fields.style.display = 'none';
      $('consentName').value = opts.hasName;
      $('consentPhone').value = opts.hasPhone;
    } else {
      fields.style.display = 'flex';
      $('consentName').value = '';
      $('consentPhone').value = '';
    }
    $('consentWebsite').value = '';
    openedAt = Date.now();
    callback = opts.callback || null;
    pending = opts.href ? { channel: opts.channel, href: opts.href, newTab: !!opts.newTab } : null;
    overlay.classList.add('open');
    if (!hasContactInfo) setTimeout(function () { $('consentName').focus(); }, 50);
  }

  function closeConsent() {
    if (overlay) overlay.classList.remove('open');
  }

  // The visitor closed the notice without accepting (X, click outside, Escape).
  // Links: the channel does not open, as before. Lead forms: the lead IS sent, with sms_consent = no and no notice text.
  function dismissConsent() {
    var cb = callback;
    callback = null;
    pending = null;
    closeConsent();
    if (cb) cb({ sms_consent: 'no', _gotcha: '' });
  }

  function submitConsent() {
    // Anti-spam: honeypot and minimum time open (same rules as before)
    if ($('consentWebsite').value) { closeConsent(); return; }
    if (Date.now() - openedAt < 2000) { closeConsent(); return; }
    var n = $('consentName').value.trim();
    var p = $('consentPhone').value.trim();
    if (!hasContactInfo && (!n || !p)) {
      if (!n) $('consentName').style.borderColor = '#7A1F0F';
      if (!p) $('consentPhone').style.borderColor = '#7A1F0F';
      return;
    }
    var cb = callback, go = pending;
    closeConsent();
    callback = null;
    pending = null;
    if (go) {
      storeConsent();
      saveConsent({
        name: n,
        phone: p,
        channel: go.channel,
        source_page: pageUrl(),
        language: lang,
        sms_consent: 'yes',
        sms_consent_text: $('consentLegal').textContent.trim(),
        sms_consent_at: new Date().toISOString(),
        _gotcha: ''
      });
      window.dataLayer = window.dataLayer || [];
      window.dataLayer.push({ event: 'sms_consent', channel: go.channel, page: location.pathname });
      if (go.newTab) window.open(go.href, '_blank', 'noopener');
      else window.location.href = go.href;
    }
    if (cb) {
      storeConsent(); // lead forms: same mark as the phone/text/WhatsApp notice
      // The consent travels in the same submission as the lead.
      cb({
        sms_consent: 'yes',
        sms_consent_text: $('consentLegal').textContent.trim(),
        sms_consent_at: new Date().toISOString(),
        _gotcha: ''
      });
    }
  }

  document.addEventListener('click', function (e) {
    if (e.defaultPrevented || e.button !== 0) return;
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a) return;
    var href = a.getAttribute('href');
    if (!/^(tel:|sms:)/i.test(href) && !/^https?:\/\/(api\.)?wa\.me\//i.test(href)) return;
    if (hasConsent()) return; // already accepted in this browser: go straight to the channel
    e.preventDefault();
    openConsent({ channel: channelOf(href), href: a.href || href, newTab: a.target === '_blank' });
  });

  window.openConsent = openConsent;
  window.closeConsent = dismissConsent;
  window.submitConsent = submitConsent;
  window.saveConsent = saveConsent;
  window.CLF_sendLead = sendLead;
  window.CLF_leadError = leadError;
})();
