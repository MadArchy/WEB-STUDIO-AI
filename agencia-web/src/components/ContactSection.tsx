import React, { useEffect, useMemo, useState } from 'react';
import {
  AlertCircle,
  BookmarkCheck,
  Check,
  CheckCircle2,
  Copy,
  Mail,
  MessageCircle,
  Send,
} from 'lucide-react';
import { AGENCY_CONFIG } from '../config/agency';
import { INITIAL_DEMOS, Lang, SelectedReference } from '../data/demos';
import {
  TRANSLATIONS,
  buildQuoteSummary,
  buildWhatsappUrl,
} from '../data/translations';

interface ContactSectionProps {
  lang: Lang;
  selectedReferences: SelectedReference[];
  selectedTierId: string;
  onSelectTierId: (tierId: string) => void;
}

interface FormErrors {
  name?: string;
  business?: string;
  email?: string;
  notes?: string;
}

const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

export const ContactSection: React.FC<ContactSectionProps> = ({
  lang,
  selectedReferences,
  selectedTierId,
  onSelectTierId,
}) => {
  const t = TRANSLATIONS[lang].contact;
  const tiers = TRANSLATIONS[lang].commercial.tiers;
  const traitLabels = TRANSLATIONS[lang].showcase.traits;

  const [clientName, setClientName] = useState('');
  const [businessName, setBusinessName] = useState('');
  const [email, setEmail] = useState('');
  const [phone, setPhone] = useState('');
  const [notes, setNotes] = useState('');
  const [errors, setErrors] = useState<FormErrors>({});
  const [submitted, setSubmitted] = useState(false);
  const [copied, setCopied] = useState(false);

  const activeTier = useMemo(
    () => tiers.find((item) => item.id === selectedTierId) || tiers[1],
    [tiers, selectedTierId]
  );

  // Clear stale validation messages on language toggle
  useEffect(() => {
    setErrors({});
  }, [lang]);

  const liveMessage = useMemo(
    () =>
      buildQuoteSummary({
        lang,
        serviceName: activeTier.name,
        selectedReferences,
        demosCatalog: INITIAL_DEMOS,
        clientName: clientName.trim() || undefined,
        businessName: businessName.trim() || undefined,
        email: email.trim() || undefined,
        phone: phone.trim() || undefined,
        notes: notes.trim() || undefined,
      }),
    [lang, activeTier.name, selectedReferences, clientName, businessName, email, phone, notes]
  );

  const whatsappUrl = useMemo(
    () => buildWhatsappUrl(AGENCY_CONFIG.whatsappPhone, liveMessage),
    [liveMessage]
  );

  const validate = (): FormErrors => {
    const next: FormErrors = {};
    if (clientName.trim().length < 2) next.name = t.errors.name;
    if (businessName.trim().length < 2) next.business = t.errors.business;
    if (!EMAIL_RE.test(email.trim())) next.email = t.errors.email;
    if (notes.trim().length < 10) next.notes = t.errors.notes;
    return next;
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    const nextErrors = validate();
    setErrors(nextErrors);
    if (Object.keys(nextErrors).length > 0) {
      setSubmitted(false);
      return;
    }
    setSubmitted(true);
    navigator.clipboard?.writeText(liveMessage).catch(() => {});
  };

  const handleCopy = () => {
    navigator.clipboard?.writeText(liveMessage).then(() => {
      setCopied(true);
      setTimeout(() => setCopied(false), 2200);
    });
  };

  return (
    <section
      id="contact"
      className="relative z-10 border-t border-white/10 bg-[#05060A] py-24 sm:py-28"
    >
      <div className="mx-auto max-w-7xl px-5 sm:px-8 md:px-12">
        <div className="max-w-3xl">
          <span className="font-mono text-xs uppercase tracking-[0.2em] text-[#10B981]">
            {t.eyebrow}
          </span>
          <h2 className="mt-3 font-display text-3xl font-semibold text-white sm:text-5xl">
            {t.title}
          </h2>
          <p className="mt-4 text-sm leading-relaxed text-white/70 sm:text-base">{t.subtitle}</p>
        </div>

        <div className="mt-12 grid grid-cols-1 gap-8 lg:grid-cols-12">
          {/* LEFT: Validated Bilingual Quote Form (7 cols) */}
          <form
            noValidate
            onSubmit={handleSubmit}
            className="vantix-surface rounded-2xl p-6 sm:p-8 lg:col-span-7"
          >
            {/* Scope Selector */}
            <div>
              <label
                htmlFor="vantix-service-select"
                className="block text-xs font-medium text-white/80"
              >
                {t.serviceLabel}
              </label>
              <select
                id="vantix-service-select"
                value={activeTier.id}
                onChange={(e) => {
                  onSelectTierId(e.target.value);
                  setSubmitted(false);
                }}
                className="mt-2 w-full rounded-xl border border-white/15 bg-[#05060A] px-4 py-3 text-sm text-white focus:border-[#22D3EE] focus:outline-none"
              >
                {tiers.map((tier) => (
                  <option key={tier.id} value={tier.id}>
                    {tier.name} — {tier.priceEstimate}
                  </option>
                ))}
              </select>
            </div>

            {/* Name & Business */}
            <div className="mt-5 grid grid-cols-1 gap-4 sm:grid-cols-2">
              <div>
                <label htmlFor="vantix-name" className="block text-xs font-medium text-white/80">
                  {t.nameLabel}
                </label>
                <input
                  id="vantix-name"
                  type="text"
                  maxLength={80}
                  value={clientName}
                  onChange={(e) => {
                    setClientName(e.target.value);
                    if (errors.name) setErrors((prev) => ({ ...prev, name: undefined }));
                  }}
                  placeholder={t.namePlaceholder}
                  aria-invalid={Boolean(errors.name)}
                  className="mt-1.5 w-full rounded-xl border border-white/15 bg-[#05060A] px-3.5 py-2.5 text-sm text-white placeholder-white/35 focus:border-[#22D3EE] focus:outline-none"
                />
                {errors.name && (
                  <p className="mt-1.5 flex items-center gap-1 text-xs text-rose-400">
                    <AlertCircle className="h-3.5 w-3.5" />
                    <span>{errors.name}</span>
                  </p>
                )}
              </div>

              <div>
                <label
                  htmlFor="vantix-business"
                  className="block text-xs font-medium text-white/80"
                >
                  {t.businessLabel}
                </label>
                <input
                  id="vantix-business"
                  type="text"
                  maxLength={100}
                  value={businessName}
                  onChange={(e) => {
                    setBusinessName(e.target.value);
                    if (errors.business) setErrors((prev) => ({ ...prev, business: undefined }));
                  }}
                  placeholder={t.businessPlaceholder}
                  aria-invalid={Boolean(errors.business)}
                  className="mt-1.5 w-full rounded-xl border border-white/15 bg-[#05060A] px-3.5 py-2.5 text-sm text-white placeholder-white/35 focus:border-[#22D3EE] focus:outline-none"
                />
                {errors.business && (
                  <p className="mt-1.5 flex items-center gap-1 text-xs text-rose-400">
                    <AlertCircle className="h-3.5 w-3.5" />
                    <span>{errors.business}</span>
                  </p>
                )}
              </div>
            </div>

            {/* Email & Phone */}
            <div className="mt-4 grid grid-cols-1 gap-4 sm:grid-cols-2">
              <div>
                <label htmlFor="vantix-email" className="block text-xs font-medium text-white/80">
                  {t.emailLabel}
                </label>
                <input
                  id="vantix-email"
                  type="email"
                  maxLength={120}
                  value={email}
                  onChange={(e) => {
                    setEmail(e.target.value);
                    if (errors.email) setErrors((prev) => ({ ...prev, email: undefined }));
                  }}
                  placeholder={t.emailPlaceholder}
                  aria-invalid={Boolean(errors.email)}
                  className="mt-1.5 w-full rounded-xl border border-white/15 bg-[#05060A] px-3.5 py-2.5 text-sm text-white placeholder-white/35 focus:border-[#22D3EE] focus:outline-none"
                />
                {errors.email && (
                  <p className="mt-1.5 flex items-center gap-1 text-xs text-rose-400">
                    <AlertCircle className="h-3.5 w-3.5" />
                    <span>{errors.email}</span>
                  </p>
                )}
              </div>

              <div>
                <label htmlFor="vantix-phone" className="block text-xs font-medium text-white/80">
                  {t.phoneLabel}
                </label>
                <input
                  id="vantix-phone"
                  type="tel"
                  maxLength={32}
                  value={phone}
                  onChange={(e) => setPhone(e.target.value)}
                  placeholder={t.phonePlaceholder}
                  className="mt-1.5 w-full rounded-xl border border-white/15 bg-[#05060A] px-3.5 py-2.5 text-sm text-white placeholder-white/35 focus:border-[#22D3EE] focus:outline-none"
                />
              </div>
            </div>

            {/* Notes */}
            <div className="mt-4">
              <label htmlFor="vantix-notes" className="block text-xs font-medium text-white/80">
                {t.notesLabel}
              </label>
              <textarea
                id="vantix-notes"
                rows={3}
                maxLength={500}
                value={notes}
                onChange={(e) => {
                  setNotes(e.target.value);
                  if (errors.notes) setErrors((prev) => ({ ...prev, notes: undefined }));
                }}
                placeholder={t.notesPlaceholder}
                aria-invalid={Boolean(errors.notes)}
                className="mt-1.5 w-full rounded-xl border border-white/15 bg-[#05060A] px-3.5 py-2.5 text-sm text-white placeholder-white/35 focus:border-[#22D3EE] focus:outline-none"
              />
              {errors.notes && (
                <p className="mt-1.5 flex items-center gap-1 text-xs text-rose-400">
                  <AlertCircle className="h-3.5 w-3.5" />
                  <span>{errors.notes}</span>
                </p>
              )}
            </div>

            {/* Submit Actions */}
            <div className="mt-6 flex flex-col gap-3 sm:flex-row">
              <button
                type="submit"
                className="inline-flex flex-1 items-center justify-center gap-2 rounded-xl bg-white px-5 py-3 text-sm font-semibold text-[#05060A] transition-colors hover:bg-white/90"
              >
                <Send className="h-4 w-4" />
                <span>{t.submitBtn}</span>
              </button>

              <a
                href={whatsappUrl}
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex flex-1 items-center justify-center gap-2 rounded-xl bg-[#10B981] px-5 py-3 text-sm font-semibold text-[#05060A] transition-colors hover:bg-[#34D399]"
              >
                <MessageCircle className="h-4 w-4" />
                <span>{t.whatsappBtn}</span>
              </a>
            </div>

            {/* Confirmation Banner */}
            {submitted && (
              <div
                role="status"
                className="mt-5 rounded-xl border border-[#10B981]/40 bg-[#10B981]/10 p-4"
              >
                <div className="flex items-start gap-3">
                  <CheckCircle2 className="mt-0.5 h-5 w-5 shrink-0 text-[#10B981]" />
                  <div className="flex-1">
                    <h3 className="text-sm font-semibold text-white">{t.successTitle}</h3>
                    <p className="mt-1 text-xs leading-relaxed text-white/80">{t.successDesc}</p>
                    <div className="mt-3 flex flex-wrap gap-2">
                      <a
                        href={whatsappUrl}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="inline-flex items-center gap-1.5 rounded-full bg-[#10B981] px-3.5 py-1.5 text-xs font-semibold text-[#05060A]"
                      >
                        <MessageCircle className="h-3.5 w-3.5" />
                        <span>WhatsApp</span>
                      </a>
                      <a
                        href={`mailto:${AGENCY_CONFIG.contactEmail}?subject=${encodeURIComponent(
                          `VANTIX Cotización — ${businessName || clientName}`
                        )}&body=${encodeURIComponent(liveMessage)}`}
                        className="inline-flex items-center gap-1.5 rounded-full border border-white/20 bg-white/10 px-3.5 py-1.5 text-xs font-medium text-white"
                      >
                        <Mail className="h-3.5 w-3.5" />
                        <span>{AGENCY_CONFIG.contactEmail}</span>
                      </a>
                    </div>
                  </div>
                </div>
              </div>
            )}
          </form>

          {/* RIGHT: References Summary + Live WhatsApp Quote Preview (5 cols) */}
          <div className="flex flex-col gap-6 lg:col-span-5">
            {/* Attached Visual References Card */}
            <div className="vantix-surface rounded-2xl p-6">
              <div className="flex items-center gap-2">
                <BookmarkCheck className="h-4 w-4 text-[#22D3EE]" />
                <h3 className="font-display text-base font-semibold text-white">
                  {t.refsSummaryTitle}
                </h3>
              </div>

              {selectedReferences.length === 0 ? (
                <p className="mt-3 text-xs leading-relaxed text-white/70">{t.refsSummaryEmpty}</p>
              ) : (
                <ul className="mt-3 space-y-2.5">
                  {selectedReferences.map((refItem) => {
                    const demo = INITIAL_DEMOS.find((d) => d.id === refItem.demoId);
                    if (!demo) return null;
                    return (
                      <li
                        key={refItem.demoId}
                        className="rounded-xl border border-white/10 bg-[#05060A]/80 px-3.5 py-2.5"
                      >
                        <div className="text-xs font-semibold text-white">{demo.name}</div>
                        <div className="mt-1 flex flex-wrap gap-1">
                          {refItem.traits.map((tr) => (
                            <span
                              key={tr}
                              className="rounded bg-[#22D3EE]/15 px-1.5 py-0.5 font-mono text-[10px] text-[#22D3EE]"
                            >
                              {traitLabels[tr]}
                            </span>
                          ))}
                        </div>
                      </li>
                    );
                  })}
                </ul>
              )}
            </div>

            {/* Live WhatsApp Message Preview Card */}
            <div className="vantix-surface flex flex-1 flex-col justify-between rounded-2xl p-6">
              <div>
                <div className="flex items-center justify-between gap-2">
                  <span className="font-mono text-[11px] uppercase tracking-wider text-[#10B981]">
                    {t.whatsappPreviewTitle}
                  </span>
                  <button
                    type="button"
                    onClick={handleCopy}
                    className="inline-flex items-center gap-1 rounded-lg border border-white/15 bg-white/5 px-2.5 py-1 text-xs text-white/80 transition-colors hover:bg-white/15"
                  >
                    {copied ? (
                      <>
                        <Check className="h-3.5 w-3.5 text-[#10B981]" />
                        <span>{t.copiedBtn}</span>
                      </>
                    ) : (
                      <>
                        <Copy className="h-3.5 w-3.5 text-[#22D3EE]" />
                        <span>{t.copyBtn}</span>
                      </>
                    )}
                  </button>
                </div>

                <div className="mt-4 rounded-xl border border-[#10B981]/25 bg-[#071510] p-4">
                  <pre className="whitespace-pre-wrap font-sans text-xs leading-relaxed text-emerald-50">
                    {liveMessage}
                  </pre>
                </div>
              </div>

              <a
                href={whatsappUrl}
                target="_blank"
                rel="noopener noreferrer"
                className="mt-5 inline-flex w-full items-center justify-center gap-2 rounded-xl border border-[#10B981]/40 bg-[#10B981]/15 px-4 py-2.5 text-xs font-semibold text-[#10B981] transition-colors hover:bg-[#10B981]/25"
              >
                <MessageCircle className="h-4 w-4" />
                <span>{t.whatsappBtn}</span>
              </a>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};
