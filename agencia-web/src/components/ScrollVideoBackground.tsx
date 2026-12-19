import React, { useEffect, useRef, useState } from 'react';
import { AGENCY_CONFIG } from '../config/agency';

interface ScrollVideoBackgroundProps {
  simplifyMotion: boolean;
  onProgressChange?: (progress: number) => void;
}

export const ScrollVideoBackground: React.FC<ScrollVideoBackgroundProps> = ({
  simplifyMotion,
  onProgressChange,
}) => {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const videoRef = useRef<HTMLVideoElement | null>(null);
  const framesRef = useRef<ImageBitmap[]>([]);
  const [framesReady, setFramesReady] = useState(false);
  const [videoLoaded, setVideoLoaded] = useState(false);

  useEffect(() => {
    if (simplifyMotion) {
      onProgressChange?.(0);
      return;
    }

    const video = videoRef.current;
    const canvas = canvasRef.current;
    if (!video || !canvas) return;

    let cancelled = false;
    let rafId = 0;
    let smoothed = 0;
    let lastSeekTime = -1;
    let lastReported = -1;

    const getTargetProgress = () => {
      const scrubRange = Math.max(window.innerHeight * 1.45, 960);
      return Math.max(0, Math.min(1, window.scrollY / scrubRange));
    };

    const drawCover = (source: CanvasImageSource, srcW: number, srcH: number) => {
      const ctx = canvas.getContext('2d');
      if (!ctx || !srcW || !srcH) return;
      const dpr = Math.min(window.devicePixelRatio || 1, 1.75);
      const targetW = Math.floor(window.innerWidth * dpr);
      const targetH = Math.floor(window.innerHeight * dpr);
      if (canvas.width !== targetW || canvas.height !== targetH) {
        canvas.width = targetW;
        canvas.height = targetH;
      }

      const scale = Math.max(targetW / srcW, targetH / srcH);
      const drawW = srcW * scale;
      const drawH = srcH * scale;
      const offsetX = (targetW - drawW) / 2;
      const offsetY = (targetH - drawH) / 2;

      ctx.clearRect(0, 0, targetW, targetH);
      ctx.drawImage(source, offsetX, offsetY, drawW, drawH);
    };

    const tick = () => {
      if (cancelled) return;
      const target = getTargetProgress();
      const delta = target - smoothed;

      // Only redraw when actually moving or on first frame to conserve GPU
      if (Math.abs(delta) > 0.0008 || lastReported < 0) {
        smoothed += delta * 0.12;
        if (Math.abs(target - smoothed) < 0.0008) {
          smoothed = target;
        }

        const roundedPct = Math.round(smoothed * 100);
        if (roundedPct !== lastReported) {
          lastReported = roundedPct;
          onProgressChange?.(smoothed);
        }

        const frames = framesRef.current;
        if (frames.length > 0) {
          const idx = Math.min(
            frames.length - 1,
            Math.max(0, Math.round(smoothed * (frames.length - 1)))
          );
          const bmp = frames[idx];
          if (bmp) drawCover(bmp, bmp.width, bmp.height);
        } else if (video.readyState >= 2 && video.duration > 0) {
          const desiredTime = smoothed * Math.max(0, video.duration - 0.05);
          if (Math.abs(desiredTime - lastSeekTime) > 0.05 && !video.seeking) {
            lastSeekTime = desiredTime;
            try {
              video.currentTime = desiredTime;
            } catch {
              // ignore transient seek errors
            }
          }
        }
      }

      rafId = requestAnimationFrame(tick);
    };

    rafId = requestAnimationFrame(tick);

    const extractFrames = async () => {
      try {
        const offVideo = document.createElement('video');
        offVideo.crossOrigin = 'anonymous';
        offVideo.src = AGENCY_CONFIG.heroScrollVideoUrl;
        offVideo.muted = true;
        offVideo.playsInline = true;
        offVideo.preload = 'auto';

        await new Promise<void>((resolve, reject) => {
          offVideo.onloadeddata = () => resolve();
          offVideo.onerror = () => reject(new Error('offscreen video load error'));
        });
        if (cancelled) return;

        await new Promise((r) => setTimeout(r, 120));
        if (cancelled) return;

        const duration = offVideo.duration || 5;
        // Memory-bounded fast frame cache (28 frames at 640px width)
        const totalFrames = Math.min(28, Math.max(18, Math.floor(duration * 6)));
        const aspect = (offVideo.videoHeight || 1080) / (offVideo.videoWidth || 1920);
        const extractW = 640;
        const extractH = Math.round(extractW * aspect);

        const offCanvas = document.createElement('canvas');
        offCanvas.width = extractW;
        offCanvas.height = extractH;
        const offCtx = offCanvas.getContext('2d');
        if (!offCtx) return;

        const extracted: ImageBitmap[] = [];
        for (let i = 0; i < totalFrames; i++) {
          if (cancelled) break;
          const t = (i / (totalFrames - 1)) * Math.max(0.1, duration - 0.06);
          offVideo.currentTime = t;
          await new Promise<void>((res) => {
            const onSeek = () => {
              offVideo.removeEventListener('seeked', onSeek);
              res();
            };
            offVideo.addEventListener('seeked', onSeek);
          });
          offCtx.drawImage(offVideo, 0, 0, extractW, extractH);
          const bmp = await createImageBitmap(offCanvas);
          extracted.push(bmp);
        }

        // Release offscreen elements explicitly
        offVideo.src = '';
        offVideo.load();

        if (!cancelled && extracted.length > 0) {
          framesRef.current = extracted;
          setFramesReady(true);
          lastReported = -1; // trigger initial paint
        } else {
          extracted.forEach((b) => b.close?.());
        }
      } catch {
        // Fallback gracefully to direct <video> seek or poster
      }
    };

    extractFrames();

    return () => {
      cancelled = true;
      cancelAnimationFrame(rafId);
      framesRef.current.forEach((b) => b.close?.());
      framesRef.current = [];
    };
  }, [simplifyMotion, onProgressChange]);

  return (
    <div
      aria-hidden="true"
      className="pointer-events-none fixed inset-0 z-0 overflow-hidden bg-[#05060A]"
    >
      {/* Static high-contrast poster always available immediately (zero CLS & low-spec fallback) */}
      <img
        src={AGENCY_CONFIG.heroPosterUrl}
        alt=""
        decoding="async"
        className={`h-full w-full object-cover transition-opacity duration-700 ${
          !simplifyMotion && (videoLoaded || framesReady) ? 'opacity-25' : 'opacity-45'
        }`}
      />

      {!simplifyMotion && (
        <>
          <video
            ref={videoRef}
            src={AGENCY_CONFIG.heroScrollVideoUrl}
            muted
            playsInline
            preload="metadata"
            onLoadedData={() => setVideoLoaded(true)}
            className={`absolute inset-0 h-full w-full object-cover transition-opacity duration-700 ${
              videoLoaded && !framesReady ? 'opacity-75' : 'opacity-0'
            }`}
          />

          <canvas
            ref={canvasRef}
            className={`absolute inset-0 h-full w-full object-cover transition-opacity duration-700 ${
              framesReady ? 'opacity-75' : 'opacity-0'
            }`}
          />
        </>
      )}

      {/* Controlled dark editorial scrim for crisp typography legibility */}
      <div className="absolute inset-0 bg-gradient-to-b from-[#05060A]/75 via-[#05060A]/55 to-[#05060A]" />
    </div>
  );
};
