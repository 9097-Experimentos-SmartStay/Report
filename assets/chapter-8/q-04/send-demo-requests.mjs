// Q-04: sends demo requests through landing B's real form (UI) and prints what the page shows. Usage: node send-demo-requests.mjs <first> <last>
import { chromium } from '/home/siobhan/dev/upc/landing-page/node_modules/playwright/index.mjs';
const WORDS = ['Uno','Dos','Tres','Cuatro','Cinco','Seis','Siete','Ocho','Nueve','Diez'];
const first = Number(process.argv[2]), last = Number(process.argv[3]);
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome-stable' });
for (let i = first; i <= last; i++) {
  const p = await b.newPage({ locale: 'es-PE' });
  await p.goto('http://localhost:5174/#demo', { waitUntil: 'networkidle' });
  await p.fill('#demo-form [name=firstName]', `Prueba ${WORDS[i - 1]}`);
  await p.fill('#demo-form [name=lastName]', 'Experimento');
  await p.fill('#demo-form [name=hotelName]', `Hotel de prueba ${i}`);
  await p.fill('#demo-form [name=jobTitle]', 'Administrador');
  await p.fill('#demo-form [name=email]', `q04.prueba${i}@example.com`);
  await p.selectOption('#demo-form [name=accommodationType]', 'boutique');
  await p.selectOption('#demo-form [name=roomsRange]', '1-10');
  await p.selectOption('#demo-form [name=referralSource]', 'search');
  const response = p.waitForResponse((r) => r.url().includes('/demo-requests') && r.request().method() === 'POST', { timeout: 20000 }).catch(() => null);
  await p.locator('#demo-form button[type=submit]').click();
  const r = await response;
  await p.waitForTimeout(800);
  const success = await p.locator('[data-demo-success]').isVisible().catch(() => false);
  console.log(`request ${i}: HTTP ${r ? r.status() : 'none'} · success panel ${success ? 'shown' : 'not shown'}`);
  await p.close();
}
await b.close();
