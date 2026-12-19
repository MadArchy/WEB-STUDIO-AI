import {
  DemoItem,
  IndustryId,
  Lang,
  ReferenceTraitId,
  SelectedReference,
} from './demos';

export const TRANSLATIONS = {
  es: {
    nav: {
      services: 'Servicios',
      process: 'Proceso',
      demos: 'Demos',
      commercial: 'Planes',
      contact: 'Contacto',
      referencesBtn: 'Referencias',
      ctaContact: 'Iniciar Proyecto',
      langSwitchTitle: 'Switch to English',
    },
    hero: {
      eyebrow: 'AGENCIA DIGITAL · INGENIERÍA WEB, 3D E IA',
      h1Line1: 'Experiencias digitales',
      h1Line2: 'diseñadas para liderar.',
      subtitle:
        'En VANTIX diseñamos y desarrollamos sitios web corporativos, e-commerce, aplicaciones y experiencias interactivas 3D a medida, combinando rigor técnico, elegancia visual y enfoque comercial.',
      ctaPrimary: 'Iniciar Proyecto',
      ctaSecondary: 'Explorar Demostraciones',
      scrollTelemetry: 'Escena 3D por scroll',
      reducedMotionNote: 'Modo movimiento reducido activo',
      highlights: [
        { label: 'Enfoque', value: 'Diseño a Medida' },
        { label: 'Idiomas', value: 'Proyectos ES / EN' },
        { label: 'Arquitectura', value: 'React · 3D · IA' },
      ],
    },
    services: {
      eyebrow: 'Servicios Empresariales',
      title: 'Soluciones digitales construidas para escalar tu negocio',
      subtitle:
        'Cada proyecto combina arquitectura frontend sólida, dirección de arte sobria y objetivos comerciales medibles.',
      items: [
        {
          id: 'web',
          title: 'Desarrollo Web',
          desc: 'Sitios corporativos y landing pages de alto estándar visual, optimizados para velocidad, SEO técnico y conversión.',
          tag: 'Corporativo · Bilingüe',
        },
        {
          id: 'ecommerce',
          title: 'Comercio Electrónico',
          desc: 'Tiendas digitales enfocadas en experiencia de compra, catálogos dinámicos, pasarelas de pago y cierre por WhatsApp.',
          tag: 'D2C · Catálogos',
        },
        {
          id: 'apps',
          title: 'Aplicaciones y Dashboards',
          desc: 'Interfaces web a medida, portales de clientes y paneles de control interactivos con arquitectura mantenible.',
          tag: 'SaaS · Paneles',
        },
        {
          id: 'automation',
          title: 'Automatización',
          desc: 'Integración de formularios inteligentes, flujos de captación comercial, CRM y notificaciones operativas.',
          tag: 'Flujos · CRM',
        },
        {
          id: 'interactive',
          title: 'Experiencias Interactivas',
          desc: 'Narrativas visuales controladas por scroll, vistas 3D optimizadas y micro-interacciones pensadas para retener atención.',
          tag: '3D · Scroll Motion',
        },
        {
          id: 'ai',
          title: 'Inteligencia Artificial',
          desc: 'Asistentes comerciales, personalización de interfaces y herramientas internas asistidas por modelos de IA.',
          tag: 'Agentes · Integración',
        },
      ],
    },
    process: {
      eyebrow: 'Proceso de Trabajo',
      title: 'Tres etapas claras desde la referencia hasta el lanzamiento',
      subtitle:
        'Reducimos la incertidumbre combinando nuestro Motor de Referencias Visuales con entregas iterativas transparentes.',
      steps: [
        {
          num: '01',
          title: 'Selección de referencias',
          desc: 'Exploras nuestras demostraciones y eliges hasta 5 referencias marcando exactamente qué elementos te interesan (portada, colores, tipografía, navegación o animaciones).',
        },
        {
          num: '02',
          title: 'Personalización y desarrollo',
          desc: 'Adaptamos la arquitectura visual, textos comerciales, identidad de marca, integraciones de WhatsApp/formularios y optimización de rendimiento.',
        },
        {
          num: '03',
          title: 'Validación y lanzamiento',
          desc: 'Ejecutamos pruebas en escritorio, tablet y móvil, verificamos accesibilidad y velocidad, y publicamos tu sitio listo para operar.',
        },
      ],
    },
    showcase: {
      eyebrow: 'Vitrina de Demostraciones',
      title: 'Explora nuestras 5 demostraciones iniciales por industria',
      subtitle:
        'Previsualiza cada proyecto en formato escritorio o móvil y agrega hasta 5 referencias a tu solicitud eligiendo los elementos específicos que deseas aprovechar.',
      tabs: {
        all: 'Todas (5)',
        restaurants: 'Restaurantes',
        ecommerce: 'E-Commerce',
        realestate: 'Inmobiliaria',
        saas: 'SaaS & IA',
        health: 'Salud',
      },
      previewBtn: 'Vista previa',
      selectRefBtn: 'Agregar como referencia',
      selectedRefBtn: 'Referencia seleccionada',
      maxRefsHint: 'Límite de 5 referencias alcanzado',
      configureTraitsLabel: 'Elementos a aprovechar de esta referencia:',
      modalClose: 'Cerrar vista previa',
      modalHighlightsLabel: 'Claves del proyecto',
      modalRefActionAdd: 'Agregar al Motor de Referencias',
      modalRefActionRemove: 'Quitar de Referencias',
      modalQuoteBtn: 'Cotizar con esta referencia',
      traits: {
        cover: 'Portada',
        navigation: 'Navegación',
        colors: 'Colores',
        typography: 'Tipografía',
        animations: 'Animaciones',
        layout: 'Distribución',
        gallery: 'Galería',
        overall_style: 'Estilo general',
      } as Record<ReferenceTraitId, string>,
    },
    referenceBar: {
      title: 'Motor de Referencias Visuales',
      selectedCount: (n: number, max: number) => `${n} de ${max} referencias seleccionadas`,
      emptyHint:
        'Selecciona hasta 5 demostraciones arriba para armar tu brief visual personalizado.',
      clearAll: 'Limpiar',
      goToQuote: 'Usar en mi cotización',
      webStudioNote:
        'Nota: Este resumen acompaña tu cotización manual con el equipo VANTIX. La composición automática mediante IA está prevista para una futura integración con Web Studio AI.',
    },
    commercial: {
      eyebrow: 'Sección Comercial',
      title: 'Alcances claros, contratación transparente y respuestas directas',
      subtitle:
        'Los tiempos e inversiones indicados son estimaciones referenciales sujetas al alcance definitivo tras revisar tus referencias.',
      estimateNotice:
        'Estimaciones referenciales: los plazos y presupuestos finales se confirman por escrito según el alcance, integraciones y contenido de cada proyecto.',
      tiers: [
        {
          id: 'landing',
          name: 'Landing Corporativa / 3D',
          badge: 'Estimación: 1 a 2 semanas',
          priceEstimate: 'Desde $650 USD (estimación)',
          desc: 'Ideal para lanzar un producto, servicio o campaña con presencia visual superior.',
          scope: [
            'Arquitectura de portada interactiva + secciones clave',
            'Diseño responsive verificado (Desktop, Tablet y Móvil)',
            'Formulario validado + enlace directo a WhatsApp',
            'Optimización base de velocidad y metadatos SEO',
          ],
          cta: 'Solicitar este alcance',
        },
        {
          id: 'commercial',
          name: 'Sitio Web Empresarial / E-Commerce',
          badge: 'Estimación: 2 a 4 semanas',
          priceEstimate: 'Desde $1,400 USD (estimación)',
          desc: 'Solución integral para empresas en crecimiento, marcas D2C, inmobiliarias o clínicas.',
          scope: [
            'Múltiples secciones o catálogo interactivo estructurado',
            'Soporte bilingüe opcional (ES / EN)',
            'Integración con WhatsApp comercial, CRM o pasarela de pago',
            'Pruebas integrales de rendimiento y accesibilidad',
          ],
          cta: 'Solicitar este alcance',
        },
        {
          id: 'custom',
          name: 'Aplicación Web, Dashboard o IA',
          badge: 'Estimación: 4 a 8 semanas',
          priceEstimate: 'Cotización a medida',
          desc: 'Desarrollo personalizado de plataformas SaaS, paneles operativos y flujos con IA.',
          scope: [
            'Arquitectura frontend y backend a medida',
            'Paneles de control, roles y gestión de datos',
            'Automatizaciones e integraciones con APIs o agentes de IA',
            'Documentación técnica y acompañamiento de despliegue',
          ],
          cta: 'Cotizar proyecto a medida',
        },
      ],
      contractingTitle: 'Información de contratación',
      contractingItems: [
        'Propuesta formal con alcance cerrado, hitos de entrega y cronograma antes de iniciar.',
        'Esquema estándar de pago por hitos: 50% al inicio del proyecto y 50% contra validación final.',
        'Entrega de código fuente limpio y documentación operativa; el cliente conserva propiedad total de su dominio y activos.',
        'Soporte post-lanzamiento y evolutivos disponibles bajo plan mensual o bolsa de horas.',
      ],
      faqTitle: 'Preguntas frecuentes',
      faqs: [
        {
          q: '¿Los recursos multimedia de las demos se usan tal cual en mi web?',
          a: 'No necesariamente. Las demostraciones ilustran arquitectura visual, ritmo e interacción. Para producción utilizamos los activos propios de tu marca o licencias verificadas específicamente para tu proyecto.',
        },
        {
          q: '¿Cómo funciona el Motor de Referencias Visuales?',
          a: 'Puedes elegir hasta 5 demos de la vitrina y marcar exactamente qué elementos prefieres (portada, colores, tipografía, navegación, animaciones, etc.). Ese resumen se adjunta automáticamente a tu solicitud de cotización.',
        },
        {
          q: '¿El sitio funcionará rápido en teléfonos móviles?',
          a: 'Sí. Implementamos carga diferida, reproducción de video solo cuando es visible y compatibilidad con modo de movimiento reducido para proteger el rendimiento en dispositivos de menores capacidades.',
        },
        {
          q: '¿Pueden desarrollar el sitio en español e inglés?',
          a: 'Sí. Construimos arquitecturas bilingües nativas con cambio de idioma instantáneo sin recargar la página, como esta misma web de VANTIX.',
        },
      ],
    },
    contact: {
      eyebrow: 'Contacto y Cotización',
      title: 'Conversemos sobre tu próximo proyecto',
      subtitle:
        'Completa tus datos o abre WhatsApp directamente con tu resumen personalizado y las referencias visuales que seleccionaste.',
      nameLabel: 'Nombre completo *',
      namePlaceholder: 'Ej. Andrés Gómez',
      businessLabel: 'Empresa o marca *',
      businessPlaceholder: 'Ej. Grupo Horizonte S.A.',
      emailLabel: 'Correo electrónico *',
      emailPlaceholder: 'nombre@empresa.com',
      phoneLabel: 'Teléfono / WhatsApp (opcional)',
      phonePlaceholder: '+57 300 000 0000',
      serviceLabel: 'Alcance de interés',
      notesLabel: 'Cuéntanos brevemente tu objetivo *',
      notesPlaceholder: 'Describe qué necesitas lanzar, plazo ideal o integraciones requeridas...',
      refsSummaryTitle: 'Referencias visuales adjuntas a esta solicitud',
      refsSummaryEmpty:
        'Aún no has seleccionado referencias en la vitrina. Puedes enviar tu solicitud igual o elegir hasta 5 demos arriba.',
      whatsappPreviewTitle: 'Mensaje personalizado listo para WhatsApp',
      submitBtn: 'Registrar solicitud',
      whatsappBtn: 'Abrir en WhatsApp',
      copyBtn: 'Copiar resumen',
      copiedBtn: 'Copiado',
      successTitle: 'Solicitud validada correctamente',
      successDesc:
        'Hemos verificado tus datos y generado el resumen completo de tu cotización. Puedes copiarlo o abrirlo directamente en WhatsApp para atención inmediata.',
      errors: {
        name: 'Ingresa tu nombre (mínimo 2 caracteres).',
        business: 'Indica el nombre de tu empresa o marca.',
        email: 'Ingresa un correo electrónico válido.',
        notes: 'Cuéntanos brevemente tu proyecto (mínimo 10 caracteres).',
      },
    },
    footer: {
      description:
        'Agencia digital especializada en desarrollo web corporativo, comercio electrónico, aplicaciones, experiencias interactivas 3D e inteligencia artificial.',
      navTitle: 'Navegación',
      servicesTitle: 'Servicios',
      contactTitle: 'Contacto',
      legalTitle: 'Legal',
      legalLinks: {
        terms: 'Términos de uso',
        privacy: 'Política de privacidad',
        cookies: 'Política de cookies',
      },
      rights: 'Todos los derechos reservados.',
      legalModalClose: 'Cerrar',
      legalContent: {
        terms:
          'Los contenidos, estimaciones y demostraciones presentadas en VANTIX tienen carácter informativo y comercial referencial. Todo proyecto se rige por la propuesta técnica y contrato específico acordado con cada cliente.',
        privacy:
          'Los datos ingresados en el formulario de cotización se utilizan exclusivamente para preparar el resumen de solicitud y facilitar el contacto comercial elegido por el visitante. No almacenamos credenciales ni vendemos información a terceros.',
        cookies:
          'Este sitio utiliza únicamente almacenamiento local técnico mínimo necesario para recordar preferencias de interfaz (como el idioma seleccionado ES/EN). No empleamos rastreadores publicitarios invasivos.',
      },
    },
  },
  en: {
    nav: {
      services: 'Services',
      process: 'Process',
      demos: 'Demos',
      commercial: 'Plans',
      contact: 'Contact',
      referencesBtn: 'References',
      ctaContact: 'Start Project',
      langSwitchTitle: 'Cambiar a Español',
    },
    hero: {
      eyebrow: 'DIGITAL STUDIO · WEB ENGINEERING, 3D & AI',
      h1Line1: 'Digital experiences',
      h1Line2: 'engineered to lead.',
      subtitle:
        'At VANTIX we design and build bespoke corporate websites, e-commerce platforms, web applications, and 3D interactive experiences uniting technical rigor, restrained elegance, and commercial focus.',
      ctaPrimary: 'Start Project',
      ctaSecondary: 'Explore Demonstrations',
      scrollTelemetry: 'Scroll-driven 3D scene',
      reducedMotionNote: 'Reduced motion mode active',
      highlights: [
        { label: 'Approach', value: 'Bespoke Design' },
        { label: 'Languages', value: 'ES / EN Builds' },
        { label: 'Architecture', value: 'React · 3D · AI' },
      ],
    },
    services: {
      eyebrow: 'Enterprise Services',
      title: 'Digital solutions built to scale your business',
      subtitle:
        'Every engagement combines clean frontend engineering, refined art direction, and measurable commercial goals.',
      items: [
        {
          id: 'web',
          title: 'Web Development',
          desc: 'High-standard corporate websites and landing pages engineered for speed, technical SEO, and conversion.',
          tag: 'Corporate · Bilingual',
        },
        {
          id: 'ecommerce',
          title: 'E-Commerce',
          desc: 'Digital storefronts centered on buyer experience, dynamic catalogs, payment gateways, and direct WhatsApp checkout.',
          tag: 'D2C · Catalogs',
        },
        {
          id: 'apps',
          title: 'Applications & Dashboards',
          desc: 'Custom web interfaces, client portals, and interactive control dashboards built on maintainable architecture.',
          tag: 'SaaS · Portals',
        },
        {
          id: 'automation',
          title: 'Automation',
          desc: 'Smart form pipelines, lead capture workflows, CRM integrations, and operational notifications.',
          tag: 'Workflows · CRM',
        },
        {
          id: 'interactive',
          title: 'Interactive Experiences',
          desc: 'Scroll-driven visual storytelling, optimized 3D scenes, and purposeful micro-interactions that sustain attention.',
          tag: '3D · Scroll Motion',
        },
        {
          id: 'ai',
          title: 'Artificial Intelligence',
          desc: 'Commercial assistants, adaptive interfaces, and internal workflows powered by modern AI models.',
          tag: 'Agents · Integration',
        },
      ],
    },
    process: {
      eyebrow: 'Work Process',
      title: 'Three clear stages from reference selection to launch',
      subtitle:
        'We remove guesswork by combining our Visual Reference Engine with transparent iterative milestones.',
      steps: [
        {
          num: '01',
          title: 'Reference selection',
          desc: 'Explore our demonstrations and pick up to 5 references, marking exactly which traits you want to leverage (cover, colors, typography, navigation, or animations).',
        },
        {
          num: '02',
          title: 'Customization & development',
          desc: 'We tailor the visual architecture, commercial copy, brand identity, WhatsApp/form integrations, and performance optimizations.',
        },
        {
          num: '03',
          title: 'Validation & launch',
          desc: 'We test across desktop, tablet, and mobile viewports, verify accessibility and speed, and ship your site ready to operate.',
        },
      ],
    },
    showcase: {
      eyebrow: 'Demonstration Showcase',
      title: 'Explore our 5 initial demonstrations by industry',
      subtitle:
        'Preview each project in desktop or mobile format and add up to 5 visual references to your quote by choosing the exact elements you want to keep.',
      tabs: {
        all: 'All (5)',
        restaurants: 'Restaurants',
        ecommerce: 'E-Commerce',
        realestate: 'Real Estate',
        saas: 'SaaS & AI',
        health: 'Healthcare',
      },
      previewBtn: 'Preview',
      selectRefBtn: 'Add as reference',
      selectedRefBtn: 'Reference selected',
      maxRefsHint: 'Limit of 5 references reached',
      configureTraitsLabel: 'Elements to leverage from this reference:',
      modalClose: 'Close preview',
      modalHighlightsLabel: 'Project highlights',
      modalRefActionAdd: 'Add to Reference Engine',
      modalRefActionRemove: 'Remove Reference',
      modalQuoteBtn: 'Quote with this reference',
      traits: {
        cover: 'Cover / Hero',
        navigation: 'Navigation',
        colors: 'Colors',
        typography: 'Typography',
        animations: 'Animations',
        layout: 'Layout',
        gallery: 'Gallery',
        overall_style: 'Overall Style',
      } as Record<ReferenceTraitId, string>,
    },
    referenceBar: {
      title: 'Visual Reference Engine',
      selectedCount: (n: number, max: number) => `${n} of ${max} references selected`,
      emptyHint:
        'Select up to 5 demonstrations above to assemble your personalized visual brief.',
      clearAll: 'Clear',
      goToQuote: 'Use in my quote',
      webStudioNote:
        'Note: This summary accompanies your quote with the VANTIX team. Automated AI composition is planned for a future Web Studio AI integration.',
    },
    commercial: {
      eyebrow: 'Commercial Scope',
      title: 'Clear scopes, transparent engagement, and direct answers',
      subtitle:
        'Timelines and investments shown below are reference estimates subject to final scope confirmation after reviewing your references.',
      estimateNotice:
        'Reference estimates: final timelines and budgets are confirmed in writing based on scope, integrations, and content for each project.',
      tiers: [
        {
          id: 'landing',
          name: 'Corporate / 3D Landing Page',
          badge: 'Estimate: 1 to 2 weeks',
          priceEstimate: 'From $650 USD (estimate)',
          desc: 'Ideal for launching a flagship product, service, or campaign with elevated visual craft.',
          scope: [
            'Interactive hero architecture + core conversion sections',
            'Verified responsive design (Desktop, Tablet & Mobile)',
            'Validated form + direct WhatsApp quote integration',
            'Baseline performance optimization and SEO metadata',
          ],
          cta: 'Request this scope',
        },
        {
          id: 'commercial',
          name: 'Corporate Website / E-Commerce',
          badge: 'Estimate: 2 to 4 weeks',
          priceEstimate: 'From $1,400 USD (estimate)',
          desc: 'Comprehensive solution for growing companies, D2C brands, real estate, or clinics.',
          scope: [
            'Multiple sections or structured interactive catalog',
            'Optional native bilingual support (ES / EN)',
            'Commercial WhatsApp, CRM, or payment gateway integration',
            'End-to-end performance and accessibility testing',
          ],
          cta: 'Request this scope',
        },
        {
          id: 'custom',
          name: 'Web App, Dashboard or AI',
          badge: 'Estimate: 4 to 8 weeks',
          priceEstimate: 'Custom proposal',
          desc: 'Bespoke engineering for SaaS platforms, operational dashboards, and AI workflows.',
          scope: [
            'Custom frontend and backend architecture',
            'Control panels, user roles, and data management',
            'API automations and AI assistant integrations',
            'Technical documentation and deployment handover',
          ],
          cta: 'Request custom quote',
        },
      ],
      contractingTitle: 'Contracting terms',
      contractingItems: [
        'Formal written proposal with defined scope, delivery milestones, and schedule before kickoff.',
        'Standard milestone payment structure: 50% at kickoff and 50% upon final validation.',
        'Clean source code handover and operational documentation; full domain and asset ownership stays with the client.',
        'Post-launch support and iterative upgrades available via monthly retainer or hour packs.',
      ],
      faqTitle: 'Frequently asked questions',
      faqs: [
        {
          q: 'Are the demo media assets reused directly on my website?',
          a: 'Not necessarily. Demonstrations showcase visual architecture, pacing, and interaction. Production builds use your own brand assets or explicitly verified licenses for your project.',
        },
        {
          q: 'How does the Visual Reference Engine work?',
          a: 'You can pick up to 5 showcase demos and select the exact elements you want to keep (cover, colors, typography, navigation, animations, etc.). That structured summary attaches automatically to your quote request.',
        },
        {
          q: 'Will the website stay fast on mobile devices?',
          a: 'Yes. We implement lazy loading, visibility-gated video playback, and prefers-reduced-motion support to protect battery and frame rates on lower-capability devices.',
        },
        {
          q: 'Can you build the website in both Spanish and English?',
          a: 'Yes. We build native bilingual architectures with instant client-side language switching, just like this VANTIX website.',
        },
      ],
    },
    contact: {
      eyebrow: 'Contact & Quote',
      title: 'Let us discuss your next project',
      subtitle:
        'Complete your details or open WhatsApp directly with your tailored brief and selected visual references.',
      nameLabel: 'Full name *',
      namePlaceholder: 'e.g. Alex Morgan',
      businessLabel: 'Company or brand *',
      businessPlaceholder: 'e.g. Horizon Group LLC',
      emailLabel: 'Email address *',
      emailPlaceholder: 'name@company.com',
      phoneLabel: 'Phone / WhatsApp (optional)',
      phonePlaceholder: '+1 305 000 0000',
      serviceLabel: 'Scope of interest',
      notesLabel: 'Briefly describe your goal *',
      notesPlaceholder: 'Share what you want to launch, target timeline, or key integrations...',
      refsSummaryTitle: 'Visual references attached to this request',
      refsSummaryEmpty:
        'No visual references selected yet. You can submit as-is or pick up to 5 demos in the showcase above.',
      whatsappPreviewTitle: 'Personalized quote message ready for WhatsApp',
      submitBtn: 'Submit request',
      whatsappBtn: 'Open in WhatsApp',
      copyBtn: 'Copy brief',
      copiedBtn: 'Copied',
      successTitle: 'Request validated successfully',
      successDesc:
        'Your details have been validated and your complete quote summary is ready. Copy it or open WhatsApp directly for an immediate response.',
      errors: {
        name: 'Please enter your name (at least 2 characters).',
        business: 'Please enter your company or brand name.',
        email: 'Please enter a valid email address.',
        notes: 'Please briefly describe your project (at least 10 characters).',
      },
    },
    footer: {
      description:
        'Digital studio specializing in corporate web development, e-commerce, web applications, 3D interactive experiences, and artificial intelligence.',
      navTitle: 'Navigation',
      servicesTitle: 'Services',
      contactTitle: 'Contact',
      legalTitle: 'Legal',
      legalLinks: {
        terms: 'Terms of Use',
        privacy: 'Privacy Policy',
        cookies: 'Cookie Policy',
      },
      rights: 'All rights reserved.',
      legalModalClose: 'Close',
      legalContent: {
        terms:
          'Content, estimates, and demonstrations presented on VANTIX are provided for informational and commercial reference. Every engagement is governed by the formal proposal and agreement signed with each client.',
        privacy:
          'Information entered in the quote form is used solely to prepare your request summary and enable your chosen commercial contact channel. We do not store sensitive credentials or sell data to third parties.',
        cookies:
          'This website uses only minimal technical local storage to remember interface preferences (such as selected language ES/EN). No invasive advertising trackers are used.',
      },
    },
  },
} as const;

export function buildQuoteSummary(params: {
  lang: Lang;
  serviceName: string;
  selectedReferences: SelectedReference[];
  demosCatalog: DemoItem[];
  clientName?: string;
  businessName?: string;
  email?: string;
  phone?: string;
  notes?: string;
}): string {
  const {
    lang,
    serviceName,
    selectedReferences,
    demosCatalog,
    clientName,
    businessName,
    email,
    phone,
    notes,
  } = params;
  const traitLabels = TRANSLATIONS[lang].showcase.traits;

  const refLines = selectedReferences
    .map((ref, idx) => {
      const demo = demosCatalog.find((d) => d.id === ref.demoId);
      if (!demo) return null;
      const traitsText =
        ref.traits.length > 0
          ? ref.traits.map((tr) => traitLabels[tr]).join(', ')
          : traitLabels.overall_style;
      return `  ${idx + 1}. ${demo.name} (${traitsText})`;
    })
    .filter(Boolean);

  const safe = (v: string | undefined, max: number) => (v ? v.trim().slice(0, max) : undefined);
  const cName = safe(clientName, 80);
  const bName = safe(businessName, 100);
  const cEmail = safe(email, 120);
  const cPhone = safe(phone, 32);
  const cNotes = safe(notes, 500);

  if (lang === 'es') {
    const lines = [
      'Hola equipo de *VANTIX*, deseo solicitar una cotización:',
      `• *Alcance de interés:* ${serviceName}`,
      cName ? `• *Nombre:* ${cName}` : null,
      bName ? `• *Empresa / Marca:* ${bName}` : null,
      cEmail ? `• *Correo:* ${cEmail}` : null,
      cPhone ? `• *Teléfono:* ${cPhone}` : null,
      cNotes ? `• *Objetivo:* ${cNotes}` : null,
      refLines.length > 0 ? '• *Referencias visuales seleccionadas:*' : null,
      ...refLines,
    ].filter(Boolean);
    return lines.join('\n');
  }

  const lines = [
    'Hello *VANTIX* team, I would like to request a project quote:',
    `• *Scope of interest:* ${serviceName}`,
    cName ? `• *Name:* ${cName}` : null,
    bName ? `• *Company / Brand:* ${bName}` : null,
    cEmail ? `• *Email:* ${cEmail}` : null,
    cPhone ? `• *Phone:* ${cPhone}` : null,
    cNotes ? `• *Goal:* ${cNotes}` : null,
    refLines.length > 0 ? '• *Selected visual references:*' : null,
    ...refLines,
  ].filter(Boolean);
  return lines.join('\n');
}

export function buildWhatsappUrl(phone: string, message: string): string {
  const cleanPhone = phone.replace(/[^\d]/g, '');
  return `https://wa.me/${cleanPhone}?text=${encodeURIComponent(message)}`;
}

export const INDUSTRY_ORDER: IndustryId[] = [
  'all',
  'restaurants',
  'ecommerce',
  'realestate',
  'saas',
  'health',
];
