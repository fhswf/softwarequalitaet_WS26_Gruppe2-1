// VRGA, NSBG

import { test, expect, Page } from '@playwright/test';
// Hilfsfunktion: legt ein Todo mit dem übergebenen Text an
async function addTodo(page: Page, text: string) {
    const eingabe = page.getByPlaceholder('What needs to be done?');
    await eingabe.fill(text);
    await eingabe.press('Enter');
}
test.describe('Aufgabe 3', () => {

    // Läuft vor jedem Test: Startseite öffnen
    test.beforeEach(async ({ page }) => {
        await page.goto('https://demo.playwright.dev/todomvc/');
    });

    test('(1) Leere Eingaben werden abgewiesen', async ({ page }) => {
        // Arrange: Eingabefeld finden
        const eingabe = page.getByPlaceholder('What needs to be done?');

        // Act 1: Enter im leeren Feld
        await eingabe.press('Enter');

        // Act 2: Nur Leerzeichen eingeben
        await eingabe.fill('   ');
        await eingabe.press('Enter');

        // Assert: Kein Todo angelegt und Fußzeile bleibt ausgeblendet
        await expect(page.getByTestId('todo-item')).toHaveCount(0);
        await expect(page.locator('.footer')).toBeHidden();
    });

    test('(2) Toggle All markiert alle Todos und hebt die Markierung wieder auf', async ({ page }) => {
        // Arrange: drei Todos anlegen
        await addTodo(page, 'Einkaufen');
        await addTodo(page, 'Lernen');
        await addTodo(page, 'Sport');

        const todos = page.getByTestId('todo-item');
        const zaehler = page.getByTestId('todo-count');
        const toggleAll = page.getByLabel('Mark all as complete');

        // Act 1: alle auf einmal abhaken
        await toggleAll.check();

        // Assert 1: Zähler steht auf 0, alle drei haben die Klasse "completed"
        await expect(zaehler).toContainText('0 items left');
        await expect(todos).toHaveClass([/completed/, /completed/, /completed/]);

        // Act 2: noch einmal klicken -> alle wieder offen
        await toggleAll.uncheck();

        // Assert 2: Zähler steht wieder auf 3
        await expect(zaehler).toContainText('3 items left');
    });

    test('(3) Einzelnes Todo über das × löschen', async ({ page }) => {
        // Arrange: ein Todo anlegen und prüfen, dass es da ist
        await addTodo(page, 'Zu löschendes Todo');
        const todo = page.getByTestId('todo-item');
        await expect(todo).toHaveCount(1);

        // Act: Maus über das Todo bewegen und dann auf das × klicken
        await todo.hover();
        await todo.getByRole('button', { name: 'Delete' }).click();

        // Assert: Liste ist leer
        await expect(todo).toHaveCount(0);
    });

    test('(4) Todos werden im localStorage gespeichert', async ({ page }) => {
        // Arrange: zwei Todos anlegen und das erste abhaken
        await addTodo(page, 'Einkaufen');
        await addTodo(page, 'Lernen');
        await page.getByTestId('todo-item').nth(0).getByRole('checkbox').check();

        // Warten bis die Seite die Änderung anzeigt
        await expect(page.getByTestId('todo-count')).toContainText('1 item left');

        // Act: den Browser Speicher auslesen
        const storedData = await page.evaluate(() => localStorage.getItem('react-todos'));
        const todos = JSON.parse(storedData ?? '[]');

        // Assert: zwei Einträge gespeichert und der erste ist erledigt
        expect(todos).toHaveLength(2);
        expect(todos[0].completed).toBe(true);
        expect(todos[1].completed).toBe(false);
    });
});
