import React, { useEffect, useRef, useState } from 'react';

interface SmartVideoProps {
  src: string;
  poster?: string;
  className?: string;
  reducedMotion?: boolean;
  controls?: boolean;
  forcePlay?: boolean;
  title?: string;
}

/**
 * Visibility-gated video player:
 * - Only loads/plays when visible in viewport via IntersectionObserver.
 * - Automatically pauses offscreen to conserve CPU, GPU, and battery.
 * - Respects prefers-reduced-motion (shows static poster / paused frame unless user interacts).
 */
export const SmartVideo: React.FC<SmartVideoProps> = ({
  src,
  poster,
  className = '',
  reducedMotion = false,
  controls = false,
  forcePlay = false,
  title,
}) => {
  const containerRef = useRef<HTMLDivElement | null>(null);
  const videoRef = useRef<HTMLVideoElement | null>(null);
  const [hasEntered, setHasEntered] = useState(forcePlay);
  const [isVisible, setIsVisible] = useState(forcePlay);

  useEffect(() => {
    if (forcePlay) {
      setHasEntered(true);
      setIsVisible(true);
      return;
    }
    const el = containerRef.current;
    if (!el || typeof IntersectionObserver === 'undefined') {
      setHasEntered(true);
      setIsVisible(true);
      return;
    }

    const obs = new IntersectionObserver(
      (entries) => {
        const entry = entries[0];
        if (!entry) return;
        if (entry.isIntersecting) {
          setHasEntered(true);
          setIsVisible(true);
        } else {
          setIsVisible(false);
        }
      },
      { rootMargin: '120px 0px', threshold: 0.1 }
    );

    obs.observe(el);
    return () => obs.disconnect();
  }, [forcePlay]);

  useEffect(() => {
    const vid = videoRef.current;
    if (!vid) return;

    if (reducedMotion && !controls) {
      vid.pause();
      return;
    }

    if (isVisible) {
      vid.play().catch(() => {
        // Autoplay policy or background tab — safe to ignore
      });
    } else {
      vid.pause();
    }
  }, [isVisible, reducedMotion, controls, hasEntered]);

  return (
    <div ref={containerRef} className="relative h-full w-full overflow-hidden bg-[#05060A]">
      {hasEntered ? (
        <video
          ref={videoRef}
          src={src}
          poster={poster}
          loop
          muted
          playsInline
          controls={controls}
          preload="metadata"
          aria-label={title}
          className={className}
        />
      ) : poster ? (
        <img
          src={poster}
          alt={title || 'Demo preview'}
          loading="lazy"
          decoding="async"
          className={className}
        />
      ) : (
        <div className="h-full w-full bg-[#0B0F1A]" />
      )}
    </div>
  );
};
