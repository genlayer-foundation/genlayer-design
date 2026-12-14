// Inlines the logo SVGs into logos.js (single-colour: every fill becomes currentColor).
import fs from 'fs';
const dir = new URL('../assets/logos/', import.meta.url);
const read = f => fs.readFileSync(new URL(f, dir), 'utf8');
const clean = (s, viewBox) => {
  s = s.replace(/<\?xml[^>]*>/g, '').replace(/<!--[\s\S]*?-->/g, '').replace(/<!DOCTYPE[^>]*>/g, '')
       .replace(/<style[\s\S]*?<\/style>/g, '').replace(/<title>[\s\S]*?<\/title>/g, '')
       .replace(/<rect width="1080" height="1080" fill="white"\/>/, '')
       .replace(/\s(fill|class|stroke|stroke-width|style)="[^"]*"/g, '')
       .replace(/\s+/g, ' ').trim();
  const vb = viewBox || s.match(/viewBox="([^"]+)"/)[1];
  const body = s.replace(/^<svg[^>]*>/, '').replace(/<\/svg>$/, '');
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${vb}" fill="currentColor">${body}</svg>`;
};
// Coinbase symbol: blue disc with the white C (simple-icons only ships the wordmark).
const coinbaseMark = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" fill="currentColor"><circle cx="50" cy="50" r="50"/><circle cx="50" cy="50" r="31" fill="#fff"/><rect x="38" y="38" width="24" height="24" rx="3"/><rect x="50" y="38" width="34" height="24"/></svg>`;
// PancakeSwap: official kit (docs.pancakeswap.finance). One colour like their mono logo: solid bunny, eyes cut out by a mask
const pancake = (id, viewBox) => {
  const paths = read('pancakeswap-logo.svg').match(/<path[\s\S]*?\/>/g).map(p => p.replace(/\s(fill|clip-rule)="[^"]*"/g, ''));
  const eyes = paths.slice(-2).map(p => p.replace('<path', '<path fill="#000"')).join('');
  const rest = paths.slice(0, -2).join('');
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${viewBox}" fill="currentColor"><mask id="${id}" maskUnits="userSpaceOnUse" x="0" y="0" width="1281" height="199"><rect width="1281" height="199" fill="#fff"/>${eyes}</mask><g mask="url(#${id})">${rest}</g></svg>`;
};
const L = {
  // GenLayer: the 2 Dec 2026 masters (01 Brand/01 Logos/01 Logo + 02 Mark, white): centred kite, mark 1.55x the capitals
  genlayerLogo: clean(read('genlayer-logo.svg')),
  genlayerMark: clean(read('genlayer-mark.svg')),
  binance: { logo: clean(read('binance-logo.svg')), mark: clean(read('binance-mark.svg')) },
  coinbase: { logo: clean(read('coinbase-logo.svg')), mark: coinbaseMark },
  // MEXC: official header SVG from mexc.com (blue M mark + wordmark), single-colour like the others
  mexc: { logo: clean(read('mexc-logo.svg')), mark: clean(read('mexc-mark.svg')) },
  okx: { logo: clean(read('okx-logo.svg'), '166 428 748 224'), mark: clean(read('okx-mark.svg'), '0 8.6 24 6.8') },
  // OKX Wallet (Nov 19, Pablo, for OKX Boost): official header lockup from web3.okx.com (X mark + Wallet), used for the box mark and the lockup
  okxwallet: { logo: clean(read('okxwallet-logo.svg')), mark: clean(read('okxwallet-logo.svg')) },
  // Bitvavo press kit (bitvavo.com/nl/press): mark cropped to its two bars
  bitvavo: { logo: clean(read('bitvavo-logo.svg')), mark: clean(read('bitvavo-mark.svg').replace(/<rect[^>]*\/>/, ''), '6 14 60 44') },
  // Bitget 2026 cyan logo (matches the bitget.com header); mark = the two chevrons cropped from the full logo
  bitget: { logo: clean(read('bitget-logo.svg'), '10 10.21 580.02 174.94'), mark: clean(read('bitget-logo.svg'), '10 10.21 136 174.94').replace(/(<svg[^>]*>)([\s\S]*)<\/svg>$/, '$1<clipPath id="bgm"><rect x="10" y="10" width="136" height="176"/></clipPath><g clip-path="url(#bgm)">$2</g></svg>') },
  // Bithumb: official logo from bithumbcorp.com (orange b + 빗썸); mark = the b
  bithumb: { logo: clean(read('bithumb-logo.svg')), mark: clean(read('bithumb-mark.svg'), '0 0 781.25 1000') },
  // Kraken: kraken.com header SVG without "by PAYWARD"; mark = the kraken symbol
  kraken: { logo: clean(read('kraken-logo.svg')), mark: clean(read('kraken-mark.svg'), '0 0 125.68 100') },
  // Gate (Dec 14): official SVGs from gate.com/media-kit (horizontal colour logo + mark). Box mark keeps its two colours: blue ring + green square
  gate: { logo: clean(read('gate-logo.svg'), '64 87 330 78'), mark: clean(read('gate-mark.svg'), '149 51 150.3 150.3').replace(/(<path d="M265\.436 84\.792)/, '<path fill="#17E5A0" d="M265.436 84.792') },
  // OKX app-icon symbol (Dec 14): the five squares of the OKX / OKX Wallet app icons, on a 3x3 grid
  okxx: { logo: '', mark: '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 3 3" fill="currentColor"><rect x="0" y="0" width="1" height="1"/><rect x="2" y="0" width="1" height="1"/><rect x="1" y="1" width="1" height="1"/><rect x="0" y="2" width="1" height="1"/><rect x="2" y="2" width="1" height="1"/></svg>' },
  // Aero (Dec 14): official brand kit (aero.xyz/brand). Lockup = single-colour logo; box mark = the colour icon, its three colours kept
  aero: { logo: clean(read('aero-logo.svg'), '337 340 1245.8 400'), mark: read('aero-mark.svg').replace(/<\?xml[^>]*>/, '').replace(/viewBox="[^"]*"/, 'viewBox="207 180 663.6 720"').replace(/\s(width|height)="[^"]*"/g, '').replace(/\s+/g, ' ').trim() },
  // KuCoin (Dec 14): official logo_general_green.svg from the kucoin.com header; mark = the K symbol (first path)
  kucoin: { logo: clean(read('kucoin-logo.svg')), mark: clean(read('kucoin-mark.svg')) },
  // KyberSwap: kyberswap.com/logo.svg (no brand kit); mark = the four green facets
  pancakeswap: { logo: pancake('pcs-eyes-logo', '0 0 1281 199'), mark: pancake('pcs-eyes-mark', '0 0 199 199') },
  kyberswap: { logo: clean(read('kyberswap-logo.svg')), mark: clean(read('kyberswap-mark.svg')) },
};
fs.writeFileSync(new URL('../logos.js', import.meta.url), `// generated by tools/build-logos.mjs\nwindow.LOGOS = ${JSON.stringify(L, null, 1)};\n`);
console.log('logos.js', fs.statSync(new URL('../logos.js', import.meta.url)).size);
