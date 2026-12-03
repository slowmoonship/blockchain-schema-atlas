import { href, source, t, zh } from '../lib/site';
import type { Site } from '../lib/types';
import { Updates } from './Updates';
import { Link } from '../components/ui';

export function SearchForm({value = ''}: {value?:string}) {
  return <form className="global-search" action={href('search')} role="search">
    <label className="sr-only" htmlFor="global-query">{t('Search the atlas','搜索图谱')}</label>
    <svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.7"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 5 5"/></svg>
    <input id="global-query" type="search" name="q" defaultValue={value} placeholder={t('Search chains, tables, fields, models…','搜索公链、表、字段和模型…')} required />
    <button>{t('Search','搜索')} <span aria-hidden="true">↵</span></button>
  </form>;
}

const coverage = [
  {id:'bigquery', title:'BigQuery',desc:[t('Modeled chains','已建模公链'),t('Tables & views','表及视图'),t('Field paths','字段路径')],
    note:t('Public metadata snapshot. Includes views and nested paths.','公开元数据快照，涵盖视图和嵌套路径。'),url:'explorer'},
  {id:'dune',title:'Dune',desc:[t('Identified chains','已识别公链'),t('SQL model files','SQL 模型文件'),t('Static dependencies','静态依赖记录')],
    note:t('Documentation and static source analysis. Production-verified tables: 0.','基于文档和静态源代码分析，生产核验表为 0。'),url:'providers/dune'},
  {id:'independent',title:t('Independent Models','独立数据模型'),desc:[t('Models & products','模型及产品'),t('Sampled chains','真实样本验证公链'),t('Dual-engine products','双引擎验证产品')],
    note:t('Selected historical samples. Dual-engine parity applies to matched inputs.','选定历史样本。双引擎一致性基于相同输入。'),url:'models'},
] as const;

const featured = ['bitcoin','ethereum','solana','bnb','sui','aptos','avalanche','near','polygon'];

export function Home({site}: {site:Site}) {
  return <>
    <section className="intro">
      <h1>{t('Understand Onchain Data.','读懂链上数据。')}</h1>
      <p>{t('Explore blockchain schemas, data architectures, and independently verified analytical models.','探索公链数据结构、数据架构和独立验证的分析模型。')}</p>
      <SearchForm />
      <div className="intro-links"><Link to="explorer">{t('Open Schema Explorer','打开 Schema 浏览器')} →</Link><Link to="blockchains">{t('Browse blockchains','浏览公链')} →</Link><Link to="compare">{t('Compare schemas','比较 Schema')} →</Link></div>
    </section>
    <section>
      <h2>{t('Research coverage','研究覆盖范围')}</h2>
      <div className="coverage">{coverage.map(group=>{
        const row = site.stats[group.id];
        return <article key={group.id}>
          <h3><Link to={group.url}>{group.title} <span aria-hidden="true">↗</span></Link></h3>
          <dl className="stats">{group.desc.map((name,index)=><div key={name}><dt>{name}</dt><dd>{row.values[index].toLocaleString(zh?'zh-CN':'en')}</dd></div>)}</dl>
          <p className="muted">{group.note}</p>
          <a className="timestamp" href={source(row.source,row.version)}>v{row.version} · {row.time.slice(0,10)}</a>
        </article>;
      })}</div>
    </section>
    <section>
      <div className="section-title"><h2>{t('Blockchains','公链目录')}</h2><Link to="blockchains">{t('View directory','查看目录')} →</Link></div>
      <div className="chains-strip">{featured.flatMap(id=>{
        const chain=site.chains.find(row=>row.id===id && row.fields);
        return chain ? [<a key={id} href={href('blockchains/'+id)}><span>{chain.ticker || chain.id}</span>{chain.name}</a>] : [];
      })}</div>
    </section>
    <section className="research-home">
      <h2>{t('Research releases','研究版本')}</h2>
      {site.releases.map((release,index)=><a className="release-row" key={release.version} href={href('research/v'+release.version)}>
        <span>{zh ? ['发现','理解','构建','验证'][index] : release.stage}</span>
        <strong>{zh?release.zh:release.title}</strong><time>{release.date}</time><span aria-hidden="true">→</span>
      </a>)}
    </section>
    <section><div className="section-title"><h2>{t('Recent updates','最近更新')}</h2><Link to="history">{t('View history','查看历史')} →</Link></div><Updates recent={site.recentEvents}/></section>
    <section className="baseline"><h2>{t('Latest baseline','当前基准')}</h2><p>{t('BigQuery public metadata snapshot','BigQuery 公开元数据快照')} · <time>{site.history.collected}</time></p>
      <Link to="history">{t('Schema History','Schema 历史')} →</Link></section>
  </>;
}
