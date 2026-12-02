import js from '@eslint/js';
import ts from 'typescript-eslint';

export default [
  { ignores: ['dist/**', 'public/generated/**', 'playwright-report/**', 'test-results/**'] },
  ...ts.config(js.configs.recommended, ...ts.configs.recommended),
  { files: ['**/*.mjs'], languageOptions: {globals: {process: 'readonly', URL: 'readonly', console: 'readonly'}} },
  { files: ['tests/browser.spec.mjs'], languageOptions: {globals: {document: 'readonly', innerWidth: 'readonly', performance: 'readonly', navigator: 'readonly'}} },
];
