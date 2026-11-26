/* Avatar karakter: hewan dasar + perlengkapan (topi, baju, aksesori, perlengkapan, bingkai). */
(function () {
  const MQ = window.MQ, h = MQ.h;
  MQ.BASES = { kucing: '🐱', anjing: '🐶', kelinci: '🐰', rubah: '🦊', panda: '🐼', harimau: '🐯', katak: '🐸', singa: '🦁' };
  MQ.avatar = function (av, size, shop) {
    av = av || {}; const eq = av.equipped || {}, items = shop || MQ.S.shop || [];
    const em = (id) => { const it = items.find((x) => x.id === id); return it ? it.emoji : ''; };
    const el = h('span', { class: 'avatar' + (eq.frame ? ' f-' + eq.frame : ''), style: { '--s': (size || 64) + 'px' }, role: 'img', 'aria-label': 'Avatar ' + (av.base || 'kucing') },
      h('span', { class: 'ring' }),
      h('span', { class: 'base' }, MQ.BASES[av.base] || '🐱'),
      eq.outfit && h('span', { class: 'outfit' }, em(eq.outfit)),
      eq.hat && h('span', { class: 'hat' }, em(eq.hat)),
      eq.accessory && h('span', { class: 'accessory' }, em(eq.accessory)),
      eq.gear && h('span', { class: 'gear' }, em(eq.gear)),
      eq.frame && h('span', { class: 'framemark' }, em(eq.frame)));
    return el;
  };
})();
