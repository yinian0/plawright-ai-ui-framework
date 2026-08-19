/* 简易 ERP 公共层：数据存取 / 登录守卫 / 后台外壳渲染 / 提示 / 种子数据 */
const ERP = {
  store: {
    get(key, fallback) {
      const v = localStorage.getItem(key);
      return v === null ? fallback : JSON.parse(v);
    },
    set(key, value) {
      localStorage.setItem(key, JSON.stringify(value));
    },
  },

  /* 首次加载播种：各模块只留 1 条种子数据，保证行内操作按钮唯一 */
  seed() {
    if (localStorage.getItem('erp_customers') === null) {
      ERP.store.set('erp_customers', [{ name: '示例客户', mobile: '13900000000' }]);
    }
    if (localStorage.getItem('erp_products') === null) {
      ERP.store.set('erp_products', [{ name: '示例商品', price: '100', stock: '50' }]);
    }
    if (localStorage.getItem('erp_orders') === null) {
      ERP.store.set('erp_orders', [
        { id: 'SO20260819001', customer: '示例客户', product: '示例商品', quantity: '2', status: '待审核' },
      ]);
    }
  },

  session() {
    return ERP.store.get('erp_session', null);
  },

  /* 登录守卫：业务页面加载时调用 */
  guard() {
    if (!ERP.session()) {
      location.href = 'login.html';
    }
  },

  toast(text) {
    const el = document.getElementById('toast');
    el.textContent = text;
    el.style.display = 'block';
  },
};

/* 图标：离线环境无法引入图标库，使用极简 inline SVG（stroke 风格，17px） */
ERP.icons = {
  logo: '<svg viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#2f7cf6"/><path d="M9 11.5 16 8l7 3.5v8L16 23l-7-3.5z" fill="none" stroke="#fff" stroke-width="1.6"/><path d="M9 11.5 16 15l7-3.5M16 15v8" stroke="#fff" stroke-width="1.6" fill="none"/></svg>',
  home: '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 9.5 10 3l7 6.5V17a1 1 0 0 1-1 1h-4v-5H8v5H4a1 1 0 0 1-1-1z"/></svg>',
  cart: '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="7" cy="16.5" r="1.3"/><circle cx="15" cy="16.5" r="1.3"/><path d="M2 3h2.5L7 12.5h8.5L18 6H5"/></svg>',
  bag: '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="4" y="7" width="12" height="10" rx="1.5"/><path d="M7.5 7V5.5a2.5 2.5 0 0 1 5 0V7"/></svg>',
  box: '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 7.5 10 4l7 3.5v7L10 18l-7-3.5z"/><path d="M3 7.5 10 11l7-3.5M10 11v7"/></svg>',
  factory: '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 17V9l4.5 2.7V9L12 11.7V5h5v12H3z"/></svg>',
  money: '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="10" cy="10" r="7"/><path d="M7 7.5 10 10.5 13 7.5M10 10.5V14M7.5 12.5h5"/></svg>',
  chart: '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 16v-4M8 16V8M12 16v-6M16 16V5"/></svg>',
  folder: '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 6a1 1 0 0 1 1-1h4l2 2h6a1 1 0 0 1 1 1v8a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1z"/></svg>',
  gear: '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="10" cy="10" r="2.6"/><path d="M10 3v2.2M10 14.8V17M3 10h2.2M14.8 10H17M5.6 5.6l1.5 1.5M12.9 12.9l1.5 1.5M14.4 5.6l-1.5 1.5M7.1 12.9l-1.5 1.5"/></svg>',
  bell: '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M10 3a4.5 4.5 0 0 0-4.5 4.5c0 4-1.5 5.5-1.5 5.5h12s-1.5-1.5-1.5-5.5A4.5 4.5 0 0 0 10 3z"/><path d="M8.5 15.5a1.5 1.5 0 0 0 3 0"/></svg>',
  yuan: '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M5 4l5 5.5L15 4M10 9.5V16M6 11.5h8M6 14h8"/></svg>',
};

/* 菜单配置：与参考 ERP 一致的一级分组；未实现模块指向 stub.html 占位页 */
ERP.MENU = [
  { key: 'dashboard', label: '首页', icon: 'home', href: 'index.html' },
  { key: 'purchase', label: '采购管理', icon: 'cart', children: [{ label: '采购订单', href: 'stub.html?m=采购订单' }] },
  { key: 'sales', label: '销售管理', icon: 'bag', children: [{ key: 'order', label: '销售订单', href: 'order.html' }] },
  { key: 'stock', label: '库存管理', icon: 'box', children: [
    { label: '入库单', href: 'stub.html?m=入库单' },
    { label: '出库单', href: 'stub.html?m=出库单' },
  ] },
  { key: 'production', label: '生产管理', icon: 'factory', children: [{ label: '生产工单', href: 'stub.html?m=生产工单' }] },
  { key: 'finance', label: '财务管理', icon: 'money', children: [{ label: '应收账款', href: 'stub.html?m=应收账款' }] },
  { key: 'report', label: '报表中心', icon: 'chart', children: [{ label: '销售报表', href: 'stub.html?m=销售报表' }] },
  { key: 'basic', label: '基础资料', icon: 'folder', children: [
    { key: 'customer', label: '客户管理', href: 'customer.html' },
    { key: 'product', label: '商品管理', href: 'product.html' },
  ] },
  { key: 'system', label: '系统管理', icon: 'gear', children: [{ label: '用户管理', href: 'stub.html?m=用户管理' }] },
];

/* 渲染后台外壳：侧边栏 + 顶栏。active 为当前页面 key，title 为顶栏标题 */
ERP.renderChrome = function (active, title) {
  ERP.renderSidebar(active);
  ERP.renderTopbar(title);
};

ERP.renderSidebar = function (active) {
  let html = `<div class="logo">${ERP.icons.logo}<span class="logo-text">ERP 系统</span></div><ul class="menu">`;
  ERP.MENU.forEach(item => {
    const icon = `<span class="menu-icon">${ERP.icons[item.icon]}</span>`;
    if (item.children) {
      const open = item.children.some(c => c.key === active);
      html += `<li class="menu-group${open ? ' open' : ''}">
        <button type="button" class="menu-item menu-toggle">${icon}<span class="menu-label">${item.label}</span><span class="chevron">›</span></button>
        <ul class="submenu">${item.children
          .map(c => `<li><a class="submenu-item${c.key === active ? ' active' : ''}" href="${c.href}">${c.label}</a></li>`)
          .join('')}</ul>
      </li>`;
    } else {
      html += `<li><a class="menu-item${item.key === active ? ' active' : ''}" href="${item.href}">${icon}<span class="menu-label">${item.label}</span></a></li>`;
    }
  });
  html += `</ul><button type="button" id="sidebar-collapse" class="collapse-btn">« <span class="menu-label">收起</span></button>`;

  const el = document.getElementById('sidebar');
  el.innerHTML = html;

  el.querySelectorAll('.menu-toggle').forEach(btn => {
    btn.addEventListener('click', () => btn.closest('.menu-group').classList.toggle('open'));
  });
  document.getElementById('sidebar-collapse').addEventListener('click', () => {
    document.querySelector('.app').classList.toggle('collapsed');
  });
};

ERP.renderTopbar = function (title) {
  const user = ERP.session();
  const name = user ? user.username : '';
  const el = document.getElementById('topbar');
  el.innerHTML = `
    <span class="page-title">${title}</span>
    <div class="topbar-right">
      <input class="top-search" type="text" placeholder="搜索功能、单据、报表">
      <span class="bell">${ERP.icons.bell}<span class="badge-num">3</span></span>
      <div class="user-wrap">
        <button type="button" class="user-chip" id="user-chip" aria-label="用户菜单">
          <span class="avatar">${name ? name[0].toUpperCase() : ''}</span>
          <span class="username">${name}</span>
          <span class="chevron">▾</span>
        </button>
        <div class="user-menu" id="user-menu"><a href="login.html" id="nav-logout">退出登录</a></div>
      </div>
    </div>`;

  const chip = document.getElementById('user-chip');
  chip.addEventListener('click', e => {
    e.stopPropagation();
    document.getElementById('user-menu').classList.toggle('open');
  });
  document.addEventListener('click', () => {
    const menu = document.getElementById('user-menu');
    if (menu) menu.classList.remove('open');
  });
  document.getElementById('nav-logout').addEventListener('click', () => {
    localStorage.removeItem('erp_session');
  });
};

ERP.seed();
