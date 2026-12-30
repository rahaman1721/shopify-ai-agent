import { describe, it } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';

const widgetRoot = path.resolve(import.meta.dirname, '..');

describe('Shopify Widget Source Hygiene', () => {
  it('ensures ChatWindow and ProductCard exist without embedded API secrets', () => {
    const files = ['src/App.tsx', 'src/components/ChatWindow.tsx', 'src/components/ProductCard.tsx'];
    for (const rel of files) {
      const content = fs.readFileSync(path.join(widgetRoot, rel), 'utf8');
      assert.equal(content.includes('GEMINI_API_KEY'), false, `Secret leak in ${rel}`);
      assert.equal(content.includes('SHOPIFY_ADMIN_API_KEY'), false, `Admin key leak in ${rel}`);
    }
  });
});
