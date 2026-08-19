"""虚拟光标覆盖层：在页面中显示鼠标位置和点击涟漪。

背景：Playwright 的合成输入不会移动操作系统鼠标，但事件经过浏览器输入管线，
页面可收到真实的 mousemove / mousedown。本脚本据此绘制可视化覆盖层：
- 光标绿底白边圆点，位置突变时按距离匀速滑动（插值动画），不瞬移；
- mousedown 时红色圆环扩散，标示点击动作。
专供 --headed 演示使用（pointer-events: none，不影响任何元素交互）。

由 conftest.py 在启用 --show-mouse 时通过 context.add_init_script 注入。
"""

MOUSE_TRACER_SCRIPT = r"""
(() => {
  if (window.__mouseTracer) return;
  window.__mouseTracer = true;
  document.addEventListener('DOMContentLoaded', () => {
    const cursor = document.createElement('div');
    cursor.style.cssText =
      'position:fixed;width:14px;height:14px;border-radius:50%;' +
      'background:rgba(34,170,112,.9);border:2px solid #fff;' +
      'box-shadow:0 0 6px rgba(0,0,0,.4);z-index:2147483646;' +
      'pointer-events:none;transform:translate(-50%,-50%);left:-40px;top:-40px;';
    document.body.appendChild(cursor);

    let cur = null;        // 光标当前逻辑位置
    document.addEventListener('mousemove', e => {
      const to = { x: e.clientX, y: e.clientY };
      if (cur === null) {
        // 首次定位：直接落位，不做动画
        cur = to;
        cursor.style.left = to.x + 'px';
        cursor.style.top = to.y + 'px';
        return;
      }
      const dist = Math.hypot(to.x - cur.x, to.y - cur.y);
      if (dist > 40) {
        // 位置突变（如 Playwright 直接移到目标元素）：按距离匀速滑动
        const dur = Math.min(500, Math.max(150, dist * 0.4));
        cursor.style.transition = `left ${dur}ms ease-out, top ${dur}ms ease-out`;
      } else {
        cursor.style.transition = 'none';
      }
      cursor.style.left = to.x + 'px';
      cursor.style.top = to.y + 'px';
      cur = to;
    }, { passive: true });

    // 点击涟漪：红色扩散圆环
    document.addEventListener('mousedown', e => {
      const ring = document.createElement('div');
      ring.style.cssText =
        `position:fixed;left:${e.clientX}px;top:${e.clientY}px;width:30px;height:30px;` +
        'border-radius:50%;border:3px solid rgba(245,63,63,.9);z-index:2147483646;' +
        'pointer-events:none;transform:translate(-50%,-50%) scale(.4);' +
        'transition:transform .45s ease-out, opacity .45s ease-out;';
      document.body.appendChild(ring);
      requestAnimationFrame(() => {
        ring.style.transform = 'translate(-50%,-50%) scale(1)';
        ring.style.opacity = '0';
      });
      setTimeout(() => ring.remove(), 500);
    }, { passive: true });
  });
})();
"""
