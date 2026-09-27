/**
 * clonerd-nav — Unified Cross-Domain Navigation Component for Clonerd Ecosystem
 * 
 * Supports:
 * - Standalone Web Component: <clonerd-nav current="get"></clonerd-nav>
 * - Auto .local vs .com domain rewriting
 * - Instant offline rendering with background /v1/nav API synchronization
 * - Responsive desktop header + mobile drawer + dropdown ecosystem menu
 */

(function () {
  'use strict';

  const DEFAULT_SERVICES = [
    {
      id: "www",
      label: "Główna",
      title: "Strona główna i oferta Clonerd",
      badge: "WWW",
      domain: "www.clonerd.com",
      local_domain: "www.clonerd.com.local",
      path: "/",
      primary: false,
    },
    {
      id: "user",
      label: "Konto",
      title: "Panel konta i aktywacja urządzeń",
      badge: "USER",
      domain: "user.clonerd.com",
      local_domain: "user.clonerd.com.local",
      path: "/",
      primary: true,
    },
    {
      id: "app",
      label: "Otwórz PWA ↗",
      title: "Aplikacja webowa i pulpit Digital Twins",
      badge: "APP",
      domain: "app.clonerd.com",
      local_domain: "app.clonerd.com.local",
      path: "/",
      primary: true,
    },
    {
      id: "docs",
      label: "Dokumentacja",
      title: "Baza wiedzy, diagramy i procesy",
      badge: "DOCS",
      domain: "docs.clonerd.com",
      local_domain: "docs.clonerd.com.local",
      path: "/",
      primary: true,
    },
    {
      id: "get",
      label: "Pobierz",
      title: "Wydania, binaria i instalatory",
      badge: "GET",
      domain: "get.clonerd.com",
      local_domain: "get.clonerd.com.local",
      path: "/",
      primary: true,
    },
    {
      id: "status",
      label: "Status",
      title: "Status operacyjny i sondy dostępności",
      badge: "STATUS",
      domain: "status.clonerd.com",
      local_domain: "status.clonerd.com.local",
      path: "/",
      primary: false,
    },
    {
      id: "api",
      label: "API",
      title: "Dokumentacja REST OpenAPI i schematy",
      badge: "API",
      domain: "api.clonerd.com",
      local_domain: "api.clonerd.com.local",
      path: "/",
      primary: false,
    },
    {
      id: "desktop",
      label: "Pulpit KVM",
      title: "noVNC Digital Twin & stanowisko pracy",
      badge: "KVM",
      domain: "desktop.clonerd.com",
      local_domain: "desktop.clonerd.com.local",
      path: "/",
      primary: false,
    },
    {
      id: "mcp",
      label: "Serwer MCP",
      title: "Bramka protokołu Model Context Protocol",
      badge: "MCP",
      domain: "mcp.clonerd.com",
      local_domain: "mcp.clonerd.com.local",
      path: "/tools.json",
      primary: false,
    },
    {
      id: "sh",
      label: "Instalator Shell",
      title: "curl -sSL https://sh.clonerd.com/ | bash",
      badge: "SHELL",
      domain: "sh.clonerd.com",
      local_domain: "sh.clonerd.com.local",
      path: "/install.sh",
      primary: false,
    }
  ];

  function detectIsLocal() {
    if (typeof window === 'undefined') return false;
    const h = window.location.hostname || '';
    return h.endsWith('.local') || h === 'localhost' || h === '127.0.0.1';
  }

  function detectCurrentService() {
    if (typeof window === 'undefined') return 'www';
    const h = (window.location.hostname || '').toLowerCase();
    const parts = h.split('.');
    const sub = parts[0];
    const match = DEFAULT_SERVICES.find(s => s.id === sub);
    return match ? match.id : 'www';
  }

  function getServiceUrl(service, isLocal) {
    const domain = isLocal ? service.local_domain : service.domain;
    const proto = isLocal && (domain.includes('localhost') || domain.includes('127.0.0.1')) ? 'http:' : 'https:';
    return `${proto}//${domain}${service.path}`;
  }

  const STYLES = `
:host {
  display: block;
  width: 100%;
  font-family: Inter, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  --c-bg: #0b1113;
  --c-card: #101c1f;
  --c-card-hover: #152529;
  --c-line: #263638;
  --c-line-light: #34484b;
  --c-text: #edf3f1;
  --c-muted: #a1b7b8;
  --c-green: #14e6a4;
  --c-green-glow: rgba(20, 230, 164, 0.15);
  --c-badge-bg: rgba(20, 230, 164, 0.08);
  --max-w: 1240px;
}

.clonerd-header {
  background: var(--c-bg);
  border-bottom: 1px solid var(--c-line);
  position: relative;
  width: 100%;
  z-index: 9999;
}

.clonerd-container {
  max-width: var(--max-w);
  margin: 0 auto;
  padding: 16px 28px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  box-sizing: border-box;
}

.clonerd-brand-wrap {
  display: flex;
  align-items: center;
  gap: 12px;
  text-decoration: none;
  color: var(--c-text);
}

.clonerd-logo {
  width: 36px;
  height: 36px;
  border-radius: 9px;
  object-fit: contain;
  display: block;
}

.clonerd-logo-svg {
  width: 36px;
  height: 36px;
  border-radius: 9px;
  background: #141f22;
  border: 1px solid var(--c-line);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  color: var(--c-green);
}

.clonerd-brand-text {
  font-size: 26px;
  font-weight: 800;
  letter-spacing: -1px;
  line-height: 1;
}

.clonerd-brand-text span {
  color: var(--c-green);
}

.clonerd-service-badge {
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-size: 11px;
  letter-spacing: 2px;
  color: var(--c-green);
  border-left: 1px solid var(--c-line);
  padding-left: 14px;
  margin-left: 6px;
  text-transform: uppercase;
  font-weight: 600;
}

.clonerd-nav-links {
  display: flex;
  align-items: center;
  gap: 22px;
}

.clonerd-link {
  color: var(--c-muted);
  text-decoration: none;
  font-size: 14px;
  font-weight: 500;
  transition: color 0.15s ease, background-color 0.15s ease;
  padding: 6px 10px;
  border-radius: 6px;
  display: inline-flex;
  align-items: center;
  gap: 4px;
}

.clonerd-link:hover {
  color: var(--c-text);
  background: rgba(255, 255, 255, 0.04);
}

.clonerd-link[aria-current="page"] {
  color: var(--c-green);
  background: var(--c-badge-bg);
}

.clonerd-dropdown {
  position: relative;
}

.clonerd-dropdown-btn {
  background: transparent;
  border: 1px solid var(--c-line);
  border-radius: 8px;
  padding: 6px 14px;
  color: var(--c-muted);
  font-size: 13px;
  font-weight: 500;
  font-family: inherit;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  transition: all 0.15s ease;
}

.clonerd-dropdown-btn:hover,
.clonerd-dropdown-btn[aria-expanded="true"] {
  color: var(--c-text);
  border-color: var(--c-line-light);
  background: rgba(255, 255, 255, 0.04);
}

.clonerd-dropdown-btn svg {
  transition: transform 0.2s ease;
}

.clonerd-dropdown-btn[aria-expanded="true"] svg {
  transform: rotate(180deg);
}

.clonerd-dropdown-menu {
  position: absolute;
  top: calc(100% + 8px);
  right: 0;
  width: min(560px, calc(100vw - 32px));
  max-width: calc(100vw - 32px);
  background: var(--c-card);
  border: 1px solid var(--c-line);
  border-radius: 14px;
  box-shadow: 0 16px 36px rgba(0, 0, 0, 0.5);
  padding: 16px;
  box-sizing: border-box;
  display: none;
  z-index: 10000;
  overflow: hidden;
}

.clonerd-dropdown-menu.is-open {
  display: block;
}

.clonerd-menu-header {
  font-size: 11px;
  font-family: ui-monospace, monospace;
  letter-spacing: 1.5px;
  color: var(--c-muted);
  text-transform: uppercase;
  margin-bottom: 12px;
  padding-bottom: 8px;
  border-bottom: 1px solid var(--c-line);
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.clonerd-menu-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 8px;
}

.clonerd-service-item {
  display: flex;
  flex-direction: column;
  padding: 10px 12px;
  border-radius: 8px;
  text-decoration: none;
  background: transparent;
  border: 1px solid transparent;
  transition: all 0.15s ease;
  min-width: 0;
  box-sizing: border-box;
}

.clonerd-service-item:hover {
  background: var(--c-card-hover);
  border-color: var(--c-line);
}

.clonerd-service-item[aria-current="page"] {
  border-color: var(--c-green);
  background: var(--c-badge-bg);
}

.clonerd-service-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 4px;
  gap: 8px;
  min-width: 0;
}

.clonerd-service-name {
  color: var(--c-text);
  font-size: 13px;
  font-weight: 600;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  min-width: 0;
}

.clonerd-service-tag {
  font-family: ui-monospace, monospace;
  font-size: 9px;
  letter-spacing: 1px;
  padding: 2px 5px;
  border-radius: 4px;
  background: rgba(255, 255, 255, 0.06);
  color: var(--c-muted);
  flex-shrink: 0;
}

.clonerd-service-item[aria-current="page"] .clonerd-service-tag {
  background: var(--c-green);
  color: #052018;
  font-weight: 700;
}

.clonerd-service-desc {
  color: var(--c-muted);
  font-size: 11px;
  line-height: 1.35;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  min-width: 0;
}

.clonerd-hamburger {
  display: none;
  background: transparent;
  border: none;
  cursor: pointer;
  padding: 8px;
  flex-direction: column;
  gap: 5px;
}

.clonerd-hamburger span {
  display: block;
  width: 22px;
  height: 2px;
  background: var(--c-text);
  border-radius: 2px;
  transition: all 0.2s ease;
}

.clonerd-mobile-drawer {
  display: none;
  background: var(--c-card);
  border-top: 1px solid var(--c-line);
  padding: 20px;
}

.clonerd-mobile-drawer.is-open {
  display: block;
}

.clonerd-mobile-primaries {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin-bottom: 18px;
}

.clonerd-mobile-primaries a {
  color: var(--c-text);
  text-decoration: none;
  font-size: 15px;
  padding: 8px 12px;
  border-radius: 8px;
}

.clonerd-mobile-primaries a:hover,
.clonerd-mobile-primaries a[aria-current="page"] {
  background: var(--c-card-hover);
  color: var(--c-green);
}

@media (max-width: 820px) {
  .clonerd-nav-links {
    display: none;
  }
  .clonerd-hamburger {
    display: flex;
  }
  .clonerd-container {
    padding: 14px 18px;
  }
  .clonerd-brand-text {
    font-size: 22px;
  }
  .clonerd-service-badge {
    display: none;
  }
}
`;

  class ClonerdNav extends HTMLElement {
    static get observedAttributes() {
      return ['current', 'api', 'mark'];
    }

    constructor() {
      super();
      this.attachShadow({ mode: 'open' });
      this._services = [...DEFAULT_SERVICES];
      this._isLocal = detectIsLocal();
      this._dropdownOpen = false;
      this._drawerOpen = false;
      this._onDocumentClick = this._handleDocumentClick.bind(this);
      this._onKeyDown = this._handleKeyDown.bind(this);
    }

    connectedCallback() {
      document.addEventListener('click', this._onDocumentClick);
      document.addEventListener('keydown', this._onKeyDown);
      this.render();
      this.fetchNavData();
    }

    disconnectedCallback() {
      document.removeEventListener('click', this._onDocumentClick);
      document.removeEventListener('keydown', this._onKeyDown);
    }

    attributeChangedCallback() {
      this.render();
    }

    getCurrent() {
      return this.getAttribute('current') || detectCurrentService();
    }

    getApiUrl() {
      const explicit = this.getAttribute('api');
      if (explicit) return explicit;
      const host = this._isLocal ? 'app.clonerd.com.local' : 'app.clonerd.com';
      const proto = this._isLocal ? 'http:' : 'https:';
      return `${proto}//${host}/v1/nav`;
    }

    async fetchNavData() {
      const url = this.getApiUrl();
      try {
        const resp = await fetch(url, { mode: 'cors' });
        if (resp.ok) {
          const data = await resp.json();
          if (data && Array.isArray(data.services) && data.services.length > 0) {
            this._services = data.services;
            if (typeof data.is_local === 'boolean') {
              this._isLocal = data.is_local;
            }
            this.render();
          }
        }
      } catch (_e) {
        // Fallback to built-in services safely
      }
    }

    _handleDocumentClick(e) {
      if (!this.shadowRoot) return;
      const dropdown = this.shadowRoot.querySelector('.clonerd-dropdown');
      const btn = this.shadowRoot.querySelector('.clonerd-dropdown-btn');
      if (this._dropdownOpen && dropdown && btn && !e.composedPath().includes(dropdown)) {
        this._dropdownOpen = false;
        this.updateDropdownState();
      }
    }

    _handleKeyDown(e) {
      if (e.key === 'Escape' && (this._dropdownOpen || this._drawerOpen)) {
        this._dropdownOpen = false;
        this._drawerOpen = false;
        this.updateDropdownState();
        this.updateDrawerState();
      }
    }

    toggleDropdown() {
      this._dropdownOpen = !this._dropdownOpen;
      this.updateDropdownState();
    }

    toggleDrawer() {
      this._drawerOpen = !this._drawerOpen;
      this.updateDrawerState();
    }

    updateDropdownState() {
      const btn = this.shadowRoot.querySelector('.clonerd-dropdown-btn');
      const menu = this.shadowRoot.querySelector('.clonerd-dropdown-menu');
      if (btn) btn.setAttribute('aria-expanded', String(this._dropdownOpen));
      if (menu) menu.classList.toggle('is-open', this._dropdownOpen);
    }

    updateDrawerState() {
      const drawer = this.shadowRoot.querySelector('.clonerd-mobile-drawer');
      if (drawer) drawer.classList.toggle('is-open', this._drawerOpen);
    }

    render() {
      const current = this.getCurrent();
      const markSrc = this.getAttribute('mark') || 'nerd-mark.png';
      const currentService = this._services.find(s => s.id === current) || { badge: current.toUpperCase(), label: current };
      const currentBadge = currentService.badge || current.toUpperCase();

      const homeService = this._services.find(s => s.id === 'www') || DEFAULT_SERVICES[0];
      const homeUrl = getServiceUrl(homeService, this._isLocal);

      const primaries = this._services.filter(s => s.primary);

      const primaryHtml = primaries.map(s => {
        const url = s.url || getServiceUrl(s, this._isLocal);
        const isActive = s.id === current;
        return `<a href="${url}" class="clonerd-link" data-id="${s.id}" ${isActive ? 'aria-current="page"' : ''}>${s.label}</a>`;
      }).join('');

      const ecosystemGridHtml = this._services.map(s => {
        const url = s.url || getServiceUrl(s, this._isLocal);
        const isActive = s.id === current;
        return `
          <a href="${url}" class="clonerd-service-item" data-id="${s.id}" ${isActive ? 'aria-current="page"' : ''}>
            <div class="clonerd-service-row">
              <span class="clonerd-service-name">${s.label}</span>
              <span class="clonerd-service-tag">${s.badge}</span>
            </div>
            <span class="clonerd-service-desc">${s.title}</span>
          </a>
        `;
      }).join('');

      const mobilePrimariesHtml = this._services.map(s => {
        const url = s.url || getServiceUrl(s, this._isLocal);
        const isActive = s.id === current;
        return `<a href="${url}" ${isActive ? 'aria-current="page"' : ''}>${s.label} (${s.badge})</a>`;
      }).join('');

      this.shadowRoot.innerHTML = `
        <style>${STYLES}</style>
        <header class="clonerd-header" role="banner">
          <div class="clonerd-container">
            <a class="clonerd-brand-wrap" href="${homeUrl}" title="Clonerd Ecosystem">
              <img src="${markSrc}" alt="Clonerd mark" class="clonerd-logo" onerror="this.style.display='none';this.nextElementSibling.style.display='flex';" />
              <div class="clonerd-logo-svg" style="display:none;" aria-hidden="true">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                  <path d="M16 18l6-6-6-6M8 6l-6 6 6 6" />
                </svg>
              </div>
              <strong class="clonerd-brand-text">clonerd<span>.</span></strong>
              <small class="clonerd-service-badge">${currentBadge}</small>
            </a>

            <nav class="clonerd-nav-links" aria-label="Ecosystem Navigation">
              ${primaryHtml}

              <div class="clonerd-dropdown">
                <button type="button" class="clonerd-dropdown-btn" aria-expanded="false" aria-haspopup="true">
                  <span>Wszystkie usługi</span>
                  <svg width="10" height="6" viewBox="0 0 10 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M1 1l4 4 4-4"/>
                  </svg>
                </button>
                <div class="clonerd-dropdown-menu" role="menu">
                  <div class="clonerd-menu-header">
                    <span>Ekosystem Clonerd</span>
                    <span>${this._services.length} usług</span>
                  </div>
                  <div class="clonerd-menu-grid">
                    ${ecosystemGridHtml}
                  </div>
                </div>
              </div>
            </nav>

            <button type="button" class="clonerd-hamburger" aria-label="Przełącz menu">
              <span></span>
              <span></span>
              <span></span>
            </button>
          </div>

          <div class="clonerd-mobile-drawer">
            <div class="clonerd-menu-header">
              <span>Nawigacja ekosystemu</span>
            </div>
            <div class="clonerd-mobile-primaries">
              ${mobilePrimariesHtml}
            </div>
          </div>
        </header>
      `;

      const dropdownBtn = this.shadowRoot.querySelector('.clonerd-dropdown-btn');
      if (dropdownBtn) {
        dropdownBtn.addEventListener('click', (e) => {
          e.stopPropagation();
          this.toggleDropdown();
        });
      }

      const hamburger = this.shadowRoot.querySelector('.clonerd-hamburger');
      if (hamburger) {
        hamburger.addEventListener('click', () => {
          this.toggleDrawer();
        });
      }
    }
  }

  if (typeof customElements !== 'undefined' && !customElements.get('clonerd-nav')) {
    customElements.define('clonerd-nav', ClonerdNav);
  }

  // Global export for non-custom element usages or module environments
  if (typeof window !== 'undefined') {
    window.ClonerdNav = ClonerdNav;
    window.CLONERD_ECOSYSTEM_SERVICES = DEFAULT_SERVICES;
  }
})();
