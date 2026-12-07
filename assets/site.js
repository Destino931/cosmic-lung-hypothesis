(() => {
  const menuToggle = document.getElementById('menuToggle');
  const nav = document.getElementById('nav');
  if (menuToggle && nav) {
    menuToggle.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      menuToggle.setAttribute('aria-expanded', String(open));
      menuToggle.setAttribute('aria-label', open ? 'Close navigation' : 'Open navigation');
    });
    nav.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
      nav.classList.remove('open'); menuToggle.setAttribute('aria-expanded', 'false');
    }));
  }
  const revealItems = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(entries => entries.forEach(entry => {
      if (entry.isIntersecting) { entry.target.classList.add('visible'); io.unobserve(entry.target); }
    }), { threshold: 0.08 });
    revealItems.forEach(el => io.observe(el));
  } else revealItems.forEach(el => el.classList.add('visible'));

  const canvas = document.getElementById('starfield');
  if (canvas && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const ctx = canvas.getContext('2d');
    let stars = [], width = 0, height = 0, raf = 0;
    function resize() {
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      const rect = canvas.getBoundingClientRect(); width = rect.width; height = rect.height;
      canvas.width = Math.floor(width * dpr); canvas.height = Math.floor(height * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const n = Math.min(115, Math.max(35, Math.floor(width * height / 8500)));
      stars = Array.from({length:n}, () => ({x:Math.random()*width,y:Math.random()*height,r:Math.random()*1.25+.2,a:Math.random()*.55+.12,s:Math.random()*.18+.025,p:Math.random()*Math.PI*2}));
    }
    function draw(t) {
      ctx.clearRect(0,0,width,height);
      for (const s of stars) {
        const alpha = s.a * (.7 + .3*Math.sin(t*.0005+s.p));
        ctx.beginPath(); ctx.arc(s.x,s.y,s.r,0,Math.PI*2); ctx.fillStyle=`rgba(166,220,232,${alpha})`; ctx.fill();
        s.y -= s.s; if (s.y < -3) { s.y=height+3; s.x=Math.random()*width; }
      }
      raf = requestAnimationFrame(draw);
    }
    resize(); raf = requestAnimationFrame(draw);
    window.addEventListener('resize', () => { cancelAnimationFrame(raf); resize(); raf=requestAnimationFrame(draw); }, {passive:true});
  }
})();
