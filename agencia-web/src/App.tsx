import React, { useCallback, useEffect, useState } from 'react';
import { CommercialSection } from './components/CommercialSection';
import { ContactSection } from './components/ContactSection';
import { Footer } from './components/Footer';
import { HeroSection } from './components/HeroSection';
import { IndustryShowcase } from './components/IndustryShowcase';
import { Navbar } from './components/Navbar';
import { ProcessSection } from './components/ProcessSection';
import { ScrollVideoBackground } from './components/ScrollVideoBackground';
import { ServicesSection } from './components/ServicesSection';
import { AGENCY_CONFIG } from './config/agency';
import { Lang, ReferenceTraitId, SelectedReference } from './data/demos';
import { useMotionPreference } from './hooks/useMotionPreference';

const LANG_STORAGE_KEY = 'vantix_lang';

export function App() {
  const [lang, setLang] = useState<Lang>(() => {
    try {
      const saved = window.localStorage.getItem(LANG_STORAGE_KEY);
      return saved === 'en' ? 'en' : 'es';
    } catch {
      return 'es';
    }
  });
  const [scrollProgress, setScrollProgress] = useState<number>(0);
  const [selectedReferences, setSelectedReferences] = useState<SelectedReference[]>([]);
  const [selectedTierId, setSelectedTierId] = useState<string>('commercial');

  const { shouldSimplifyMotion } = useMotionPreference();

  useEffect(() => {
    document.documentElement.lang = lang;
    document.title =
      lang === 'en'
        ? 'VANTIX — Digital Studio | Web Development, 3D Experiences & AI'
        : 'VANTIX — Agencia Digital | Desarrollo Web, Experiencias 3D e IA';
    const metaDesc = document.querySelector('meta[name="description"]');
    if (metaDesc) {
      metaDesc.setAttribute(
        'content',
        lang === 'en'
          ? 'VANTIX — Digital studio specializing in corporate web development, e-commerce, web applications, 3D interactive experiences, and artificial intelligence.'
          : 'VANTIX — Agencia digital de desarrollo web corporativo, e-commerce, dashboards, experiencias interactivas 3D e inteligencia artificial.'
      );
    }
    try {
      window.localStorage.setItem(LANG_STORAGE_KEY, lang);
    } catch {
      // ignore storage restrictions
    }
  }, [lang]);

  const handleToggleLang = useCallback(() => {
    setLang((prev) => (prev === 'es' ? 'en' : 'es'));
  }, []);

  const handleToggleReference = useCallback((demoId: string) => {
    setSelectedReferences((prev) => {
      const exists = prev.some((r) => r.demoId === demoId);
      if (exists) {
        return prev.filter((r) => r.demoId !== demoId);
      }
      if (prev.length >= AGENCY_CONFIG.maxVisualReferences) {
        return prev;
      }
      return [...prev, { demoId, traits: ['cover', 'overall_style'] }];
    });
  }, []);

  const handleToggleTrait = useCallback((demoId: string, trait: ReferenceTraitId) => {
    setSelectedReferences((prev) =>
      prev.map((refItem) => {
        if (refItem.demoId !== demoId) return refItem;
        const has = refItem.traits.includes(trait);
        if (has) {
          // Keep at least 1 trait selected
          if (refItem.traits.length <= 1) return refItem;
          return { ...refItem, traits: refItem.traits.filter((t) => t !== trait) };
        }
        return { ...refItem, traits: [...refItem.traits, trait] };
      })
    );
  }, []);

  const handleClearReferences = useCallback(() => {
    setSelectedReferences([]);
  }, []);

  const handleQuoteWithDemo = useCallback((demoId: string) => {
    setSelectedReferences((prev) => {
      if (prev.some((r) => r.demoId === demoId)) return prev;
      if (prev.length >= AGENCY_CONFIG.maxVisualReferences) return prev;
      return [...prev, { demoId, traits: ['cover', 'overall_style'] }];
    });
    const el = document.getElementById('contact');
    el?.scrollIntoView({ behavior: 'smooth' });
  }, []);

  const handleSelectTier = useCallback((tierId: string) => {
    setSelectedTierId(tierId);
    const el = document.getElementById('contact');
    el?.scrollIntoView({ behavior: 'smooth' });
  }, []);

  return (
    <div className="relative min-h-screen bg-[#05060A] text-white">
      <ScrollVideoBackground
        simplifyMotion={shouldSimplifyMotion}
        onProgressChange={setScrollProgress}
      />

      <div className="relative z-10">
        <Navbar
          lang={lang}
          onToggleLang={handleToggleLang}
          selectedRefsCount={selectedReferences.length}
        />

        <main>
          <HeroSection
            lang={lang}
            scrollProgress={scrollProgress}
            simplifyMotion={shouldSimplifyMotion}
          />
          <ServicesSection lang={lang} />
          <ProcessSection lang={lang} />
          <IndustryShowcase
            lang={lang}
            simplifyMotion={shouldSimplifyMotion}
            selectedReferences={selectedReferences}
            onToggleReference={handleToggleReference}
            onToggleTrait={handleToggleTrait}
            onClearReferences={handleClearReferences}
            onQuoteWithDemo={handleQuoteWithDemo}
          />
          <CommercialSection lang={lang} onSelectTier={handleSelectTier} />
          <ContactSection
            lang={lang}
            selectedReferences={selectedReferences}
            selectedTierId={selectedTierId}
            onSelectTierId={setSelectedTierId}
          />
        </main>

        <Footer lang={lang} />
      </div>
    </div>
  );
}

export default App;
