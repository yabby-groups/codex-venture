import { unified } from '@astrojs/markdown-remark';
import { defineConfig } from 'astro/config';
import { remarkArticleAnchors } from './src/lib/article-headings.mjs';
import sitemap from '@astrojs/sitemap';
import { articles } from './scripts/metadata.mjs';

const articleDates = new Map(articles.map((article) => [
  `/${article.collection}/${article.slug}/`,
  article.updated ?? article.published,
]));
const tagCounts = new Map();
for (const article of articles) {
  for (const tag of new Set(article.tags)) {
    tagCounts.set(tag, (tagCounts.get(tag) ?? 0) + 1);
  }
}
const excluded = new Set(['/search/', '/404/', '/404.html']);
for (const [tag, count] of tagCounts) {
  if (count === 1) excluded.add(`/tags/${tag}/`);
}

export default defineConfig({
  markdown: { processor: unified({ remarkPlugins: [remarkArticleAnchors] }) },
  site: 'https://codex-venture.com',
  trailingSlash: 'always',
  integrations: [sitemap({
    filter: (url) => !excluded.has(new URL(url).pathname),
    serialize: (item) => {
      const lastmod = articleDates.get(new URL(item.url).pathname);
      return lastmod ? { ...item, lastmod } : item;
    },
  })],
});
