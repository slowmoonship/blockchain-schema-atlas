import fs from 'node:fs';
import path from 'node:path';
import { page, languages, base } from './catalog.mjs';

const template = fs.readFileSync('dist/index.html','utf8');
for (const route of JSON.parse(fs.readFileSync('dist/generated/routes.json'))) {
  for (const language of languages) {
    const target = path.join('dist',page(route,language).slice(base.length),'index.html');
    fs.mkdirSync(path.dirname(target),{recursive:true});
    fs.writeFileSync(target,template.replace('lang="en"','lang="'+language+'"'));
  }
}
fs.writeFileSync('dist/404.html',template);
fs.writeFileSync('dist/.nojekyll','');
