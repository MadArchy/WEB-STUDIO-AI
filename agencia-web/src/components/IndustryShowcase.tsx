import React, { useEffect, useMemo, useRef, useState } from 'react';
import {
  BookmarkCheck,
  BookmarkPlus,
  Building2,
  Check,
  Cpu,
  Expand,
  HeartPulse,
  LayoutGrid,
  Monitor,
  ShoppingBag,
  Smartphone,
  Trash2,
  UtensilsCrossed,
  X,
} from 'lucide-react';
import { AGENCY_CONFIG } from '../config/agency';
import {
  DemoItem,
  INITIAL_DEMOS,
  IndustryId,
  Lang,
  REFERENCE_TRAITS,
  ReferenceTraitId,
  SelectedReference,
} from '../data/demos';
import { INDUSTRY_ORDER, TRANSLATIONS } from '../data/translations';
import { SmartVideo } from './SmartVideo';

interface IndustryShowcaseProps {
  lang: Lang;
  simplifyMotion: boolean;
  selectedReferences: SelectedReference[];
  onToggleReference: (demoId: string) => void;
  onToggleTrait: (demoId: string, trait: ReferenceTraitId) => void;
  onClearReferences: () => void;
  onQuoteWithDemo: (demoId: string) => void;
}

const INDUSTRY_ICONS: Record<IndustryId, React.ReactNode> = {
  all: <LayoutGrid className="h-4 w-4" />,
  restaurants: <UtensilsCrossed className="h-4 w-4" />,
  ecommerce: <ShoppingBag className="h-4 w-4" />,
  realestate: <Building2 className="h-4 w-4" />,
  saas: <Cpu className="h-4 w-4" />,
  health: <HeartPulse className="h-4 w-4" />,
};

export const IndustryShowcase: React.FC<IndustryShowcaseProps> = ({
  lang,
  simplifyMotion,
  selectedReferences,
  onToggleReference,
  onToggleTrait,
  onClearReferences,
  onQuoteWithDemo,
}) => {
  const [activeTab, setActiveTab] = useState<IndustryId>('all');
  const [modalDemo, setModalDemo] = useState<DemoItem | null>(null);
  const [previewDevice, setPreviewDevice] = useState<'desktop' | 'mobile'>('desktop');
  const modalRef = useRef<HTMLDivElement | null>(null);

  useEffect(() => {
    if (!modalDemo) return;
    modalRef.current?.focus();
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') setModalDemo(null);
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [modalDemo]);

  const t = TRANSLATIONS[lang].showcase;
  const tRef = TRANSLATIONS[lang].referenceBar;

  const filteredDemos = useMemo(() => {
    if (activeTab === 'all') return INITIAL_DEMOS;
    return INITIAL_DEMOS.filter((d) => d.industry === activeTab);
  }, [activeTab]);

  const getReference = (demoId: string) =>
    selectedReferences.find((r) => r.demoId === demoId);

  const isMaxReached = selectedReferences.length >= AGENCY_CONFIG.maxVisualReferences;

  return (
    <section
      id="demos"
      className="relative z-10 border-t border-white/10 bg-[#05060A] py-24 sm:py-28"
    >
      <div className="mx-auto max-w-7xl px-5 sm:px-8 md:px-12">
        {/* Section Header */}
        <div className="max-w-3xl">
          <span className="font-mono text-xs uppercase tracking-[0.2em] text-[#22D3EE]">
            {t.eyebrow}
          </span>
          <h2 className="mt-3 font-display text-3xl font-semibold text-white sm:text-5xl">
            {t.title}
          </h2>
          <p className="mt-4 text-sm leading-relaxed text-white/70 sm:text-base">{t.subtitle}</p>
        </div>

        {/* Industry Filter Bar */}
        <div
          role="tablist"
          aria-label="Industry filters"
          className="mt-10 flex flex-wrap items-center gap-2.5"
        >
          {INDUSTRY_ORDER.map((tabId) => {
            const isActive = activeTab === tabId;
            return (
              <button
                key={tabId}
                role="tab"
                aria-selected={isActive}
                type="button"
                onClick={() => setActiveTab(tabId)}
                className={`inline-flex items-center gap-2 rounded-full px-4 py-2 text-xs font-medium transition-colors sm:text-sm ${
                  isActive
                    ? 'bg-white text-[#05060A]'
                    : 'border border-white/15 bg-[#0B0F1A] text-white/75 hover:border-[#22D3EE]/40 hover:text-white'
                }`}
              >
                <span className={isActive ? 'text-[#05060A]' : 'text-[#22D3EE]'}>
                  {INDUSTRY_ICONS[tabId]}
                </span>
                <span>{t.tabs[tabId]}</span>
              </button>
            );
          })}
        </div>

        {/* 5 Initial Flagship Demonstrations Grid */}
        <div className="mt-10 grid grid-cols-1 gap-6 md:grid-cols-2 lg:grid-cols-3">
          {filteredDemos.map((demo) => {
            const refEntry = getReference(demo.id);
            const isSelected = Boolean(refEntry);
            const disabledAdd = !isSelected && isMaxReached;

            return (
              <article
                key={demo.id}
                className={`vantix-surface flex flex-col overflow-hidden rounded-2xl transition-colors duration-200 ${
                  isSelected ? 'border-[#22D3EE]/60' : 'hover:border-white/25'
                }`}
              >
                {/* Browser Frame Bar */}
                <div className="flex items-center justify-between border-b border-white/10 bg-white/[0.02] px-4 py-2.5">
                  <div className="flex items-center gap-1.5">
                    <span className="h-2 w-2 rounded-full bg-white/25" />
                    <span className="h-2 w-2 rounded-full bg-white/25" />
                    <span className="h-2 w-2 rounded-full bg-white/25" />
                    <span className="ml-2 font-mono text-[10px] text-white/70">
                      {demo.id}.vantix.demo
                    </span>
                  </div>

                  <button
                    type="button"
                    onClick={() => {
                      setPreviewDevice('desktop');
                      setModalDemo(demo);
                    }}
                    className="inline-flex items-center gap-1 rounded-full border border-white/15 bg-white/5 px-2.5 py-1 font-mono text-[10px] text-white/85 transition-colors hover:border-[#22D3EE]/50 hover:text-white"
                  >
                    <Expand className="h-3 w-3 text-[#22D3EE]" />
                    <span>{t.previewBtn}</span>
                  </button>
                </div>

                {/* Visibility-Gated Preview Media (Fixed aspect ratio prevents CLS) */}
                <div
                  onClick={() => {
                    setPreviewDevice('desktop');
                    setModalDemo(demo);
                  }}
                  className="relative aspect-[16/10] w-full cursor-pointer overflow-hidden bg-[#05060A]"
                >
                  <SmartVideo
                    src={demo.videoUrl}
                    poster={demo.posterUrl}
                    reducedMotion={simplifyMotion}
                    title={demo.name}
                    className="h-full w-full object-cover"
                  />
                  <div className="pointer-events-none absolute inset-0 bg-gradient-to-t from-[#0B0F1A] via-transparent to-transparent opacity-80" />
                  <div className="absolute bottom-3 left-3 rounded-full border border-white/15 bg-[#05060A]/80 px-3 py-1 font-mono text-[10px] text-[#38BDF8] backdrop-blur-md">
                    {demo.architectureLabel[lang]}
                  </div>
                </div>

                {/* Card Body */}
                <div className="flex flex-1 flex-col justify-between p-5">
                  <div>
                    <div className="flex flex-wrap gap-1.5">
                      {demo.techTags.map((tag) => (
                        <span
                          key={tag}
                          className="rounded-md border border-white/10 bg-white/[0.04] px-2 py-0.5 font-mono text-[10px] text-white/75"
                        >
                          {tag}
                        </span>
                      ))}
                    </div>

                    <h3 className="mt-3 font-display text-xl font-semibold text-white">
                      {demo.name}
                    </h3>
                    <p className="mt-1 text-xs font-medium text-[#38BDF8]/90">
                      {demo.subtitle[lang]}
                    </p>
                    <p className="mt-2.5 text-sm leading-relaxed text-white/65">
                      {demo.description[lang]}
                    </p>
                  </div>

                  {/* Card Actions: Reference Engine Selection */}
                  <div className="mt-5 flex flex-col gap-2 border-t border-white/10 pt-4">
                    <button
                      type="button"
                      disabled={disabledAdd}
                      onClick={() => onToggleReference(demo.id)}
                      className={`inline-flex w-full items-center justify-center gap-2 rounded-xl px-4 py-2.5 text-xs font-semibold transition-colors ${
                        isSelected
                          ? 'border border-[#22D3EE]/50 bg-[#22D3EE]/15 text-[#22D3EE] hover:bg-[#22D3EE]/25'
                          : disabledAdd
                            ? 'cursor-not-allowed border border-white/10 bg-white/5 text-white/35'
                            : 'bg-white text-[#05060A] hover:bg-white/90'
                      }`}
                    >
                      {isSelected ? (
                        <>
                          <BookmarkCheck className="h-4 w-4" />
                          <span>{t.selectedRefBtn}</span>
                        </>
                      ) : (
                        <>
                          <BookmarkPlus className="h-4 w-4" />
                          <span>{disabledAdd ? t.maxRefsHint : t.selectRefBtn}</span>
                        </>
                      )}
                    </button>

                    {/* Inline Trait Selector when selected */}
                    {isSelected && refEntry && (
                      <div className="mt-2 rounded-xl border border-white/10 bg-[#05060A]/80 p-3">
                        <p className="font-mono text-[10px] uppercase tracking-wider text-white/70">
                          {t.configureTraitsLabel}
                        </p>
                        <div className="mt-2 flex flex-wrap gap-1.5">
                          {REFERENCE_TRAITS.map((trait) => {
                            const activeTrait = refEntry.traits.includes(trait);
                            return (
                              <button
                                key={trait}
                                type="button"
                                onClick={() => onToggleTrait(demo.id, trait)}
                                aria-pressed={activeTrait}
                                className={`inline-flex items-center gap-1 rounded-lg px-2 py-1 text-[11px] font-medium transition-colors ${
                                  activeTrait
                                    ? 'bg-[#22D3EE] text-[#05060A]'
                                    : 'border border-white/12 bg-white/[0.03] text-white/70 hover:border-white/30 hover:text-white'
                                }`}
                              >
                                {activeTrait && <Check className="h-3 w-3" />}
                                <span>{t.traits[trait]}</span>
                              </button>
                            );
                          })}
                        </div>
                      </div>
                    )}
                  </div>
                </div>
              </article>
            );
          })}
        </div>

        {/* MOTOR DE REFERENCIAS VISUALES — SUMMARY PANEL */}
        <div
          id="references-engine"
          className="vantix-surface mt-12 rounded-2xl p-6 sm:p-8"
        >
          <div className="flex flex-col justify-between gap-4 border-b border-white/10 pb-5 sm:flex-row sm:items-center">
            <div>
              <div className="flex items-center gap-2.5">
                <BookmarkCheck className="h-5 w-5 text-[#22D3EE]" />
                <h3 className="font-display text-xl font-semibold text-white">
                  {tRef.title}
                </h3>
                <span className="rounded-full border border-[#22D3EE]/35 bg-[#22D3EE]/10 px-2.5 py-0.5 font-mono text-[11px] text-[#22D3EE]">
                  {tRef.selectedCount(selectedReferences.length, AGENCY_CONFIG.maxVisualReferences)}
                </span>
              </div>
              <p className="mt-1.5 text-xs text-white/60">{tRef.webStudioNote}</p>
            </div>

            {selectedReferences.length > 0 && (
              <div className="flex flex-wrap items-center gap-2.5">
                <button
                  type="button"
                  onClick={onClearReferences}
                  className="inline-flex items-center gap-1.5 rounded-xl border border-white/15 bg-white/5 px-3.5 py-2 text-xs font-medium text-white/75 transition-colors hover:bg-white/10 hover:text-white"
                >
                  <Trash2 className="h-3.5 w-3.5" />
                  <span>{tRef.clearAll}</span>
                </button>
                <a
                  href="#contact"
                  className="inline-flex items-center justify-center rounded-xl bg-[#10B981] px-4 py-2 text-xs font-semibold text-[#05060A] transition-colors hover:bg-[#34D399]"
                >
                  {tRef.goToQuote}
                </a>
              </div>
            )}
          </div>

          {selectedReferences.length === 0 ? (
            <p className="mt-5 text-sm text-white/70">{tRef.emptyHint}</p>
          ) : (
            <div className="mt-5 grid grid-cols-1 gap-4 md:grid-cols-2 lg:grid-cols-3">
              {selectedReferences.map((refItem) => {
                const demo = INITIAL_DEMOS.find((d) => d.id === refItem.demoId);
                if (!demo) return null;
                return (
                  <div
                    key={refItem.demoId}
                    className="rounded-xl border border-white/10 bg-[#05060A]/80 p-4"
                  >
                    <div className="flex items-start justify-between gap-2">
                      <div>
                        <h4 className="font-display text-sm font-semibold text-white">
                          {demo.name}
                        </h4>
                        <span className="font-mono text-[10px] text-[#38BDF8]">
                          {demo.architectureLabel[lang]}
                        </span>
                      </div>
                      <button
                        type="button"
                        onClick={() => onToggleReference(demo.id)}
                        aria-label={`Remove ${demo.name}`}
                        className="rounded-lg p-1 text-white/45 transition-colors hover:bg-white/10 hover:text-white"
                      >
                        <X className="h-3.5 w-3.5" />
                      </button>
                    </div>

                    <div className="mt-3 flex flex-wrap gap-1.5">
                      {refItem.traits.map((tr) => (
                        <span
                          key={tr}
                          className="rounded-md bg-[#22D3EE]/15 px-2 py-0.5 font-mono text-[10px] text-[#22D3EE]"
                        >
                          {t.traits[tr]}
                        </span>
                      ))}
                    </div>
                  </div>
                );
              })}
            </div>
          )}
        </div>
      </div>

      {/* FULLSCREEN PREVIEW MODAL (DESKTOP & MOBILE FORMATS) */}
      {modalDemo && (
        <div
          role="dialog"
          aria-modal="true"
          aria-label={modalDemo.name}
          className="fixed inset-0 z-[70] flex items-center justify-center bg-[#05060A]/90 p-4 backdrop-blur-xl sm:p-6"
          onClick={() => setModalDemo(null)}
        >
          <div
            ref={modalRef}
            tabIndex={-1}
            onClick={(e) => e.stopPropagation()}
            className="vantix-surface relative flex max-h-[92vh] w-full max-w-5xl flex-col overflow-hidden rounded-2xl focus:outline-none focus-visible:ring-2 focus-visible:ring-[#22D3EE]"
          >
            {/* Modal Header */}
            <div className="flex flex-wrap items-center justify-between gap-3 border-b border-white/10 px-5 py-4 sm:px-6">
              <div>
                <h3 className="font-display text-lg font-semibold text-white">
                  {modalDemo.name}
                </h3>
                <p className="text-xs text-[#38BDF8]">{modalDemo.subtitle[lang]}</p>
              </div>

              <div className="flex items-center gap-2">
                <div className="flex rounded-full border border-white/15 bg-[#05060A] p-1">
                  <button
                    type="button"
                    onClick={() => setPreviewDevice('desktop')}
                    className={`inline-flex items-center gap-1.5 rounded-full px-3 py-1 text-xs font-medium transition-colors ${
                      previewDevice === 'desktop'
                        ? 'bg-white text-[#05060A]'
                        : 'text-white/70 hover:text-white'
                    }`}
                  >
                    <Monitor className="h-3.5 w-3.5" />
                    <span>Desktop</span>
                  </button>
                  <button
                    type="button"
                    onClick={() => setPreviewDevice('mobile')}
                    className={`inline-flex items-center gap-1.5 rounded-full px-3 py-1 text-xs font-medium transition-colors ${
                      previewDevice === 'mobile'
                        ? 'bg-white text-[#05060A]'
                        : 'text-white/70 hover:text-white'
                    }`}
                  >
                    <Smartphone className="h-3.5 w-3.5" />
                    <span>Mobile</span>
                  </button>
                </div>

                <button
                  type="button"
                  onClick={() => setModalDemo(null)}
                  aria-label={t.modalClose}
                  className="flex h-9 w-9 items-center justify-center rounded-full border border-white/15 bg-white/5 text-white transition-colors hover:bg-white/15"
                >
                  <X className="h-4 w-4" />
                </button>
              </div>
            </div>

            {/* Modal Media + Project Info */}
            <div className="grid flex-1 grid-cols-1 gap-6 overflow-y-auto bg-[#05060A] p-5 lg:grid-cols-12 sm:p-6">
              <div className="flex items-center justify-center lg:col-span-8">
                <div
                  className={`overflow-hidden rounded-xl border border-white/15 bg-black transition-all duration-300 ${
                    previewDevice === 'mobile'
                      ? 'aspect-[9/16] max-h-[56vh] w-[280px]'
                      : 'aspect-video w-full'
                  }`}
                >
                  <SmartVideo
                    src={modalDemo.videoUrl}
                    poster={modalDemo.posterUrl}
                    controls
                    forcePlay
                    reducedMotion={simplifyMotion}
                    title={modalDemo.name}
                    className="h-full w-full object-cover"
                  />
                </div>
              </div>

              <div className="flex flex-col justify-between gap-5 lg:col-span-4">
                <div>
                  <p className="text-sm leading-relaxed text-white/75">
                    {modalDemo.description[lang]}
                  </p>

                  <h4 className="mt-5 font-mono text-[11px] uppercase tracking-wider text-[#22D3EE]">
                    {t.modalHighlightsLabel}
                  </h4>
                  <ul className="mt-2.5 space-y-2">
                    {modalDemo.highlights[lang].map((hl) => (
                      <li key={hl} className="flex items-start gap-2 text-xs text-white/75">
                        <Check className="mt-0.5 h-3.5 w-3.5 shrink-0 text-[#10B981]" />
                        <span>{hl}</span>
                      </li>
                    ))}
                  </ul>
                </div>

                <div className="flex flex-col gap-2.5 border-t border-white/10 pt-4">
                  <button
                    type="button"
                    onClick={() => onToggleReference(modalDemo.id)}
                    className={`inline-flex w-full items-center justify-center gap-2 rounded-xl px-4 py-2.5 text-xs font-semibold transition-colors ${
                      Boolean(getReference(modalDemo.id))
                        ? 'border border-[#22D3EE]/50 bg-[#22D3EE]/15 text-[#22D3EE]'
                        : 'border border-white/20 bg-white/10 text-white hover:bg-white/20'
                    }`}
                  >
                    {Boolean(getReference(modalDemo.id))
                      ? t.modalRefActionRemove
                      : t.modalRefActionAdd}
                  </button>

                  <button
                    type="button"
                    onClick={() => {
                      const id = modalDemo.id;
                      setModalDemo(null);
                      onQuoteWithDemo(id);
                    }}
                    className="inline-flex w-full items-center justify-center rounded-xl bg-[#10B981] px-4 py-2.5 text-xs font-semibold text-[#05060A] transition-colors hover:bg-[#34D399]"
                  >
                    {t.modalQuoteBtn}
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      )}
    </section>
  );
};
