const env = import.meta.env;

export const AGENCY_CONFIG = {
  brandName: 'VANTIX',
  brandTag: 'DIGITAL STUDIO',
  // Configuración centralizada vía variables de entorno en producción (.env.production / hosting)
  whatsappPhone: (env.VITE_WHATSAPP_PHONE || '573001234567').trim(),
  contactEmail: (env.VITE_CONTACT_EMAIL || 'contacto@vantixstudio.com').trim(),
  siteUrl: (env.VITE_SITE_URL || '').trim(),
  legalName: (env.VITE_LEGAL_NAME || '').trim(),
  legalTaxId: (env.VITE_LEGAL_TAX_ID || '').trim(),
  legalAddress: (env.VITE_LEGAL_ADDRESS || '').trim(),
  regionLabel: {
    es: 'Latinoamérica, EE. UU. y Europa',
    en: 'Latin America, US & Europe',
  },
  heroScrollVideoUrl: '/media/videos/hero-scroll.mp4',
  heroPosterUrl: '/media/posters/hero-poster.svg',
  mediaRights: {
    status: 'cleared' as 'pending' | 'cleared',
    source: 'Producción original propia VANTIX (render procedural 3D local en Python/NumPy/PIL + FFmpeg H.264, /media/videos/hero-scroll.mp4 y /media/posters/hero-poster.svg)',
  },
  maxVisualReferences: 5,
} as const;
