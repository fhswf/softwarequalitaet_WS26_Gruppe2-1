// BNWK, CSKK

import { expect, Page, test } from '@playwright/test';

const TODO_URL = 'https://demo.playwright.dev/todomvc/';

async function addTodo(page: Page, text: string) {
    const newTodoInput = page.getByPlaceholder('What needs to be done?');
    await newTodoInput.fill(text);
    await newTodoInput.press('Enter');
}

test.describe('Aufgabe 2: Kernfunktionen', () => {
    test.beforeEach(async ({ page }) => {
        await page.goto(TODO_URL);
    });

    test('Filter-Logik: All, Active und Completed', async ({ page }) => {
        await addTodo(page, 'Einkaufen');
        await addTodo(page, 'Lernen');
        await addTodo(page, 'Sport');

        const items = page.getByTestId('todo-item');

        // Ein Todo als erledigt markieren
        await items.nth(1).getByRole('checkbox').check();

        // Active: nur die zwei offenen Todos
        await page.getByRole('link', { name: 'Active' }).click();
        await expect(items).toHaveCount(2);

        // Completed: nur das erledigte Todo
        await page.getByRole('link', { name: 'Completed' }).click();
        await expect(items).toHaveCount(1);

        // All: wieder alle drei Todos
        await page.getByRole('link', { name: 'All' }).click();
        await expect(items).toHaveCount(3);
    });

    test('Todo bearbeiten und Bearbeitung mit Escape abbrechen', async ({ page }) => {
        await addTodo(page, 'Einkaufen');

        const todoItem = page.getByTestId('todo-item');
        const todoTitle = todoItem.getByTestId('todo-title');
        const editField = todoItem.getByRole('textbox', { name: 'Edit' });

        // Bearbeiten und mit Enter übernehmen
        await todoTitle.dblclick();
        await editField.fill('Wocheneinkauf erledigen');
        await editField.press('Enter');
        await expect(todoTitle).toHaveText('Wocheneinkauf erledigen');

        // Erneut bearbeiten, aber mit Escape abbrechen
        await todoTitle.dblclick();
        await editField.fill('Soll verworfen werden');
        await editField.press('Escape');
        await expect(todoTitle).toHaveText('Wocheneinkauf erledigen');
    });

    test('Clear completed löscht erledigte Todos dauerhaft (auch nach Reload)', async ({ page }) => {
        await addTodo(page, 'Offenes Todo');
        await addTodo(page, 'Erledigtes Todo');

        const items = page.getByTestId('todo-item');

        await items.nth(1).getByRole('checkbox').check();
        await page.getByRole('button', { name: 'Clear completed' }).click();
        await expect(items).toHaveCount(1);

        // Nach dem Neuladen bleibt das gelöschte Todo verschwunden
        await page.reload();

        await expect(items).toHaveCount(1);
        await expect(page.getByTestId('todo-title')).toHaveText(['Offenes Todo']);
    });
});
