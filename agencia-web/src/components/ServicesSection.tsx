import React from 'react';
import {
  Bot,
  Code2,
  Layers,
  LayoutDashboard,
  ShoppingBag,
  Workflow,
} from 'lucide-react';
import { Lang } from '../data/demos';
import { TRANSLATIONS } from '../data/translations';

interface ServicesSectionProps {
  lang: Lang;
}

const SERVICE_ICONS: Record<string, React.ReactNode> = {
  web: <Code2 className="h-5 w-5 text-[#22D3EE]" />,
  ecommerce: <ShoppingBag className="h-5 w-5 text-[#22D3EE]" />,
  apps: <LayoutDashboard className="h-5 w-5 text-[#22D3EE]" />,
  automation: <Workflow className="h-5 w-5 text-[#22D3EE]" />,
  interactive: <Layers className="h-5 w-5 text-[#22D3EE]" />,
  ai: <Bot className="h-5 w-5 text-[#22D3EE]" />,
};

export const ServicesSection: React.FC<ServicesSectionProps> = ({ lang }) => {
  const t = TRANSLATIONS[lang].services;

  return (
    <section
      id="services"
      className="relative z-10 border-t border-white/10 bg-[#05060A]/95 py-24 sm:py-28"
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

        <div className="mt-12 grid grid-cols-1 gap-5 md:grid-cols-2 lg:grid-cols-3">
          {t.items.map((service, index) => (
            <article
              key={service.id}
              className="vantix-surface group flex flex-col justify-between rounded-2xl p-6 transition-colors duration-200 hover:border-[#22D3EE]/35"
            >
              <div>
                <div className="flex items-center justify-between">
                  <div className="flex h-11 w-11 items-center justify-center rounded-xl border border-[#22D3EE]/25 bg-[#22D3EE]/10">
                    {SERVICE_ICONS[service.id]}
                  </div>
                  <span className="font-mono text-[11px] text-white/65">
                    0{index + 1}
                  </span>
                </div>

                <h3 className="mt-5 font-display text-xl font-semibold text-white">
                  {service.title}
                </h3>
                <p className="mt-2.5 text-sm leading-relaxed text-white/65">{service.desc}</p>
              </div>

              <div className="mt-6 border-t border-white/10 pt-4">
                <span className="font-mono text-[11px] uppercase tracking-wider text-[#38BDF8]/85">
                  {service.tag}
                </span>
              </div>
            </article>
          ))}
        </div>
      </div>
    </section>
  );
};
