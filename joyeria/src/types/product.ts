/** Categorías disponibles en las rutas públicas del catálogo. */
export type ProductCategory =
  | 'anillos-de-compromiso'
  | 'aros'
  | 'colgantes'
  | 'anillos'
  | 'pulseras'
  | 'perlas';

/** Estados visibles para el visitante. */
export type ProductAvailability = 'disponible' | 'agotado' | 'bajo-pedido';

export type ProductCurrency = 'CLP' | 'ARS' | 'USD' | 'EUR';

export interface ProductImage {
  src: string;
  alt: string;
  width?: number;
  height?: number;
}

export interface Product {
  /** Identificador estable para referencias internas. */
  id: string;
  /** Slug usado en la ruta /productos/[slug]. */
  slug: string;
  nombre: string;
  categoria: ProductCategory;
  descripcion: string;
  material: string;
  precio: number;
  moneda: ProductCurrency;
  imagenes: ProductImage[];
  disponibilidad: ProductAvailability;
}
