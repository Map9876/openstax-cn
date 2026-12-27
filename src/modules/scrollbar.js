// 右侧半透明宽矩形拖动滚条：拖一次可达整页任意高度，无需连续手指滑动
const TRACK_W = 14;
const THUMB_W = 22;
const MIN_THUMB_H = 72;

export function bindScrollbar() {
  const track = document.createElement('div');
  track.className = 'cn-scrollbar';
  track.setAttribute('aria-hidden', 'true');
  const thumb = document.createElement('div');
  thumb.className = 'cn-scrollbar-thumb';
  track.appendChild(thumb);
  document.body.appendChild(track);

  let dragging = false;
  let startY = 0;
  let startScroll = 0;
  let startThumbTop = 0;
  let idleTimer = 0;
  let raf = 0;

  const metrics = () => {
    const doc = document.documentElement;
    const vh = window.innerHeight || doc.clientHeight;
    const maxScroll = Math.max(0, doc.scrollHeight - vh);
    const trackH = track.clientHeight || vh;
    const thumbH = maxScroll > 0
      ? Math.max(MIN_THUMB_H, Math.min(trackH, (vh / doc.scrollHeight) * trackH))
      : trackH;
    return { maxScroll, trackH, thumbH, travel: trackH - thumbH, scrollY: window.scrollY || doc.scrollTop || 0 };
  };

  const paint = () => {
    const m = metrics();
    const visible = m.maxScroll > 0;
    track.classList.toggle('is-visible', visible);
    track.classList.toggle('is-idle', visible && !dragging);
    if (!visible) {
      thumb.style.height = '0px';
      thumb.style.transform = 'translateY(0px)';
      return;
    }
    const top = m.travel > 0 ? (m.scrollY / m.maxScroll) * m.travel : 0;
    thumb.style.height = `${m.thumbH}px`;
    thumb.style.transform = `translateY(${top}px)`;
  };

  const schedulePaint = () => {
    if (raf) return;
    raf = requestAnimationFrame(() => { raf = 0; paint(); });
  };

  const wake = () => {
    if (!dragging) track.classList.remove('is-idle');
    clearTimeout(idleTimer);
    idleTimer = setTimeout(() => { if (!dragging) track.classList.add('is-idle'); }, 1600);
  };

  const setScrollFromThumbTop = (top, m) => {
    const ratio = m.travel > 0 ? Math.max(0, Math.min(1, top / m.travel)) : 0;
    window.scrollTo({ top: ratio * m.maxScroll, behavior: 'instant' });
  };

  const onPointerDown = (e) => {
    const m = metrics();
    if (m.maxScroll <= 0) return;
    const rect = track.getBoundingClientRect();
    const y = e.clientY - rect.top;
    dragging = true;
    track.classList.add('is-dragging');
    track.classList.remove('is-idle');
    clearTimeout(idleTimer);
    try { track.setPointerCapture(e.pointerId); } catch {}
    if (thumb.contains(e.target)) {
      startY = e.clientY;
      startScroll = m.scrollY;
      startThumbTop = Math.max(0, Math.min(m.travel, (m.scrollY / m.maxScroll) * m.travel));
    } else {
      // 点轨道直接跳到对应位置，再继续拖动
      const top = Math.max(0, Math.min(m.travel, y - m.thumbH / 2));
      startY = e.clientY;
      startScroll = m.scrollY;
      startThumbTop = top;
      setScrollFromThumbTop(top, m);
    }
    e.preventDefault();
    e.stopPropagation();
  };

  const onPointerMove = (e) => {
    if (!dragging) return;
    const m = metrics();
    const delta = (e.clientY - startY) * (m.maxScroll / (m.travel || 1));
    window.scrollTo({ top: Math.max(0, Math.min(m.maxScroll, startScroll + delta)), behavior: 'instant' });
    e.preventDefault();
    e.stopPropagation();
  };

  const onPointerUp = (e) => {
    if (!dragging) return;
    dragging = false;
    track.classList.remove('is-dragging');
    try { track.releasePointerCapture(e.pointerId); } catch {}
    wake();
    e.stopPropagation();
  };

  track.addEventListener('pointerdown', onPointerDown);
  track.addEventListener('pointermove', onPointerMove);
  track.addEventListener('pointerup', onPointerUp);
  track.addEventListener('pointercancel', onPointerUp);
  window.addEventListener('scroll', () => { schedulePaint(); wake(); }, { passive: true });
  window.addEventListener('resize', schedulePaint);
  window.visualViewport?.addEventListener('resize', schedulePaint);
  window.addEventListener('hashchange', () => setTimeout(schedulePaint, 60));
  document.addEventListener('cn:content-change', schedulePaint);
  setInterval(schedulePaint, 700);
  paint();
  wake();
  return { refresh: schedulePaint };
}
