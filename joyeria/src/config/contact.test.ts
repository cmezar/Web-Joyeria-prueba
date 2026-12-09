import { describe, expect, it } from 'vitest';
import {
  buildWhatsAppProductLink,
  normalizeWhatsAppPhone,
} from './contact';

describe('contacto por WhatsApp', () => {
  it('normaliza un teléfono internacional', () => {
    expect(normalizeWhatsAppPhone('+56 9 1234-5678')).toBe('56912345678');
  });

  it('codifica el mensaje con nombre, referencia y URL', () => {
    const link = buildWhatsAppProductLink('56912345678', {
      productName: 'Anillo oro & diamante',
      productRef: 'anillo-001',
      productUrl: '/productos/anillo-oro',
    });

    expect(link).toContain('https://wa.me/56912345678?text=');
    expect(link).toContain(encodeURIComponent('Producto: Anillo oro & diamante'));
    expect(link).toContain(encodeURIComponent('Referencia: anillo-001'));
    expect(link).toContain(encodeURIComponent('Enlace: /productos/anillo-oro'));
  });

  it('rechaza un número vacío', () => {
    expect(() => buildWhatsAppProductLink('', { productName: 'Aro', productRef: 'aro-001' })).toThrow();
  });
});
