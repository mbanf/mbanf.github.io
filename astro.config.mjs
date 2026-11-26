// @ts-check
import { defineConfig } from 'astro/config';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';

// For a user site (repo named <username>.github.io) keep base at '/'.
// For a project site (repo named e.g. "homepage") set base: '/homepage'.
export default defineConfig({
  site: 'https://mbanf.github.io',
  base: '/',
  trailingSlash: 'ignore',
  build: { format: 'directory' },
  markdown: {
    // $inline$ and $$display$$ LaTeX in project pages, rendered at build time.
    remarkPlugins: [remarkMath],
    rehypePlugins: [rehypeKatex],
  },
});
