import { products } from '../data/products';

export const GET = () => {
  const siteUrl = (import.meta.env.PUBLIC_SITE_URL ?? 'http://localhost:4321').replace(/\/$/, '');
  const routes = [
    '/', '/anillos-de-compromiso', '/argollas-de-matrimonio', '/aros',
    '/aros-recien-nacido', '/anillos', '/anillos-para-el', '/collares-con-perlas',
    '/colgantes', '/colleras', '/pulseras', '/reparaciones', '/tasacion',
    '/garantia', '/nosotros', '/contacto', '/politica-de-privacidad',
    ...products.map((product) => `/productos/${product.slug}`),
  ];
  const urls = routes.map((route) => `<url><loc>${siteUrl}${route}</loc><changefreq>weekly</changefreq></url>`).join('');
  return new Response(`<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${urls}</urlset>`, {
    headers: { 'Content-Type': 'application/xml; charset=utf-8' },
  });
};
