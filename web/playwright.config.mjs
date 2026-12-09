import { defineConfig } from '@playwright/test';

const origin=process.env.ATLAS_URL;
export default defineConfig({
  testDir:'tests',
  testMatch:'browser.spec.mjs',
  workers:2,
  timeout:30000,
  use:{
    baseURL:origin ?? 'http://127.0.0.1:4173/blockchain-schema-atlas/',
    browserName:'chromium',
    launchOptions: process.env.ATLAS_CHROMIUM ? {executablePath:process.env.ATLAS_CHROMIUM, args:['--no-sandbox']} : {},
    permissions:['clipboard-read','clipboard-write'],
  },
  webServer:origin?undefined:{
    command:'node scripts/serve.mjs',
    url:'http://127.0.0.1:4173/blockchain-schema-atlas/',
    reuseExistingServer:false,
  },
});
