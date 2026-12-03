import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

export const base = '/blockchain-schema-atlas/';
export const repository = 'https://github.com/slowmoonship/blockchain-schema-atlas';
export const root = fileURLToPath(new URL('../../', import.meta.url));
export const generated = path.join(root, 'web/public/generated');
export const baseline = '32c9a4076f5fbf785bd8967992e0d6cfd9623096';
export const languages = ['en', 'zh-CN'];
export function page(route, language = 'en') {
  return base + (language === 'en' ? '' : 'zh-CN/') + (route ? route + '/' : '');
}

export function reviewedSource() {
  const entries = execFileSync('git', ['ls-tree', '-rz', baseline], {cwd:root}).toString().split('\0').filter(Boolean);
  const tracked = new Map(entries.map(entry => {
    const [metadata, filename] = entry.split('\t');
    return [filename,metadata.split(' ')[2]];
  }));
  const approved = JSON.parse(fs.readFileSync(new URL('./reviewed-assets.json', import.meta.url)));
  const directories = new Set([...tracked.keys(),...Object.keys(approved)].flatMap(file => {
    const pieces = file.split('/');
    return pieces.slice(1).map((_,index)=>pieces.slice(0,index+1).join('/'));
  }));
  const isApproved = (file) => tracked.has(file) || Object.hasOwn(approved,file);
  const read = (file) => {
    if (!isApproved(file)) throw new Error('Unreviewed source path: ' + file);
    const full = path.join(root, file);
    if (fs.realpathSync(full) !== full || !fs.statSync(full).isFile()) {
      throw new Error('Source must be a regular file in the public checkout: ' + file);
    }
    const content = fs.readFileSync(full);
    const digest = Object.hasOwn(approved,file)
      ? createHash('sha256').update(content).digest('hex')
      : createHash('sha1').update('blob '+content.length+'\0').update(content).digest('hex');
    if (digest !== (approved[file] ?? tracked.get(file))) throw new Error('Source differs from approved content: '+file);
    return content;
  };
  const isDirectory = (directory) => directories.has(directory);
  return { isApproved, isDirectory, read, approvedPaths:Object.keys(approved), json: (file) => JSON.parse(read(file)) };
}

export function write(file, data) {
  const target = path.join(generated,file);
  fs.mkdirSync(path.dirname(target), {recursive:true});
  fs.writeFileSync(target, data);
}

export const objectId = (x) => [x.project_id, x.dataset_id, x.table_id].filter(Boolean).join('.');
export const pick = (obj, keys) => Object.fromEntries(keys.split(' ').map(key => [key, obj[key]]));
