/** Configuración pública de contacto del catálogo. */
export const whatsappPhone = import.meta.env.PUBLIC_WHATSAPP_PHONE ?? '';

/** Valida y normaliza un teléfono internacional para usarlo con wa.me. */
export function normalizeWhatsAppPhone(phone: string): string {
  return phone.replace(/\D/g, '');
}
