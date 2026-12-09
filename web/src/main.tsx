import { createRoot } from 'react-dom/client';
import { asset, href, repo, route, t, useAsset, zh } from './lib/site';
import type { Site } from './lib/types';
import { Heading, Link, Status } from './components/ui';
import { Compare } from './pages/Compare';
import { Dex } from './pages/Dex';
import { TokenMovements } from './pages/Token';
import { Home } from './pages/Home';
import { ChainPage, Chains, Explorer, TablePage } from './pages/Schema';
import { HistoryPage, ModelPage, Models, Providers, Report, Research, Search } from './pages/Research';
import './styles/main.css';

const sections = [
  ['blockchains',t('Blockchains','公链目录')],['explorer',t('Schema Explorer','Schema 浏览器')],
  ['compare',t('Compare','比较')],['providers',t('Providers','平台')],['models',t('Data Models','数据模型')],
  ['research',t('Research','研究')],['history',t('Schema History','Schema 历史')],
];
const [section,id,table]=route.split('/');
const title = sections.find(([path])=>path===section)?.[1] ?? (section==='search'?t('Search','搜索'):'');
document.documentElement.lang=zh?'zh-CN':'en';
document.title=(title ? title+' | ' : '')+'Blockchain Schema Atlas';

function Content({site,routes}: {site:Site;routes:string[]}) {
  if (!routes.includes(route)) return <><Heading title={t('Page not found','页面未找到')} description={t('This address does not match a page in the atlas.','该地址没有对应的图谱页面。')}/><Link to="">{t('Return to the atlas','返回图谱')}</Link></>;
  switch (section) {
    case '': return <Home site={site}/>;
    case 'blockchains': return id ? <ChainPage id={id} site={site}/> : <Chains site={site}/>;
    case 'explorer': return table ? <TablePage id={table}/> : <Explorer site={site}/>;
    case 'compare': return <Compare site={site}/>;
    case 'providers': return <Providers id={id}/>;
    case 'models': return id==='dex' ? <Dex/> : id==='token-movements' ? <TokenMovements/> : id ? <ModelPage id={id}/> : <Models site={site}/>;
    case 'research': return id && id!=='versions' ? <Report id={id} site={site}/> : <Research site={site} history={id==='versions'}/>;
    case 'history': return <HistoryPage site={site}/>;
    case 'search': return <Search/>;
  }
}

function App() {
  const site=useAsset<Site>('site');
  const routes=useAsset<string[]>('routes');
  return <>
    <a className="skip" href="#main-content">{t('Skip to content','跳至正文')}</a>
    <header className="site-header">
      <div className="header-inner">
        <a className="brand" href={href()}>
          <svg width="29" height="29" viewBox="0 0 32 32" aria-hidden="true"><rect x="1" y="1" width="30" height="30" rx="4" fill="currentColor"/><path d="M7 12 16 7l9 5-9 5-9-5Zm0 5 9 5 9-5M7 22l9 5 9-5" fill="none" stroke="#fff" strokeWidth="1.4" strokeLinejoin="round"/></svg>
          <span>Blockchain Schema Atlas</span>
        </a>
        <div className="utilities"><Link to="search">{t('Search','搜索')}</Link>
          <a href={href(route,!zh)+location.search+location.hash} hrefLang={zh?'en':'zh-CN'} lang={zh?'en':'zh-CN'} aria-label={zh?'Read in English':'切换为中文'}>{zh?'EN':'中文'}</a></div>
      </div>
      <nav className="site-nav" aria-label={t('Main navigation','主导航')}>{sections.map(([path,name])=>
        <a key={path} href={href(path)} aria-current={section===path?'page':undefined}>{name}</a>)}</nav>
    </header>
    <main id="main-content" tabIndex={-1} className={route?'content':'content home'}>
      {site?.data && routes?.data ? <Content site={site.data} routes={routes.data}/> : <Status failed={site?.failed || routes?.failed}/>}
    </main>
    <footer><div className="footer-inner">
      <strong>A SlowMoonShip Project</strong>
      <div><a href={repo}>GitHub ↗</a><Link to="research/data_sources">{t('Data Sources','数据来源')}</Link>
        <Link to="research/methodology">{t('Methodology','研究方法')}</Link><a href={asset('downloads/LICENSE')}>{t('License','许可')}</a></div>
      <div className="version"><Link to="research/versions">{t('Research','研究版本')} v{site?.data?.releases.at(-1)?.version ?? '—'}</Link><span>{t('Website','网站版本')} v0.3.0</span></div>
    </div></footer>
  </>;
}

createRoot(document.getElementById('root')!).render(<App/>);
