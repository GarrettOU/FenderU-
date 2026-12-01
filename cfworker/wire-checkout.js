/* Reconnects fenderu.com's buttons to the checkout code already on the page.
   The deployed index.html lost its onclick/onchange attributes, so every
   button did nothing. This binds the same calls those attributes made.
   Elements that still carry their own handler are left alone. */
(function(){
  if (window.__fuWired) return;
  window.__fuWired = true;

  function on(el, ev, fn){
    if (!el || el.hasAttribute('on' + ev)) return;
    el.addEventListener(ev, fn);
  }
  function all(sel){ return Array.prototype.slice.call(document.querySelectorAll(sel)); }
  function call(name){
    var args = Array.prototype.slice.call(arguments, 1);
    return function(){ if (typeof window[name] === 'function') window[name].apply(null, args); };
  }

  function wire(){
    on(document.getElementById('cartBtn'), 'click', call('openCart'));
    all('.sb-btn, .btn-primary, .buy-btn, .big-cta-btn').forEach(function(b){ on(b, 'click', call('addToCart')); });

    var wrap = document.getElementById('modalWrap');
    on(wrap, 'click', function(e){ if (typeof handleModalBg === 'function') handleModalBg(e); });
    all('#modalWrap .modal-close').forEach(function(b){ on(b, 'click', call('closeModal')); });

    on(document.querySelector('[aria-label="Decrease quantity"]'), 'click', call('changeQty', -1));
    on(document.querySelector('[aria-label="Increase quantity"]'), 'click', call('changeQty', 1));
    all('.cart-remove').forEach(function(b){ on(b, 'click', call('removeFromCart')); });

    var step1 = document.getElementById('coStep1');
    if (step1) {
      var filled = document.getElementById('cartFilled'), empty = document.getElementById('cartEmpty');
      if (filled) all('#cartFilled .co-next').forEach(function(b){ on(b, 'click', call('goStep', 2)); });
      if (empty) all('#cartEmpty .co-next').forEach(function(b){ on(b, 'click', call('addToCart')); });
      all('#coStep1 .co-keep').forEach(function(b){ on(b, 'click', call('closeModal')); });
    }
    all('#coStep2 .co-back').forEach(function(b){ on(b, 'click', call('goStep', 1)); });
    all('#coStep2 .co-next').forEach(function(b){ on(b, 'click', call('goStep', 3)); });
    all('#coStep3 .co-back').forEach(function(b){ on(b, 'click', call('goStep', 2)); });
    on(document.getElementById('placeOrderBtn'), 'click', call('placeOrder'));

    all('input[name="carrier"]').forEach(function(r){
      on(r, 'change', function(){ if (typeof setCarrier === 'function') setCarrier(r.value); });
    });
    all('input[name="paymethod"]').forEach(function(r){
      on(r, 'change', function(){ if (typeof setPayMethod === 'function') setPayMethod(r.value); });
    });

    all('.faq-q').forEach(function(q){
      on(q, 'click', function(){ if (typeof toggleFaq === 'function') toggleFaq(q); });
    });
  }

  function shipping(){
    var v = function(id){ return typeof coVal === 'function' ? coVal(id) : ''; };
    return {
      qty: window.qty,
      first: v('coFirst'), last: v('coLast'), email: v('coEmail'), phone: v('coPhone'),
      addr1: v('coAddr1'), addr2: v('coAddr2'), city: v('coCity'), state: v('coState'), zip: v('coZip')
    };
  }
  function postJson(url, body){
    return fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) })
      .then(function(r){ return r.json().then(function(j){ if (!r.ok) throw new Error(j.error || r.status); return j; }); });
  }
  function track(){
    if (typeof fuTrack === 'function' && typeof orderTotal === 'function') fuTrack('AddPaymentInfo', { value: orderTotal(window.qty), currency: 'USD' });
  }

  /* Card payments through Stripe, when the Worker has a Stripe key.
     Any failure falls back to the page's PayPal card checkout. */
  function cardViaStripe(){
    var btn = document.getElementById('placeOrderBtn');
    var label = btn ? btn.innerHTML : '';
    if (btn) { btn.disabled = true; btn.textContent = 'Opening secure checkout\u2026'; }
    postJson('/api/checkout', shipping())
      .then(function(j){ if (!j.url) throw new Error('no url'); track(); window.location.href = j.url; })
      .catch(function(){
        if (btn) { btn.disabled = false; btn.innerHTML = label; }
        if (typeof checkoutPayPal === 'function') checkoutPayPal();
      });
  }

  /* One payment section, one Place Order button. The buyer picks how to pay
     above the button (credit card preselected, as most US buyers use it) and
     the button's label says where it goes next. */
  var method = 'card', venmoReady = false;
  /* PayPal's own buttons, by method, once the PayPal SDK has drawn them. */
  var sdkSlots = {};
  var NOTES = {
    card: window.FU_CARD_CHECKOUT
      ? 'Secure checkout by Stripe. We never see or store your card number.'
      : 'Your card is processed on PayPal\u2019s secure form. No PayPal account needed. We never see or store your card number.',
    paypal: 'You\u2019ll finish paying on PayPal\u2019s secure page.',
    venmo: 'Approve the payment in your Venmo app.'
  };

  function option(value, name, sub){
    var l = document.createElement('label');
    l.className = 'pm-opt' + (value === method ? ' selected' : '');
    l.innerHTML = '<input type="radio" name="fuPay" value="' + value + '"' + (value === method ? ' checked' : '') + '>' +
      '<span class="pm-main"><span class="pm-name">' + name + '</span><span class="pm-sub">' + sub + '</span></span>';
    l.querySelector('input').addEventListener('change', function(){ choose(value); });
    return l;
  }

  function choose(m){
    method = m;
    all('#fuPayList .pm-opt').forEach(function(l){
      var on = l.querySelector('input').value === m;
      l.classList.toggle('selected', on);
      l.querySelector('input').checked = on;
    });
    var btn = document.getElementById('placeOrderBtn');
    /* A method with its own PayPal-drawn button takes the Place Order spot. */
    var slot = sdkSlots[m] || null;
    if (btn) {
      var total = document.getElementById('placeTotal');
      var t = total ? total.textContent : '';
      var lead = m === 'paypal' ? 'Continue to PayPal' : 'Continue to Payment';
      btn.innerHTML = lead + ' \u2014 <span id="placeTotal">' + t + '</span>';
      btn.style.display = slot ? 'none' : '';
    }
    Object.keys(sdkSlots).forEach(function(k){ sdkSlots[k].style.display = sdkSlots[k] === slot ? '' : 'none'; });
    var note = document.querySelector('#coStep3 .co-secure');
    if (note) note.textContent = '\ud83d\udd12 ' + NOTES[m];
  }

  function buildPayment(){
    var step = document.getElementById('coStep3');
    var old = step && step.querySelector('.pay-accepted');
    if (!old || document.getElementById('fuPayList')) return;
    var list = document.createElement('div');
    list.className = 'pm-list';
    list.id = 'fuPayList';
    list.setAttribute('role', 'radiogroup');
    list.appendChild(option('card', 'Credit or debit card', window.FU_CARD_CHECKOUT
      ? 'Visa, Mastercard, Amex, Discover, Apple Pay, Google Pay'
      : 'Visa, Mastercard, Amex, Discover'));
    list.appendChild(option('paypal', 'PayPal', 'Pay with your PayPal account'));
    old.parentNode.replaceChild(list, old);
    choose('card');
    if (window.FU_PAYPAL_CLIENT_ID) loadPayPalButtons(list);
  }

  /* With PayPal REST keys on the Worker, PayPal draws its own buttons: PayPal,
     Venmo, and (when Stripe is off) its card form. Each takes the Place Order
     button's spot when its method is chosen, so there is still one button.
     Every payment is created and captured through /api/paypal/* and recorded
     the moment it completes; nothing goes through the old PayPal Standard
     link. Venmo is only offered when PayPal says this buyer can use it. */
  function loadPayPalButtons(list){
    var s = document.createElement('script');
    s.src = 'https://www.paypal.com/sdk/js?client-id=' + encodeURIComponent(window.FU_PAYPAL_CLIENT_ID) +
      '&components=buttons&enable-funding=venmo,card&disable-funding=paylater,credit&currency=USD&intent=capture';
    s.onload = function(){
      if (!window.paypal || !paypal.Buttons) return;
      var btn = document.getElementById('placeOrderBtn');
      if (!btn) return;
      var NAMES = { paypal: 'PayPal', venmo: 'Venmo', card: 'Your card' };

      function draw(m, fundingSource, onReady){
        var orderId = null;
        var button = paypal.Buttons({
          fundingSource: fundingSource,
          style: { height: 48, shape: 'rect' },
          onClick: function(data, actions){
            if (typeof validateCheckout === 'function' && !validateCheckout()) { if (typeof goStep === 'function') goStep(2); return actions.reject(); }
            track();
            return actions.resolve();
          },
          createOrder: function(){
            var b = shipping(); b.method = m;
            return postJson('/api/paypal/order', b).then(function(j){ orderId = j.id; return j.id; });
          },
          onApprove: function(data){
            return postJson('/api/paypal/capture', { id: data.orderID || orderId }).then(function(){
              window.location.href = window.location.pathname + '?thanks=1&q=' + (window.qty || 1);
            });
          },
          onError: function(){
            var note = document.querySelector('#coStep3 .co-secure');
            if (note) note.textContent = NAMES[m] + ' didn\u2019t go through. Nothing was charged. Please try again or choose another way to pay.';
          }
        });
        if (!button.isEligible()) return;
        var slot = document.createElement('div');
        slot.id = 'fuPay_' + m;
        slot.style.cssText = 'flex:1;display:none';
        btn.parentNode.insertBefore(slot, btn.nextSibling);
        button.render(slot).then(function(){
          sdkSlots[m] = slot;
          if (onReady) onReady();
          choose(method);
        });
      }

      draw('paypal', paypal.FUNDING.PAYPAL);
      if (!window.FU_CARD_CHECKOUT) draw('card', paypal.FUNDING.CARD);
      draw('venmo', paypal.FUNDING.VENMO, function(){
        venmoReady = true;
        list.appendChild(option('venmo', 'Venmo', 'Pay with the Venmo app'));
      });
    };
    document.head.appendChild(s);
  }

  function setupPayment(){
    if (typeof window.placeOrder !== 'function') return;
    window.placeOrder = function(){
      if (typeof validateCheckout === 'function' && !validateCheckout()) { if (typeof goStep === 'function') goStep(2); return; }
      if (method === 'card' && window.FU_CARD_CHECKOUT) return cardViaStripe();
      if (typeof checkoutPayPal === 'function') return checkoutPayPal();
    };
    window.setPayMethod = function(m){ if (m === 'card' || m === 'paypal' || (m === 'venmo' && venmoReady)) choose(m); };
    buildPayment();
    /* The page's own total updater rewrites #placeTotal; keep the label. */
    if (typeof window.updateTotals === 'function') {
      var orig = window.updateTotals;
      window.updateTotals = function(){ var r = orig.apply(this, arguments); if (document.getElementById('fuPayList')) choose(method); return r; };
    }
  }

  function start(){ wire(); setupPayment(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();

/* Click counter (1 Dec 2026). Add to Cart, Proceed to Checkout and Continue to
   Payment each send one beacon to /api/track, before the page moves on to
   PayPal, so every buy click is counted. Carries the visit's ?from= tag and
   referring site; nothing about the buyer. */
(function(){
  if (window.__fuTrack) return;
  window.__fuTrack = true;
  var tag = '', ref = '';
  try {
    var m = /[?&]from=([^&#]*)/.exec(location.search);
    tag = m ? decodeURIComponent(m[1]) : (sessionStorage.getItem('fu_from') || '');
    if (tag) sessionStorage.setItem('fu_from', tag);
    var r = document.referrer ? new URL(document.referrer).hostname : '';
    if (r && !/fenderu\.com$/.test(r)) sessionStorage.setItem('fu_ref', r);
    ref = sessionStorage.getItem('fu_ref') || '';
  } catch (e) {}
  var last = {};
  function send(kind){
    var now = Date.now();
    if (last[kind] && now - last[kind] < 1500) return;
    last[kind] = now;
    var u = '/api/track?kind=' + kind + '&from=' + encodeURIComponent(tag) + '&ref=' + encodeURIComponent(ref);
    try {
      if (navigator.sendBeacon && navigator.sendBeacon(u)) return;
    } catch (e) {}
    try { fetch(u, { method: 'POST', keepalive: true }); } catch (e) {}
  }
  document.addEventListener('click', function(e){
    var b = e.target && e.target.closest ? e.target.closest('button, a') : null;
    if (!b) return;
    var t = (b.textContent || '').replace(/\s+/g, ' ').trim();
    /* Stripe card checkout: count the buy click, then open Stripe's card page
       with the cart's quantity (the buyer can still change it there). */
    if (window.FU_STRIPE_LINK && (/^Proceed to Checkout/i.test(t) || b.id === 'placeOrderBtn')) {
      e.preventDefault(); e.stopImmediatePropagation();
      send('pay');
      var q = parseInt(window.qty, 10); q = q > 0 && q < 100 ? q : 1;
      window.location.href = window.FU_STRIPE_LINK + '?client_reference_id=' + encodeURIComponent((tag || 'site').replace(/[^a-z0-9_-]/gi, '').slice(0, 40) || 'site');
      return;
    }
    if (/^Add to Cart/i.test(t)) send('cart');
    else if (/^Proceed to Checkout/i.test(t)) send('start');
    else if (b.id === 'placeOrderBtn' || (b.closest('#coStep3') && /^(Continue to (Payment|PayPal)|Place Order)/i.test(t))) send('pay');
  }, true);
})();
