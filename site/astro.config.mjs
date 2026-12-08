import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://steambeast-a11y.github.io',
  base: '/catalan-basic/',
  trailingSlash: 'always',
  build: { format: 'directory' },
});
