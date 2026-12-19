import React from 'react';
import { ArrowDownRight, ChevronRight } from 'lucide-react';
import { Lang } from '../data/demos';
import { TRANSLATIONS } from '../data/translations';

interface HeroSectionProps {
  lang: Lang;
  scrollProgress: number;
  simplifyMotion: boolean;
}

export const HeroSection: React.FC<HeroSectionProps> = ({
  lang,
  scrollProgress,
  simplifyMotion,
}) => {
  const t = TRANSLATIONS[lang].hero;
  const pct = Math.round(scrollProgress * 100);

  return (
    <section
      id="top"
      className="relative mx-auto flex min-h-screen max-w-7xl flex-col justify-between px-5 pb-14 pt-32 sm:px-8 sm:pt-36 md:px-12 md:pb-20"
    >
      {/* Top Eyebrow Row */}
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div className="inline-flex items-center gap-2.5 rounded-full border border-white/15 bg-[#0B0F1A]/75 px-4 py-1.5 backdrop-blur-md">
          <span className="h-1.5 w-1.5 rounded-full bg-[#22D3EE]" />
          <span className="font-mono text-[11px] uppercase tracking-[0.18em] text-white/85">
            {t.eyebrow}
          </span>
        </div>

        <div className="inline-flex items-center gap-2 rounded-full border border-white/10 bg-[#0B0F1A]/65 px-3.5 py-1.5 font-mono text-[11px] text-white/65 backdrop-blur-md">
          {simplifyMotion ? (
            <span>{t.reducedMotionNote}</span>
          ) : (
            <>
              <span>{t.scrollTelemetry}</span>
              <span className="text-[#22D3EE]">{pct}%</span>
            </>
          )}
        </div>
      </div>

      {/* Center / Main Editorial Message */}
      <div className="my-16 max-w-4xl md:my-20">
        <h1 className="font-display text-4xl font-semibold leading-[1.04] tracking-tight text-white sm:text-6xl lg:text-7xl">
          {t.h1Line1}
          <br />
          <span className="bg-gradient-to-r from-white via-[#E0F7FA] to-[#38BDF8] bg-clip-text text-transparent">
            {t.h1Line2}
          </span>
        </h1>

        <p className="mt-6 max-w-2xl text-base leading-relaxed text-white/75 sm:text-lg">
          {t.subtitle}
        </p>

        <div className="mt-9 flex flex-wrap items-center gap-3.5">
          <a
            href="#contact"
            className="inline-flex items-center gap-2 rounded-full bg-[#10B981] px-6 py-3.5 text-sm font-semibold text-[#05060A] transition-colors hover:bg-[#34D399]"
          >
            <span>{t.ctaPrimary}</span>
            <ChevronRight className="h-4 w-4" />
          </a>

          <a
            href="#demos"
            className="liquid-glass inline-flex items-center gap-2 rounded-full px-6 py-3.5 text-sm font-medium text-white transition-colors hover:border-[#22D3EE]/50 hover:bg-white/10"
          >
            <span>{t.ctaSecondary}</span>
            <ArrowDownRight className="h-4 w-4 text-[#22D3EE]" />
          </a>
        </div>
      </div>

      {/* Bottom Restrained Architecture Strip */}
      <div className="grid grid-cols-1 gap-3 border-t border-white/10 pt-6 sm:grid-cols-3">
        {t.highlights.map((item) => (
          <div
            key={item.label}
            className="flex flex-col gap-1 rounded-xl border border-white/10 bg-[#0B0F1A]/60 px-4 py-3 backdrop-blur-md"
          >
            <span className="font-mono text-[10px] uppercase tracking-[0.18em] text-white/70">
              {item.label}
            </span>
            <span className="font-display text-sm font-medium text-white sm:text-base">
              {item.value}
            </span>
          </div>
        ))}
      </div>
    </section>
  );
};
