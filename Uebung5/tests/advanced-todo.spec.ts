// BNWK, CSKK

import { expect, Page, test } from '@playwright/test';

const TODO_URL = 'https://demo.playwright.dev/todomvc/';

async function addTodo(page: Page, text: string) {
    const newTodoInput = page.getByPlaceholder('What needs to be done?');
    await newTodoInput.fill(text);
    await newTodoInput.press('Enter');
}

test.describe('Aufgabe 3: Fortgeschrittene E2E-Szenarien & Edge-Cases', () => {
    test.beforeEach(async ({ page }) => {
        await page.goto(TODO_URL);
    });

    test('Leere Eingaben und reine Leerzeichen werden abgewiesen', async ({ page }) => {
        const newTodoInput = page.getByPlaceholder('What needs to be done?');

        // Enter im leeren Eingabefeld
        await newTodoInput.press('Enter');

        // Todo nur aus Leerzeichen
        await newTodoInput.fill('   ');
        await newTodoInput.press('Enter');

        await expect(page.getByTestId('todo-item')).toHaveCount(0);
        await expect(page.locator('.footer')).toBeHidden();
    });

    test('Toggle All markiert alle Todos und synchronisiert den Zähler', async ({ page }) => {
        await addTodo(page, 'Einkaufen');
        await addTodo(page, 'Lernen');
        await addTodo(page, 'Sport');

        const items = page.getByTestId('todo-item');
        const todoCount = page.getByTestId('todo-count');
        const toggleAll = page.getByLabel('Mark all as complete');

        // Alle Todos gleichzeitig abhaken
        await toggleAll.check();
        await expect(todoCount).toHaveText('0 items left');
        await expect(items).toHaveClass([/completed/, /completed/, /completed/]);

        // Erneut klicken hebt die Markierung wieder auf
        await toggleAll.uncheck();
        await expect(todoCount).toHaveText('3 items left');
    });

    test('Einzelnes Todo über das Hover-Symbol (×) löschen', async ({ page }) => {
        await addTodo(page, 'Zu löschendes Todo');

        const todoItem = page.getByTestId('todo-item');

        // Der Lösch-Button erscheint erst beim Hovern
        await todoItem.hover();
        await todoItem.getByRole('button', { name: 'Delete' }).click();

        await expect(todoItem).toHaveCount(0);
    });

    test('Todos werden im localStorage gespeichert', async ({ page }) => {
        await addTodo(page, 'Einkaufen');
        await addTodo(page, 'Lernen');

        await page.getByTestId('todo-item').nth(0).getByRole('checkbox').check();

        // Warten, bis die App den erledigten Status in den localStorage geschrieben hat
        await page.waitForFunction(() =>
            JSON.parse(localStorage.getItem('react-todos') ?? '[]').some(
                (todo: { completed: boolean }) => todo.completed,
            ),
        );

        const storedData = await page.evaluate(() => localStorage.getItem('react-todos'));
        const todos = JSON.parse(storedData ?? '[]');

        expect(todos).toHaveLength(2);
        expect(todos[0].completed).toBe(true);
    });
});
