import React, { useState } from 'react';
import { Check, ChevronDown, Info, ShieldCheck } from 'lucide-react';
import { Lang } from '../data/demos';
import { TRANSLATIONS } from '../data/translations';

interface CommercialSectionProps {
  lang: Lang;
  onSelectTier: (tierId: string) => void;
}

export const CommercialSection: React.FC<CommercialSectionProps> = ({
  lang,
  onSelectTier,
}) => {
  const t = TRANSLATIONS[lang].commercial;
  const [openFaq, setOpenFaq] = useState<number | null>(0);

  return (
    <section
      id="commercial"
      className="relative z-10 border-t border-white/10 bg-[#0B0F1A]/55 py-24 sm:py-28"
    >
      <div className="mx-auto max-w-7xl px-5 sm:px-8 md:px-12">
        <div className="max-w-3xl">
          <span className="font-mono text-xs uppercase tracking-[0.2em] text-[#22D3EE]">
            {t.eyebrow}
          </span>
          <h2 className="mt-3 font-display text-3xl font-semibold text-white sm:text-5xl">
            {t.title}
          </h2>
          <p className="mt-4 text-sm leading-relaxed text-white/70 sm:text-base">{t.subtitle}</p>
        </div>

        {/* Explicit Estimate Disclaimer */}
        <div className="mt-6 flex items-start gap-3 rounded-xl border border-[#38BDF8]/25 bg-[#38BDF8]/10 px-4 py-3 text-xs text-white/80">
          <Info className="mt-0.5 h-4 w-4 shrink-0 text-[#38BDF8]" />
          <span>{t.estimateNotice}</span>
        </div>

        {/* 3 Service Scope Cards */}
        <div className="mt-10 grid grid-cols-1 gap-6 lg:grid-cols-3">
          {t.tiers.map((tier, idx) => (
            <div
              key={tier.id}
              className={`vantix-surface flex flex-col justify-between rounded-2xl p-6 sm:p-7 ${
                idx === 1 ? 'border-[#22D3EE]/45' : ''
              }`}
            >
              <div>
                <span className="inline-block rounded-full border border-white/15 bg-white/5 px-3 py-1 font-mono text-[10px] text-[#38BDF8]">
                  {tier.badge}
                </span>

                <h3 className="mt-4 font-display text-2xl font-semibold text-white">
                  {tier.name}
                </h3>
                <p className="mt-2 font-mono text-sm text-[#22D3EE]">{tier.priceEstimate}</p>
                <p className="mt-3 text-sm leading-relaxed text-white/65">{tier.desc}</p>

                <ul className="mt-6 space-y-2.5 border-t border-white/10 pt-5">
                  {tier.scope.map((point) => (
                    <li key={point} className="flex items-start gap-2.5 text-sm text-white/80">
                      <Check className="mt-0.5 h-4 w-4 shrink-0 text-[#10B981]" />
                      <span>{point}</span>
                    </li>
                  ))}
                </ul>
              </div>

              <button
                type="button"
                onClick={() => onSelectTier(tier.id)}
                className={`mt-7 inline-flex w-full items-center justify-center rounded-xl px-5 py-3 text-sm font-semibold transition-colors ${
                  idx === 1
                    ? 'bg-[#10B981] text-[#05060A] hover:bg-[#34D399]'
                    : 'border border-white/15 bg-white/5 text-white hover:border-[#22D3EE]/45 hover:bg-white/10'
                }`}
              >
                {tier.cta}
              </button>
            </div>
          ))}
        </div>

        {/* Contracting Info + FAQ Grid */}
        <div className="mt-14 grid grid-cols-1 gap-8 lg:grid-cols-12">
          {/* Contracting Information */}
          <div className="vantix-surface rounded-2xl p-6 sm:p-7 lg:col-span-5">
            <div className="flex items-center gap-2.5">
              <ShieldCheck className="h-5 w-5 text-[#10B981]" />
              <h3 className="font-display text-xl font-semibold text-white">
                {t.contractingTitle}
              </h3>
            </div>
            <ul className="mt-5 space-y-3.5">
              {t.contractingItems.map((item) => (
                <li key={item} className="flex items-start gap-2.5 text-sm leading-relaxed text-white/75">
                  <span className="mt-2 h-1.5 w-1.5 shrink-0 rounded-full bg-[#22D3EE]" />
                  <span>{item}</span>
                </li>
              ))}
            </ul>
          </div>

          {/* FAQ Accordion */}
          <div className="vantix-surface rounded-2xl p-6 sm:p-7 lg:col-span-7">
            <h3 className="font-display text-xl font-semibold text-white">{t.faqTitle}</h3>
            <div className="mt-4 divide-y divide-white/10">
              {t.faqs.map((faq, idx) => {
                const isOpen = openFaq === idx;
                return (
                  <div key={faq.q} className="py-3.5">
                    <button
                      type="button"
                      onClick={() => setOpenFaq(isOpen ? null : idx)}
                      aria-expanded={isOpen}
                      className="flex w-full items-center justify-between gap-4 text-left text-sm font-medium text-white transition-colors hover:text-[#22D3EE]"
                    >
                      <span>{faq.q}</span>
                      <ChevronDown
                        className={`h-4 w-4 shrink-0 text-white/55 transition-transform duration-200 ${
                          isOpen ? 'rotate-180 text-[#22D3EE]' : ''
                        }`}
                      />
                    </button>
                    {isOpen && (
                      <p className="mt-2.5 pr-6 text-sm leading-relaxed text-white/65">{faq.a}</p>
                    )}
                  </div>
                );
              })}
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};
