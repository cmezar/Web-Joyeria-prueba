// @ts-check
import { defineConfig } from 'astro/config';

import tailwindcss from '@tailwindcss/vite';

// https://astro.build/config
export default defineConfig({
  vite: {
    plugins: [tailwindcss()],
    server: {
      // Cloudflare Quick Tunnel cambia el subdominio en cada sesión.
      // Solo usar esta configuración durante desarrollo local.
      allowedHosts: true,
    },
  }
});
