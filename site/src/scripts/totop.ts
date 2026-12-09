// Floating "back to top" button: shown after one screen of scrolling, returns to the top and puts focus on the first link.
const toTop = document.getElementById('to-top') as HTMLButtonElement | null;
if (toTop) {
  let ticking = false;
  const update = () => {
    ticking = false;
    toTop.hidden = window.scrollY < window.innerHeight;
  };
  window.addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
  window.addEventListener('resize', update);
  toTop.addEventListener('click', () => {
    const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
    // The button hides at the top, so keep keyboard focus somewhere real: the first link of the page.
    document.querySelector<HTMLElement>('a.brand')?.focus({ preventScroll: true });
  });
  update();
}
