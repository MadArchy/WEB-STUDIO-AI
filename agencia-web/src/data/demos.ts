export type Lang = 'es' | 'en';

export type IndustryId =
  | 'all'
  | 'restaurants'
  | 'ecommerce'
  | 'realestate'
  | 'saas'
  | 'health';

export type ReferenceTraitId =
  | 'cover'
  | 'navigation'
  | 'colors'
  | 'typography'
  | 'animations'
  | 'layout'
  | 'gallery'
  | 'overall_style';

export const REFERENCE_TRAITS: ReferenceTraitId[] = [
  'cover',
  'navigation',
  'colors',
  'typography',
  'animations',
  'layout',
  'gallery',
  'overall_style',
];

export interface SelectedReference {
  demoId: string;
  traits: ReferenceTraitId[];
}

export interface DemoItem {
  id: string;
  industry: Exclude<IndustryId, 'all'>;
  name: string;
  videoUrl: string;
  posterUrl: string;
  promptRef: string;
  rights: {
    status: 'pending' | 'cleared';
    source: string;
  };
  techTags: string[];
  architectureLabel: { es: string; en: string };
  subtitle: { es: string; en: string };
  description: { es: string; en: string };
  highlights: { es: string[]; en: string[] };
}

/**
 * Extensible catalog of VANTIX initial flagship demos (5 industries).
 * Adding a new demonstration requires only appending an object to this array.
 */
export const INITIAL_DEMOS: DemoItem[] = [
  {
    id: 'emberbun',
    industry: 'restaurants',
    name: 'Ember & Bun 3D',
    videoUrl: '/media/videos/emberbun.mp4',
    posterUrl: '/media/posters/emberbun-poster.jpg',
    promptRef: '01-emberbun-burger-stack.md',
    rights: { status: 'cleared', source: 'Producción original propia VANTIX (póster original + composición 2.5D local Python/FFmpeg H.264, /media/videos/emberbun.mp4)' },
    techTags: ['Scroll-Story 3D', 'Canvas', 'Pedidos WhatsApp'],
    architectureLabel: { es: 'Experiencia Gastronómica 3D', en: '3D Culinary Experience' },
    subtitle: {
      es: 'Restaurantes & Hospitalidad · Ensamblaje interactivo por capas',
      en: 'Restaurants & Hospitality · Layer-by-layer interactive storytelling',
    },
    description: {
      es: 'Secuencia visual controlada por desplazamiento que presenta el producto estrella paso a paso antes de dirigir al menú digital y pedidos directos.',
      en: 'Scroll-driven visual sequence showcasing the signature product layer by layer before guiding visitors into the digital menu and direct ordering.',
    },
    highlights: {
      es: ['Portada cinematográfica a pantalla completa', 'Transiciones suaves hacia carta y reservas', 'Optimizado para pedidos móviles por WhatsApp'],
      en: ['Full-viewport cinematic cover', 'Smooth transition into menu and reservations', 'Optimized for mobile WhatsApp ordering'],
    },
  },
  {
    id: 'novu-couture',
    industry: 'ecommerce',
    name: 'Novu Couture',
    videoUrl: '/media/videos/novu-couture.mp4',
    posterUrl: '/media/posters/novu-poster.jpg',
    promptRef: '17-novu-fox-couture.md',
    rights: { status: 'cleared', source: 'Producción original propia VANTIX (póster original + composición 2.5D local Python/FFmpeg H.264, /media/videos/novu-couture.mp4)' },
    techTags: ['E-Commerce Editorial', 'Lookbook 3D', 'Catálogo Móvil'],
    architectureLabel: { es: 'Tienda Editorial Interactiva', en: 'Interactive Editorial Store' },
    subtitle: {
      es: 'Comercio Electrónico & Moda · Vitrina visual con enfoque en conversión',
      en: 'E-Commerce & Fashion · Conversion-focused visual storefront',
    },
    description: {
      es: 'Estructura de tienda de alto nivel que combina narrativa editorial, enfoque de producto en movimiento y navegación limpia hacia el carrito.',
      en: 'High-end storefront architecture combining editorial narrative, motion product framing, and clean navigation into checkout.',
    },
    highlights: {
      es: ['Estética de lujo para marcas D2C y moda', 'Galería visual enfocada en detalles y materiales', 'Navegación minimalista sin distracciones'],
      en: ['Luxury aesthetic for D2C and fashion brands', 'Visual gallery highlighting textures and materials', 'Minimalist distraction-free navigation'],
    },
  },
  {
    id: 'harborlux',
    industry: 'realestate',
    name: 'Harborlux Penthouse',
    videoUrl: '/media/videos/harborlux.mp4',
    posterUrl: '/media/posters/harborlux-poster.jpg',
    promptRef: '31-harborlux-penthouse-rain.md',
    rights: { status: 'cleared', source: 'Producción original propia VANTIX (póster original + composición 2.5D lluvia/reflejos local Python/FFmpeg H.264, /media/videos/harborlux.mp4)' },
    techTags: ['Inmobiliaria Premium', 'Ambient 3D', 'Captación VIP'],
    architectureLabel: { es: 'Presentación Arquitectónica', en: 'Architectural Showcase' },
    subtitle: {
      es: 'Inmobiliaria & Arquitectura · Recorrido nocturno y fichas técnicas',
      en: 'Real Estate & Architecture · Atmospheric tour and technical specs',
    },
    description: {
      es: 'Diseñado para desarrollos inmobiliarios, constructoras y estudios de arquitectura que buscan proyectar exclusividad y captar citas calificadas.',
      en: 'Crafted for property developers and architecture studios looking to project exclusivity and capture qualified viewing appointments.',
    },
    highlights: {
      es: ['Escena atmosférica de alto impacto visual', 'Presentación clara de tipologías y amenidades', 'Integración directa con asesores comerciales'],
      en: ['High-impact atmospheric architectural hero', 'Clear layout for floorplans and amenities', 'Direct routing to sales advisors'],
    },
  },
  {
    id: 'nightward-saas',
    industry: 'saas',
    name: 'Nightward Cloud AI',
    videoUrl: '/media/videos/nightward-saas.mp4',
    posterUrl: '/media/posters/nightward-poster.jpg',
    promptRef: '10-nightward-velvet-shield-landing.md',
    rights: { status: 'cleared', source: 'Producción original propia VANTIX (póster original + composición 2.5D ondas/aura local Python/FFmpeg H.264, /media/videos/nightward-saas.mp4)' },
    techTags: ['B2B SaaS', 'Liquid Glass', 'Dashboards & IA'],
    architectureLabel: { es: 'Plataforma SaaS / Enterprise', en: 'Enterprise SaaS Platform' },
    subtitle: {
      es: 'SaaS, Software & IA · Landing tecnológica con arquitectura modular',
      en: 'SaaS, Software & AI · Modular high-trust product landing page',
    },
    description: {
      es: 'Enfoque corporativo de software empresarial con bloques de producto, arquitectura clara de beneficios y llamado directo a demostraciones.',
      en: 'Corporate enterprise software layout featuring modular product blocks, clear benefit hierarchy, and frictionless demo requests.',
    },
    highlights: {
      es: ['Estética tecnológica sobria y corporativa', 'Bloques escalables para funciones y precios', 'Base ideal para SaaS, ciberseguridad y fintech'],
      en: ['Restrained corporate technology aesthetic', 'Scalable blocks for features and pricing', 'Ideal foundation for SaaS, security, and fintech'],
    },
  },
  {
    id: 'solvane-health',
    industry: 'health',
    name: 'Solvane Med & Biotech',
    videoUrl: '/media/videos/solvane-health.mp4',
    posterUrl: '/media/posters/solvane-poster.jpg',
    promptRef: '114-solvane-dna-helix.md',
    rights: { status: 'cleared', source: 'Producción original propia VANTIX (póster original + composición 2.5D bioluminiscencia local Python/FFmpeg H.264, /media/videos/solvane-health.mp4)' },
    techTags: ['Clínicas & MedTech', 'Bio-Motion 3D', 'Agenda Citas'],
    architectureLabel: { es: 'Autoridad Clínica & Salud', en: 'Clinical & Biotech Authority' },
    subtitle: {
      es: 'Salud, Clínicas & Biotecnología · Precisión visual y confianza médica',
      en: 'Health, Clinics & Biotech · Visual precision and clinical trust',
    },
    description: {
      es: 'Combina visualización biomédica 3D con estructura informativa limpia orientada a clínicas especializadas, laboratorios y centros de bienestar.',
      en: 'Pairs 3D biomedical visuals with a clean informational hierarchy tailored for specialized clinics, labs, and wellness centers.',
    },
    highlights: {
      es: ['Diseño limpio orientado a confianza y credibilidad', 'Presentación ordenada de especialidades y equipo', 'Flujo directo de solicitud de citas'],
      en: ['Clean layout engineered for patient credibility', 'Structured showcase of specialties and medical team', 'Direct appointment booking flow'],
    },
  },
];
