/** Configuración pública de contacto del catálogo. */
export const whatsappPhone = import.meta.env.PUBLIC_WHATSAPP_PHONE ?? '';

/** Valida y normaliza un teléfono internacional para usarlo con wa.me. */
export function normalizeWhatsAppPhone(phone: string): string {
  return phone.replace(/\D/g, '');
}

export interface WhatsAppProductLinkOptions {
  productName: string;
  productRef: string;
  productUrl?: string;
}

/** Genera un enlace de consulta de producto con mensaje prellenado. */
export function generateWhatsAppProductLink({
  productName,
  productRef,
  productUrl,
}: WhatsAppProductLinkOptions): string {
  const phone = normalizeWhatsAppPhone(whatsappPhone);
  if (!phone) {
    throw new Error('PUBLIC_WHATSAPP_PHONE no está configurado.');
  }

  return buildWhatsAppProductLink(phone, { productName, productRef, productUrl });
}

/** Versión pura para pruebas y usos que reciben el teléfono explícitamente. */
export function buildWhatsAppProductLink(
  phone: string,
  { productName, productRef, productUrl }: WhatsAppProductLinkOptions,
): string {
  const normalizedPhone = normalizeWhatsAppPhone(phone);
  if (!normalizedPhone) {
    throw new Error('El número de WhatsApp no puede estar vacío.');
  }

  const message = [
    'Hola, me interesa este producto:',
    `Producto: ${productName}`,
    `Referencia: ${productRef}`,
    ...(productUrl ? [`Enlace: ${productUrl}`] : []),
  ].join('\n');

  return `https://wa.me/${normalizedPhone}?text=${encodeURIComponent(message)}`;
}
