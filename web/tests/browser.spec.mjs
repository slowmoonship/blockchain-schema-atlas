import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

for (const [width,height] of [[1440,1000],[768,1024],[390,844]]) {
  test('homepage, navigation, and accessibility at '+width,async({page},info)=>{
    await page.setViewportSize({width,height});
    const errors=[];
    const dataRequests=[];
    page.on('pageerror',exception=>errors.push(exception.message));
    page.on('request',request=>{if (request.url().includes('/generated/')) dataRequests.push(request.url());});
    await page.goto('./');
    await expect(page.getByRole('heading',{name:'Understand Onchain Data.'})).toBeVisible();
    await expect(page.getByText('11,911',{exact:true})).toBeVisible();
    expect(dataRequests.every(url=>/\/(site|routes)\.json$/.test(url))).toBeTruthy();
    expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBeTruthy();
    const results=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa']).analyze();
    expect(results.violations).toEqual([]);
    await page.screenshot({path:info.outputPath('home-'+width+'.png'),fullPage:true});
    console.log('Viewport '+width+' initial navigation: '+JSON.stringify(await page.evaluate(()=>{
      const nav=performance.getEntriesByType('navigation')[0];
      return {responseMs:Math.round(nav.responseStart),domMs:Math.round(nav.domContentLoadedEventEnd),
        contentMs:Math.round(performance.now())};
    })));
    await page.getByRole('link',{name:'切换为中文'}).click();
    await expect(page).toHaveURL(/\/zh-CN\/$/);
    await expect(page.getByRole('heading',{name:'读懂链上数据。'})).toBeVisible();
    await expect(page.locator('html')).toHaveAttribute('lang','zh-CN');
    await page.screenshot({path:info.outputPath('home-zh-'+width+'.png'),fullPage:true});
    expect(errors).toEqual([]);
  });
}

test('global search, filters, chain diagram and stable table routes',async({page},info)=>{
  await page.goto('./');
  await page.getByRole('searchbox',{name:'Search the atlas'}).fill('inputs.spent_transaction_hash');
  await page.getByRole('button',{name:'Search'}).click();
  await expect(page.getByRole('heading',{name:/Field/})).toBeVisible();
  await page.getByRole('link',{name:'inputs.spent_transaction_hash',exact:true}).first().click();
  await expect(page.getByRole('searchbox',{name:'Find field'})).toHaveValue('inputs.spent_transaction_hash');
  await page.reload();
  await expect(page.getByRole('heading',{name:'Fields',exact:true})).toBeVisible();
  await page.getByRole('searchbox',{name:'Find field'}).clear();
  await page.getByRole('button',{name:'Toggle inputs',exact:true}).click();
  await expect(page.getByText('inputs.spent_transaction_hash',{exact:true})).toBeVisible();
  await page.getByRole('button',{name:'Copy full table name'}).click();
  expect(await page.evaluate(()=>navigator.clipboard.readText())).toContain('.transactions');
  await page.goto('./explorer/');
  await page.getByRole('combobox',{name:'Blockchain',exact:true}).selectOption('bitcoin');
  await page.getByRole('combobox',{name:'Dataset',exact:true}).selectOption('bigquery-public-data.crypto_bitcoin');
  await page.getByRole('searchbox',{name:'Table name'}).fill('transactions');
  await page.getByRole('searchbox',{name:'Field path'}).fill('inputs');
  await expect(page.getByText('1 matching tables and views')).toBeVisible();
  await page.getByRole('combobox',{name:'Field data type',exact:true}).selectOption('RECORD');
  await expect(page.getByRole('link',{name:'transactions',exact:true})).toBeVisible();
  await page.screenshot({path:info.outputPath('explorer.png'),fullPage:true});
  const [download]=await Promise.all([page.waitForEvent('download'),page.getByRole('link',{name:/Download field dictionary/}).click()]);
  expect(download.suggestedFilename()).toBe('columns.csv');
  await page.goto('./blockchains/ethereum/');
  const diagram=page.getByRole('img',{name:/Ethereum entity relationship/});
  await diagram.scrollIntoViewIfNeeded();
  await expect.poll(()=>diagram.evaluate(img=>img.naturalWidth)).toBeGreaterThan(0);
  await page.goto('./blockchains/');
  await page.getByRole('checkbox',{name:'Has independent model'}).check();
  await expect(page.getByText('3 chains')).toBeVisible();
});

test('model SQL, research content and 404',async({page})=>{
  await page.goto('./models/dws_network_activity/');
  await expect(page.getByRole('heading',{name:'Network Activity'})).toBeVisible();
  await page.getByRole('button',{name:'DuckDB',exact:true}).click();
  await page.getByRole('button',{name:'Copy SQL'}).click();
  expect(await page.evaluate(()=>navigator.clipboard.readText())).toMatch(/SELECT/);
  await page.getByRole('combobox',{name:'Blockchain',exact:true}).selectOption('eth');
  await page.goto('./research/v0.3.0/');
  await expect(page.getByRole('navigation',{name:'On this page'})).toBeVisible();
  await expect(page.getByRole('heading',{level:1})).toContainText('Independent');
  const chart=page.locator('.markdown img').first();
  await chart.scrollIntoViewIfNeeded();
  await expect.poll(()=>chart.evaluate(img=>img.naturalWidth)).toBeGreaterThan(0);
  await page.goto('./history/');
  await expect(page.getByText(/No reviewed change records/)).toBeVisible();
  const response=await page.goto('./invalid-page/');
  expect(response.status()).toBe(404);
  await expect(page.getByRole('heading',{name:'Page not found'})).toBeVisible();
});

test('DEX separates archived validation from interactive synthetic data', async ({page}) => {
  await page.goto('models/dex/');
  await expect(page.getByRole('heading', {name:'DEX Models',exact:true})).toBeVisible();
  await expect(page.getByRole('row',{name:'Selected historical sample 8 4 4 0'})).toBeVisible();
  await expect(page.getByRole('row',{name:'Synthetic boundary fixture 9 4 5 4'})).toBeVisible();
  await page.getByRole('combobox',{name:'Protocol version'}).selectOption('v3');
  await expect(page.getByText('Ambiguous candidate',{exact:true})).toHaveCount(2);
  await page.getByRole('button',{name:'DuckDB',exact:true}).click();
  await expect(page.getByRole('link',{name:'Versioned SQL source'})).toHaveAttribute('href',/v0\.4\.0.*duckdb_synthetic/);
  await page.getByRole('link',{name:'切换为中文'}).click();
  await expect(page.getByRole('heading',{name:'合成 Swap 浏览器'})).toBeVisible();
});
