import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// Set SITE_URL to your live address, e.g. https://falahkhanji.github.io
// If you deploy to a project repo (https://<user>.github.io/<repo>), also set BASE_PATH=/<repo>
export default defineConfig({
  site: process.env.SITE_URL || 'https://falahkhanji.github.io',
  base: process.env.BASE_PATH || '/',
  trailingSlash: 'ignore',
  // ARTIFACT=1 builds flat .html files for hosting outside GitHub Pages
  outDir: process.env.ARTIFACT ? './dist-artifact' : './dist',
  build: { format: process.env.ARTIFACT ? 'file' : 'directory' },
  integrations: [sitemap()],
});
