import { useEffect, useState } from 'react';

export const base = import.meta.env.BASE_URL;
export const repo = 'https://github.com/slowmoonship/blockchain-schema-atlas';
const segments = location.pathname.slice(base.length).split('/').filter(Boolean);
export const zh = segments[0] === 'zh-CN';
export const route = (zh ? segments.slice(1) : segments).join('/');
export const t = (en: string, cn: string) => zh ? cn : en;
export function href(route = '', chinese = zh) {
  const [path, query] = route.split('?');
  return base + (chinese ? 'zh-CN/' : '') + (path ? path + '/' : '') + (query ? '?' + query : '');
}
export const asset = (file: string) => base + 'generated/' + file;
export const source = (file: string, version = '0.3.0') => repo + '/blob/v' + version + '/' + file;
export const label = (id: string) => ({
  dws_network_activity:'Network Activity',
  dws_transaction_fees:'Transaction Fee Model',
  dws_native_asset_movements:'Native Asset Movement',
}[id] ?? id);
export const modelLayer = (id: string) => ({
  DWD_NATIVE:t('Native models','原生模型'), DWD_COMMON:t('Common models','公共模型'), DWS_ADS:t('Analytical products','业务产品'),
}[id] ?? id);
export const typeLabel = (id: string) => ({
  Blockchain:t('Blockchain','公链'), Dataset:t('Dataset','数据集'), Table:t('Table','表'), Field:t('Field','字段'), Model:t('Model','模型'), Pattern:t('Pattern','设计模式'), Research:t('Research','研究'),
}[id] ?? id);

const cache = new Map<string, Promise<unknown>>();
export function load<T>(key: string): Promise<T> {
  if (!cache.has(key)) {
    cache.set(key, fetch(asset(key+'.json')).then(response => {
      if (!response.ok) throw new Error('HTTP '+response.status);
      return response.json();
    }).catch(error => {
      cache.delete(key);
      throw error;
    }));
  }
  return cache.get(key) as Promise<T>;
}

export function useAsset<T>(key: string) {
  const [result,setResult] = useState<{key: string, data?: T, failed?: boolean}>();
  useEffect(() => {
    if (!key) return;
    let live = true;
    load<T>(key).then(data => { if (live) setResult({key,data}); },
      () => { if (live) setResult({key,failed:true}); });
    return () => { live = false; };
  }, [key]);
  return result?.key === key ? result : undefined;
}
