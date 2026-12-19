import React from 'react';
import { Lang } from '../data/demos';
import { TRANSLATIONS } from '../data/translations';

interface ProcessSectionProps {
  lang: Lang;
}

export const ProcessSection: React.FC<ProcessSectionProps> = ({ lang }) => {
  const t = TRANSLATIONS[lang].process;

  return (
    <section
      id="process"
      className="relative z-10 border-t border-white/10 bg-[#0B0F1A]/55 py-24 sm:py-28"
    >
      <div className="mx-auto max-w-7xl px-5 sm:px-8 md:px-12">
        <div className="max-w-3xl">
          <span className="font-mono text-xs uppercase tracking-[0.2em] text-[#38BDF8]">
            {t.eyebrow}
          </span>
          <h2 className="mt-3 font-display text-3xl font-semibold text-white sm:text-5xl">
            {t.title}
          </h2>
          <p className="mt-4 text-sm leading-relaxed text-white/70 sm:text-base">{t.subtitle}</p>
        </div>

        <div className="mt-12 grid grid-cols-1 gap-6 lg:grid-cols-3">
          {t.steps.map((step) => (
            <div
              key={step.num}
              className="vantix-surface relative flex flex-col justify-between rounded-2xl p-7"
            >
              <div>
                <div className="flex items-center justify-between">
                  <span className="inline-flex h-10 w-10 items-center justify-center rounded-full border border-[#22D3EE]/35 bg-[#22D3EE]/10 font-mono text-sm font-semibold text-[#22D3EE]">
                    {step.num}
                  </span>
                  <div className="h-px flex-1 bg-gradient-to-r from-[#22D3EE]/30 to-transparent ml-4" />
                </div>

                <h3 className="mt-6 font-display text-2xl font-semibold text-white">
                  {step.title}
                </h3>
                <p className="mt-3 text-sm leading-relaxed text-white/70">{step.desc}</p>
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
};
