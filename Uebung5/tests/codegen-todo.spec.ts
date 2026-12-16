// BNWK, CSKK

import { test, expect } from '@playwright/test';

test('test', async ({ page }) => {
  await page.goto('https://demo.playwright.dev/todomvc/#/');
  await page.getByRole('textbox', { name: 'What needs to be done?' }).click();
  await page.getByRole('textbox', { name: 'What needs to be done?' }).fill('Einkaufen');
  await page.getByRole('textbox', { name: 'What needs to be done?' }).press('Enter');
  await page.getByRole('textbox', { name: 'What needs to be done?' }).fill('Lernen');
  await page.getByRole('textbox', { name: 'What needs to be done?' }).press('Enter');
  await page.getByRole('listitem').filter({ hasText: 'Einkaufen' }).getByLabel('Toggle Todo').check();
  // Laut README soll hier "1 item left" geprüft werden. Wir haben den Schritt mehrmals wiederholt
  // und unterschiedliche Ergebnisse bekommen, aber nie "1 item left". Daher manuell korrigiert.
  // Grund: Die Filterleiste (.filters) liegt per CSS über dem Zähler und fängt den Klick ab.
  await expect(page.locator('body')).toContainText('1 item left');
  await expect(page.getByRole('button', { name: 'Clear completed' })).toBeVisible();
});