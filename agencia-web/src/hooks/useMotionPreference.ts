import { useEffect, useState } from 'react';

export interface MotionPreference {
  prefersReducedMotion: boolean;
  isLowSpecDevice: boolean;
  shouldSimplifyMotion: boolean;
}

export function useMotionPreference(): MotionPreference {
  const [prefersReducedMotion, setPrefersReducedMotion] = useState(false);
  const [isLowSpecDevice, setIsLowSpecDevice] = useState(false);

  useEffect(() => {
    const mq = window.matchMedia('(prefers-reduced-motion: reduce)');
    const updateMq = () => setPrefersReducedMotion(mq.matches);
    updateMq();
    mq.addEventListener?.('change', updateMq);

    const nav = navigator as Navigator & {
      deviceMemory?: number;
      connection?: { saveData?: boolean };
    };
    const lowCores = typeof nav.hardwareConcurrency === 'number' && nav.hardwareConcurrency <= 4;
    const lowMem = typeof nav.deviceMemory === 'number' && nav.deviceMemory <= 4;
    const saveData = Boolean(nav.connection?.saveData);
    setIsLowSpecDevice(lowCores || lowMem || saveData);

    return () => {
      mq.removeEventListener?.('change', updateMq);
    };
  }, []);

  return {
    prefersReducedMotion,
    isLowSpecDevice,
    shouldSimplifyMotion: prefersReducedMotion || isLowSpecDevice,
  };
}
