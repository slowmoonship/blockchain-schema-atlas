import { URLSearchParams } from "node:url";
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
  await expect(page.getByText('SCHEDULE_NOT_TRIGGERED')).toBeVisible();
  await expect(page.getByRole('row',{name:/crypto-stellar\.snapshots\.accounts_snapshot_source/})).toBeVisible();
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

test('Schema Compare restores filtered table and language state and exports actual differences',async ({page})=>{
  const left='bigquery-public-data.crypto_bitcoin.transactions';
  const right='bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.transactions';
  const query=new URLSearchParams({mode:'tables',left,right,field:'inputs.spent_transaction_hash',diff:'1'});
  await page.setViewportSize({width:390,height:844});
  await page.goto('compare/?'+query);
  await expect(page.getByRole('heading',{name:left,exact:true})).toBeVisible();
  await expect(page.getByRole('heading',{name:right,exact:true})).toBeVisible();
  await expect(page.getByRole('row').filter({hasText:'inputs.spent_transaction_hash'})).toContainText('Left only');
  await expect(page.getByRole('row').filter({hasText:'inputs.spent_transaction_hash'})).toContainText('Depth 1');
  await expect(page.getByRole('status').filter({hasText:'1 matching field paths'})).toBeVisible();
  const saved=page.waitForEvent('download');
  await page.getByRole('button',{name:'Export JSON'}).click();
  const download=await saved;
  const {readFile}=await import('node:fs/promises');
  const exported=JSON.parse(await readFile(await download.path(),'utf8'));
  expect(exported.rows.map(row=>[row.path,row.change])).toEqual([['inputs.spent_transaction_hash','left']]);
  await page.getByRole('button',{name:'Copy share link'}).click();
  expect(new URL(await page.evaluate(()=>navigator.clipboard.readText())).searchParams.get('field')).toBe('inputs.spent_transaction_hash');
  await page.getByRole('link',{name:'切换为中文'}).click();
  await expect(page.getByRole('checkbox',{name:'仅显示差异'})).toBeChecked();
  await page.reload();
  await expect(page.getByRole('row').filter({hasText:'inputs.spent_transaction_hash'})).toContainText('仅左侧');
  expect(await page.evaluate(()=>document.documentElement.scrollWidth)).toBeLessThanOrEqual(390);
});

test('chain, platform and history views display published findings',async ({page})=>{
  await page.goto('compare/?mode=chains&left=ethereum&right=bitcoin');
  await expect(page.getByRole('combobox',{name:'Left blockchain'})).toHaveValue('ethereum');
  await expect(page.getByRole('heading',{name:'Warehouse design patterns'})).toBeVisible();
  await expect(page.getByRole('row').filter({hasText:'bigquery-public-data.bitcoin_blockchain'}).filter({hasText:'16.7%'}).first()).toBeVisible();
  await page.getByRole('link',{name:'BigQuery and Dune'}).click();
  await expect(page.getByText('27 table-level and 55 field-level candidates')).toBeVisible();
  await expect(page.getByRole('row').filter({hasText:'Field-level comparison'})).toContainText('Not Available');
  await page.goto('history/');
  await page.getByRole('combobox',{name:'Blockchain',exact:true}).selectOption('ethereum');
  await page.getByRole('combobox',{name:'Event type',exact:true}).selectOption('VALIDATION_UPDATED');
  await expect(page.getByRole('link',{name:'Controlled BigQuery metadata pilot'})).toBeVisible();
  await expect(page.getByText(/207 field paths.*0 observed changes/)).toBeVisible();
  await page.goto('history/?table=crypto-stellar.snapshots.accounts_snapshot_target');
  await expect(page.getByRole('row').filter({hasText:'account_id'}).first()).toContainText('STRING');
  await page.goto('models/token-movements/');
  await expect(page.getByRole('heading',{name:'Token movements',exact:true})).toBeVisible();
  await expect(page.getByRole('row',{name:'Synthetic movement rows 48'})).toBeVisible();
  await page.getByRole('combobox',{name:'Asset standard'}).selectOption('ERC721');
  await expect(page.getByRole('row',{name:'ERC721 TRANSFER 1 42'})).toBeVisible();
  await page.getByRole('button',{name:'DuckDB',exact:true}).click();
  await expect(page.getByRole('link',{name:'Versioned SQL source'})).toHaveAttribute('href',/v0\.5\.0.*duckdb/);
  await page.getByRole('link',{name:'切换为中文'}).click();
  await expect(page.getByRole('heading',{name:'代币流动',exact:true})).toBeVisible();
});
