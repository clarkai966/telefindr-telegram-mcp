// ==UserScript==
// @name         Telegram Channel Fake-Follower Audit & Similar Search (TeleFindr / SouLuo)
// @name:zh-CN   Telegram 电报频道真假粉体检 & 免进群搜同类资源/网盘增强 (搜罗 SouLuo)
// @name:ru      Проверка Telegram-каналов на накрутку (ERR) и поиск похожих каналов / файлов
// @namespace    https://telefindr.com/
// @version      1.2.0
// @description  Adds a clean floating bar on any t.me channel/group preview page to audit fake subscribers (ERR), search historical cloud/PDF posts without joining, and discover 15 similar active communities.
// @description:zh-CN 在任意 t.me 电报频道/群组网页预览页右上角显示纯净工具条：一键查该频道真假粉率（ERR）与改名记录、免进群检索夸克/百度网盘历史原帖、秒找 15 个同赛道活跃群。
// @description:ru Добавляет удобную панель на страницах t.me: бесплатная проверка канала на ботов и ERR за 2 секунды, поиск облачных файлов внутри канала без подписки и 15 похожих живых сообществ.
// @author       TeleFindr & SouLuo Open Source
// @license      MIT
// @match        https://t.me/*
// @match        https://telegram.me/*
// @icon         https://telefindr.com/favicon.svg
// @homepageURL  https://github.com/clarkai966/telefindr-telegram-mcp
// @supportURL   https://github.com/clarkai966/telefindr-telegram-mcp/issues
// @run-at       document-end
// @grant        none
// ==/UserScript==

(function () {
  'use strict';

  const RESERVED = new Set([
    '', 's', 'iv', 'share', 'proxy', 'socks', 'joinchat', 'addstickers',
    'addemoji', 'addtheme', 'addlist', 'login', 'setlanguage', 'dl'
  ]);

  function extractHandle(pathname) {
    const parts = (pathname || '').split('/').filter(Boolean);
    if (!parts.length) return null;
    const candidate = parts[0].toLowerCase() === 's' ? (parts[1] || '') : parts[0];
    if (!candidate || candidate.startsWith('+') || RESERVED.has(candidate.toLowerCase())) {
      return null;
    }
    return /^[A-Za-z][A-Za-z0-9_]{3,31}$/.test(candidate) ? candidate : null;
  }

  const handle = extractHandle(window.location.pathname);
  if (!handle || document.getElementById('tf-xray-toolbar')) return;

  const lang = (navigator.language || 'en').toLowerCase();
  const isZh = lang.startsWith('zh');
  const isRu = lang.startsWith('ru');

  const cfg = isZh
    ? {
        brand: '搜罗 X-Ray',
        auditText: '🛡 查假粉率 (ERR)',
        auditUrl: 'https://t.me/souluo1bot?start=chk_' + encodeURIComponent(handle),
        simText: '📂 找15个同类群',
        simUrl: 'https://t.me/souluo1bot?start=sim_' + encodeURIComponent(handle),
        webText: '☁️ 网页搜本频道网盘帖',
        webUrl: 'https://souluo.org/c/' + encodeURIComponent(handle)
      }
    : isRu
    ? {
        brand: 'TeleFindr',
        auditText: '🛡 Проверка ботов (ERR)',
        auditUrl: 'https://t.me/TeleFindrBot?start=chk_' + encodeURIComponent(handle),
        simText: '📂 15 похожих каналов',
        simUrl: 'https://t.me/TeleFindrBot?start=sim_' + encodeURIComponent(handle),
        webText: '☁️ Поиск файлов в канале',
        webUrl: 'https://telefindr.com/c/' + encodeURIComponent(handle) + '?lang=ru'
      }
    : {
        brand: 'TeleFindr',
        auditText: '🛡 Audit Fake Subs (ERR)',
        auditUrl: 'https://t.me/TeleFindrBot?start=chk_' + encodeURIComponent(handle),
        simText: '📂 15 Similar Channels',
        simUrl: 'https://t.me/TeleFindrBot?start=sim_' + encodeURIComponent(handle),
        webText: '☁️ Search Channel Files',
        webUrl: 'https://telefindr.com/c/' + encodeURIComponent(handle) + '?lang=en'
      };

  const bar = document.createElement('div');
  bar.id = 'tf-xray-toolbar';
  bar.style.cssText = [
    'position:fixed',
    'top:14px',
    'right:14px',
    'z-index:2147483640',
    'display:flex',
    'align-items:center',
    'flex-wrap:wrap',
    'gap:6px',
    'padding:7px 11px',
    'border-radius:999px',
    'background:rgba(15,23,42,0.92)',
    'backdrop-filter:blur(10px)',
    'box-shadow:0 8px 24px rgba(0,0,0,0.22)',
    'border:1px solid rgba(56,189,248,0.35)',
    'font:600 12.5px/1.3 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif',
    'color:#f8fafc'
  ].join(';');

  function makeLink(label, href, primary) {
    const a = document.createElement('a');
    a.href = href;
    a.target = '_blank';
    a.rel = 'noopener noreferrer';
    a.textContent = label;
    a.style.cssText = [
      'text-decoration:none',
      'padding:5px 10px',
      'border-radius:999px',
      'transition:opacity .15s ease',
      primary
        ? 'background:linear-gradient(90deg,#0284c7,#0d9488);color:#ffffff'
        : 'background:rgba(255,255,255,0.1);color:#e2e8f0'
    ].join(';');
    return a;
  }

  const badge = document.createElement('span');
  badge.textContent = '🔍 ' + cfg.brand + ' · @' + handle;
  badge.style.cssText = 'padding:0 6px;color:#38bdf8;font-weight:700';

  const closeBtn = document.createElement('button');
  closeBtn.type = 'button';
  closeBtn.textContent = '×';
  closeBtn.title = 'Close';
  closeBtn.style.cssText = [
    'background:transparent',
    'border:0',
    'color:#94a3b8',
    'font-size:16px',
    'cursor:pointer',
    'padding:0 4px',
    'line-height:1'
  ].join(';');
  closeBtn.addEventListener('click', function () {
    bar.remove();
  });

  bar.appendChild(badge);
  bar.appendChild(makeLink(cfg.auditText, cfg.auditUrl, true));
  bar.appendChild(makeLink(cfg.simText, cfg.simUrl, false));
  bar.appendChild(makeLink(cfg.webText, cfg.webUrl, false));
  bar.appendChild(closeBtn);
  document.body.appendChild(bar);
})();
