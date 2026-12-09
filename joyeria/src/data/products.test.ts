import { describe, expect, it } from 'vitest';
import { products } from './products';

describe('catálogo de productos', () => {
  it('filtra productos por categoría', () => {
    const aros = products.filter((product) => product.categoria === 'aros');
    expect(aros).toHaveLength(3);
    expect(aros.every((product) => product.categoria === 'aros')).toBe(true);
  });

  it('devuelve undefined para un slug inexistente', () => {
    const product = products.find((item) => item.slug === 'producto-inexistente');
    expect(product).toBeUndefined();
  });
});
