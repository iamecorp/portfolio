// Minimal cart logic: add items from product cards, render into drawer, update badge
(function(){
  const cart = [];
  const $$ = (sel, root=document) => Array.from(root.querySelectorAll(sel));
  const $ = (sel, root=document) => root.querySelector(sel);

  const cartLink = $('#cart-link');
  const badge = $('.cart-count');
  const cartSection = $('#cart');
  const itemsRoot = $('.cart__items');

  function renderCart(){
    itemsRoot.innerHTML = '';
    cart.forEach((it, idx) => {
      const el = document.createElement('article');
      el.className = 'cart__item';
      el.innerHTML = `
        <img src="${it.image}" alt="${it.title}" />
        <div class="cart__info">
          <h4>${it.title}</h4>
          <p>Price: <span class="price--accent">$${it.price}</span></p>
          <p>Qty: ${it.qty}</p>
        </div>
        <a href="#" class="cart__remove" data-idx="${idx}" aria-label="Remove">×</a>
      `;
      itemsRoot.appendChild(el);
    });
    badge.textContent = cart.reduce((s,i)=>s+i.qty,0);
  }

  function addToCart(data){
    const existing = cart.find(i => i.title===data.title && i.image===data.image);
    if(existing){ existing.qty += 1; }
    else { cart.push({ ...data, qty: 1 }); }
    renderCart();
    // open drawer
    location.hash = '#cart';
  }

  // Bind add-to-cart on price buttons
  $$('.add-to-cart').forEach(btn => {
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      const card = btn.closest('.product');
      const data = {
        title: card.dataset.title,
        price: Number(card.dataset.price || '52'),
        image: card.dataset.image
      };
      addToCart(data);
    });
  });

  // Remove from cart
  itemsRoot.addEventListener('click', (e) => {
    const a = e.target.closest('.cart__remove');
    if(!a) return;
    e.preventDefault();
    const idx = Number(a.dataset.idx);
    if(Number.isInteger(idx)){
      cart.splice(idx,1);
      renderCart();
    }
  });
})();
