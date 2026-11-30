import rss from '@astrojs/rss';
import type { APIContext } from 'astro';
import { allStories, dateKey, storyUrl } from '../lib/content';

export async function GET({ site }: APIContext) {
  const stories = (await allStories()).map((story) => ({
    story,
    activity: story.data.updated ?? dateKey(story.data.published),
  })).sort((a, b) => b.activity.localeCompare(a.activity) ||
    Number(Boolean(b.story.data.updated)) - Number(Boolean(a.story.data.updated)) ||
    b.story.data.published.getTime() - a.story.data.published.getTime());
  return rss({
    title: 'Codex Venture',
    description: '全球 AI 资讯 · Global AI News',
    site: site!,
    customData: '<language>zh-CN</language>',
    items: stories.slice(0, 40).map(({ story }) => ({
      title: story.data.titleZh + ' / ' + story.data.titleEn,
      description: story.data.summaryZh + '\n' + story.data.summaryEn +
        (story.data.updated ? `\n更新 / Updated ${story.data.updated}` : ''),
      pubDate: story.data.published,
      link: storyUrl(story),
      categories: story.data.tags,
    })),
  });
}
